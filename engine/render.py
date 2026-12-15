import sys, os, json
from engine import *
from layouts import top_label

def prepare(th, slides):
    bg = make_bg(th["bg1"], th["bg2"], th["blobs"], seed=th.get("seed", 1))
    # static top label baked into bg
    if th.get("label"):
        lab = new_layer(); top_label(lab, th); lab = shadowed(lab, alpha=0.3)
        bg = blend_full(bg, np.array(lab))
    t = 0.0
    for s in slides:
        s["start"] = t
        t += s["dur"]
    return bg, t

def build_audio(th, slides, total, path):
    mus = music(total, th.get("mood", "festive"), th.get("key", 0), th.get("bpm", 96), seed=th.get("seed", 1))
    fx = np.zeros_like(mus)
    for s in slides:
        for off, k in s.get("sfx", []):
            add(fx, s["start"] + off, sfx(k))
    write_wav(path, mus * 0.55 + fx * 0.9)

def countdown_overlay(img, s, lt):
    st, think = s["countdown"]
    if lt < st:
        frac = 1.0
    else:
        frac = max(0.0, 1 - (lt - st) / think)
    c = (CX * 4, 300 * 4)
    cv2.circle(img, c, 62 * 4, (40, 30, 50), -1, cv2.LINE_AA, 2)
    cv2.ellipse(img, c, (56 * 4, 56 * 4), -90, 0, 360 * frac, (255, 210, 80), 9, cv2.LINE_AA, 2)
    num = str(max(1, int(math.ceil(think - max(0, lt - st))))) if frac > 0 else "!"
    fs = 1.9
    (tw, th_), _ = cv2.getTextSize(num, cv2.FONT_HERSHEY_DUPLEX, fs, 4)
    cv2.putText(img, num, (CX - tw // 2, 300 + th_ // 2), cv2.FONT_HERSHEY_DUPLEX, fs, (255, 255, 255), 4, cv2.LINE_AA)

def render(vid, th, slides, outdir, only_times=None):
    bg, total = prepare(th, slides)
    parts = Particles(th.get("particles"), seed=th.get("seed", 1))
    accent = hexc(th["accent2"])[:3]
    out = os.path.join(outdir, f"{vid}.mp4")
    tmp = os.path.join(outdir, f"{vid}.tmp.mp4")
    wav = os.path.join(outdir, f"{vid}.wav")
    proc = None
    if only_times is None:
        build_audio(th, slides, total, wav)
        proc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                                 "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                                 "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
                                 "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", tmp],
                                stdin=subprocess.PIPE)
    nframes = int(round(total * FPS))
    cache = {}
    stills = []
    si = 0
    for fi in range(nframes):
        t = fi / FPS
        while si + 1 < len(slides) and t >= slides[si + 1]["start"]:
            si += 1
        s = slides[si]
        if only_times is not None and not any(abs(t - x) < 0.5 / FPS for x in only_times):
            continue
        if si not in cache:
            cache.clear()
            L = np.array(s["layer"])
            base = blend_full(bg, np.array(s["base"])) if s.get("base") is not None else bg
            full = blend_full(base, L)
            cache[si] = (L, base, full, roi_of(L))
        L, base, full, roi = cache[si]
        lt = t - s["start"]
        an = s.get("anim", "pop")
        dur_a = 0.3
        if an != "none" and lt < dur_a:
            p = lt / dur_a
            x0, y0, x1, y1 = roi
            cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
            if an == "pop":
                sc = 0.86 + 0.14 * ease_back(p); dx = 0
            else:
                sc = 1.0; dx = 80 * (1 - ease_back(p))
            M = np.float32([[sc, 0, (1 - sc) * (cx - x0) + dx], [0, sc, (1 - sc) * (cy - y0)]])
            patch = cv2.warpAffine(L[y0:y1, x0:x1], M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
            a = patch[:, :, 3:4].astype(np.float32) / 255.0 * min(1.0, p * 2.2)
            img = base.copy()
            region = img[y0:y1, x0:x1].astype(np.float32)
            img[y0:y1, x0:x1] = (region * (1 - a) + patch[:, :, :3].astype(np.float32) * a).astype(np.uint8)
        else:
            img = full.copy()
        parts.draw(img, t)
        if s.get("countdown"):
            countdown_overlay(img, s, lt)
        # progress bar
        cv2.rectangle(img, (0, 0), (W, 12), (0, 0, 0), -1)
        cv2.rectangle(img, (0, 0), (int(W * (t / total)), 12), accent, -1)
        if proc:
            proc.stdin.write(img.tobytes())
        else:
            stills.append((t, img))
    if proc:
        proc.stdin.close()
        rc = proc.wait()
        if rc == 0:
            os.replace(tmp, out)
            os.remove(wav)
        return out, total
    return stills, total
