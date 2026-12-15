import math, random, subprocess, wave, re
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
GF = "/usr/share/fonts/truetype/google-fonts/"
F_BOLD = GF + "Poppins-Bold.ttf"
F_MED = GF + "Poppins-Medium.ttf"
F_REG = GF + "Poppins-Regular.ttf"
F_SERIF = GF + "Lora-Italic-Variable.ttf"
F_EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
CX = 515           # content centre (slightly left, TikTok buttons on right)
MAXW = 860

_fc = {}
def font(path, size):
    k = (path, size)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(path, size)
    return _fc[k]

def hexc(h, a=255):
    h = h.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)

# ---------------------------------------------------------------- emoji
_ec = {}
def emoji_img(ch, size):
    k = (ch, size)
    if k in _ec:
        return _ec[k]
    f = ImageFont.truetype(F_EMOJI, 109)
    im = Image.new("RGBA", (220, 220), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 20), ch, font=f, embedded_color=True)
    bb = im.getbbox()
    im = im.crop(bb) if bb else im
    r = size / max(im.size)
    im = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)
    _ec[k] = im
    return im

# ---------------------------------------------------------------- text
def tokens(text):
    out, acc, prev_sp = [], False, True
    for part in re.split(r"(\*)", text):
        if part == "*":
            acc = not acc
            continue
        words = [w for w in re.split(r"[ \n\t]+", part) if w]
        glue = bool(part) and part[0] not in " \n\t" and out and not prev_sp
        for i, w in enumerate(words):
            if i == 0 and glue and not w[0].isalnum():
                pw, pa = out[-1]
                out[-1] = (pw + w, pa)   # punctuation sticks to previous word
            else:
                out.append((w, acc))
        if part:
            prev_sp = part[-1] in " \n\t"
    return out

def wrap(toks, f, maxw):
    lines, cur = [], []
    for t in toks:
        trial = cur + [t]
        if cur and f.getlength(" ".join(w for w, _ in trial)) > maxw:
            lines.append(cur); cur = [t]
        else:
            cur = trial
    if cur:
        lines.append(cur)
    return lines

def fit(text, path, size, maxw, maxlines, minsize=30):
    toks = tokens(text)
    while True:
        f = font(path, size)
        lines = wrap(toks, f, maxw)
        ok = len(lines) <= maxlines and all(f.getlength(" ".join(w for w, _ in l)) <= maxw for l in lines)
        if ok or size <= minsize:
            return f, lines, size
        size -= 4

def text_block_h(lines, size, lh=1.18):
    return int(len(lines) * size * lh)

def draw_lines(d, lines, f, size, cx, y, color, accent, lh=1.18, align="center", x0=None):
    sp = f.getlength(" ")
    for l in lines:
        lw = f.getlength(" ".join(w for w, _ in l))
        x = cx - lw / 2 if align == "center" else x0
        for w, a in l:
            d.text((x, y), w, font=f, fill=accent if a else color)
            x += f.getlength(w) + sp
        y += size * lh
    return y

def shadowed(layer, radius=10, alpha=0.45, off=(0, 8)):
    """add soft drop shadow under all content of an RGBA PIL layer"""
    a = np.array(layer)[:, :, 3]
    small = cv2.resize(a, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    small = cv2.GaussianBlur(small, (0, 0), radius / 4)
    sh = cv2.resize(small, (W, H), interpolation=cv2.INTER_LINEAR)
    M = np.float32([[1, 0, off[0]], [0, 1, off[1]]])
    sh = cv2.warpAffine(sh, M, (W, H))
    shadow = np.zeros((H, W, 4), np.uint8)
    shadow[:, :, 3] = (sh.astype(np.float32) * alpha).astype(np.uint8)
    out = Image.alpha_composite(Image.fromarray(shadow), layer)
    return out

def rrect(layer, box, r, fill):
    """antialiased rounded rect (2x supersample of a local patch)"""
    x0, y0, x1, y1 = [int(v) for v in box]
    w, h = x1 - x0, y1 - y0
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, w * 2 - 1, h * 2 - 1), r * 2, fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    patch = Image.new("RGBA", (w, h), fill[:3] + (0,))
    a = np.array(m).astype(np.float32) * (fill[3] / 255.0)
    patch.putalpha(Image.fromarray(a.astype(np.uint8)))
    layer.alpha_composite(patch, (x0, y0))

def circle(layer, c, r, fill):
    x, y = c
    m = Image.new("L", (r * 4, r * 4), 0)
    ImageDraw.Draw(m).ellipse((0, 0, r * 4 - 1, r * 4 - 1), fill=255)
    m = m.resize((r * 2, r * 2), Image.LANCZOS)
    patch = Image.new("RGBA", (r * 2, r * 2), fill[:3] + (0,))
    patch.putalpha(m)
    layer.alpha_composite(patch, (int(x - r), int(y - r)))

def new_layer():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

# ---------------------------------------------------------------- backgrounds
def make_bg(c1, c2, blobs, seed=1):
    rng = random.Random(seed)
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    a = np.array(hexc(c1)[:3], np.float32); b = np.array(hexc(c2)[:3], np.float32)
    img = (a * (1 - y) + b * y) * np.ones((1, W, 1), np.float32)
    sw, sh = W // 4, H // 4
    glow = np.zeros((sh, sw, 3), np.float32)
    for col in blobs:
        cc = np.array(hexc(col)[:3], np.float32)
        m = np.zeros((sh, sw), np.float32)
        cv2.circle(m, (rng.randint(0, sw), rng.randint(0, sh)), rng.randint(sw // 4, sw // 2), 1.0, -1)
        m = cv2.GaussianBlur(m, (0, 0), sw / 6)
        glow += m[:, :, None] * cc * 0.45
    glow = cv2.resize(glow, (W, H), interpolation=cv2.INTER_LINEAR)
    img = img * 0.8 + glow * 0.55 + img * 0.2 * 0
    # vignette
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    v = 1 - 0.35 * (((xx - sw / 2) / (sw / 2)) ** 2 + ((yy - sh / 2) / (sh / 2)) ** 2) / 2
    v = cv2.resize(v, (W, H))
    img = img * v[:, :, None]
    # tiny noise to avoid banding
    n = np.random.default_rng(seed).normal(0, 2.0, (H, W, 1)).astype(np.float32)
    return np.clip(img + n, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- compositing
def blend_full(base, layer_np):
    a = layer_np[:, :, 3:4].astype(np.float32) / 255.0
    out = base.astype(np.float32) * (1 - a) + layer_np[:, :, :3].astype(np.float32) * a
    return out.astype(np.uint8)

def roi_of(layer_np, pad=50):
    ys, xs = np.where(layer_np[:, :, 3] > 0)
    if len(xs) == 0:
        return (0, 0, 1, 1)
    return (max(0, xs.min() - pad), max(0, ys.min() - pad), min(W, xs.max() + pad), min(H, ys.max() + pad))

def ease_back(t):
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------------------------------------------------------------- particles
class Particles:
    def __init__(self, kind, n=55, seed=3):
        self.kind = kind
        rng = random.Random(seed)
        self.p = [(rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 7), rng.uniform(25, 90),
                   rng.uniform(0, 6.28), rng.uniform(0.25, 0.8)) for _ in range(n)]

    def draw(self, img, t):
        if self.kind is None:
            return
        for x, y, r, v, ph, al in self.p:
            if self.kind == "snow":
                yy = (y + v * t) % (H + 20) - 10
                xx = x + 25 * math.sin(t * 0.8 + ph)
                col = int(255)
                ov = img[int(max(0, min(H - 1, yy))), int(max(0, min(W - 1, xx)))]
                c = tuple(int(o * (1 - al) + 255 * al) for o in ov)
                cv2.circle(img, (int(xx * 4), int(yy * 4)), int(r * 4), c, -1, cv2.LINE_AA, 2)
            else:  # sparkle: twinkle in place, drift up
                yy = (y - v * 0.4 * t) % (H + 20) - 10
                tw = 0.5 + 0.5 * math.sin(t * 3 + ph)
                rr = r * 0.6 * tw + 1
                ov = img[int(max(0, min(H - 1, yy))), int(max(0, min(W - 1, x)))]
                c = tuple(int(o * (1 - al * tw) + 255 * al * tw) for o in ov)
                cv2.circle(img, (int(x * 4), int(yy * 4)), int(rr * 4), c, -1, cv2.LINE_AA, 2)

# ---------------------------------------------------------------- audio
SR = 44100

def note_hz(n):  # midi
    return 440.0 * 2 ** ((n - 69) / 12)

def env_exp(n, decay):
    t = np.arange(n) / SR
    return np.exp(-t / decay)

def add(buf, start, sig):
    i = int(start * SR)
    if i >= len(buf):
        return
    j = min(len(buf), i + len(sig))
    buf[i:j] += sig[: j - i]

def tone(freq, dur, decay, partials=((1, 1.0),), attack=0.005):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(a * np.sin(2 * np.pi * freq * m * t) for m, a in partials)
    e = env_exp(n, decay)
    at = int(attack * SR)
    if at > 0:
        e[:at] *= np.linspace(0, 1, at)
    return (s * e).astype(np.float32)

def noise(dur, decay, hp=True, seed=0):
    n = int(dur * SR)
    x = np.random.default_rng(seed).normal(0, 1, n).astype(np.float32)
    if hp:
        x = np.diff(x, prepend=0)
    return x * env_exp(n, decay).astype(np.float32)

PROGS = {
    "festive": [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 67]],   # Cmaj7 Am7 Fmaj7 G
    "chill":   [[57, 60, 64, 67], [53, 57, 60, 64], [48, 52, 55, 59], [55, 59, 62, 65]],   # Am7 Fmaj7 Cmaj7 G7
    "emo":     [[53, 57, 60, 64], [55, 59, 62, 67], [57, 60, 64, 67], [52, 55, 59, 64]],   # F G Am Em
    "funny":   [[60, 64, 67, 72], [65, 69, 72, 77], [67, 71, 74, 79], [60, 64, 67, 72]],
}

def music(length, mood="festive", key=0, bpm=96, seed=0):
    rng = np.random.default_rng(seed)
    buf = np.zeros(int((length + 2) * SR), np.float32)
    beat = 60 / bpm
    bar = beat * 4
    prog = PROGS[mood]
    drums = mood != "emo"
    nbars = int(length / bar) + 2
    for b in range(nbars):
        ch = [n + key for n in prog[b % 4]]
        t0 = b * bar
        # pad
        for n in ch:
            f = note_hz(n)
            pad = tone(f, bar + 0.6, 1.6, ((1, 0.6), (2, 0.18), (3, 0.06)), attack=0.25)
            pad += tone(f * 1.004, bar + 0.6, 1.6, ((1, 0.4),), attack=0.25)
            add(buf, t0, pad * 0.035)
        # bass
        for k in ([0, 2] if mood != "funny" else [0, 1, 2, 3]):
            add(buf, t0 + k * beat, tone(note_hz(ch[0] - 24), beat * 1.5, 0.35 if mood != "funny" else 0.15,
                                         ((1, 1), (2, 0.25))) * 0.16)
        # bells / pluck arpeggio
        step = beat / 2
        pattern = [0, 1, 2, 3, 2, 1, 2, 3] if mood != "emo" else [0, 2, 3, 2]
        stp = step if mood != "emo" else beat
        for i, p in enumerate(pattern):
            if mood == "chill" and rng.random() < 0.3:
                continue
            f = note_hz(ch[p] + 12)
            if mood == "festive":
                sig = tone(f, 0.9, 0.35, ((1, 1), (2.76, 0.25), (5.4, 0.08)))
                g = 0.07
            else:
                sig = tone(f, 0.9, 0.25 if mood != "emo" else 0.7, ((1, 1), (2, 0.3), (3, 0.1)))
                g = 0.06
            add(buf, t0 + i * stp, sig * g)
        if drums:
            for k in range(4):
                tt = t0 + k * beat
                if k in (0, 2):
                    n = int(0.25 * SR); t = np.arange(n) / SR
                    f = 50 + 70 * np.exp(-t / 0.03)
                    kick = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.12)
                    add(buf, tt, kick.astype(np.float32) * 0.32)
                else:
                    add(buf, tt, noise(0.2, 0.05, seed=int(tt * 100)) * 0.05)
                for h in (0, 0.5):
                    add(buf, tt + h * beat, noise(0.05, 0.012, seed=int(tt * 1000 + h * 7)) * 0.025)
    # fade in/out
    n = int(length * SR)
    buf = buf[:n]
    fi = int(0.4 * SR); fo = int(1.2 * SR)
    buf[:fi] *= np.linspace(0, 1, fi)
    buf[-fo:] *= np.linspace(1, 0, fo)
    return buf

def sfx(kind):
    if kind == "pop":
        n = int(0.09 * SR); t = np.arange(n) / SR
        f = 500 + 900 * t / 0.09
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.03)).astype(np.float32) * 0.35
    if kind == "whoosh":
        x = noise(0.35, 1.0, hp=False, seed=5)
        x = np.convolve(x, np.ones(12) / 12, mode="same")
        n = len(x); e = np.sin(np.linspace(0, np.pi, n)) ** 2
        return (x * e).astype(np.float32) * 0.5
    if kind == "tick":
        return tone(1800, 0.04, 0.008) * 0.4
    if kind == "ding":
        return tone(1320, 1.0, 0.35, ((1, 1), (2.76, 0.3), (5.4, 0.1))) * 0.35
    if kind == "check":
        a = tone(880, 0.12, 0.05); b = tone(1320, 0.25, 0.08)
        out = np.zeros(int(0.35 * SR), np.float32); out[:len(a)] += a; out[int(0.08 * SR):int(0.08 * SR) + len(b)] += b
        return out * 0.3
    if kind == "kaching":
        out = np.zeros(int(1.2 * SR), np.float32)
        chunk = noise(0.08, 0.02, hp=False, seed=9) * 0.5
        out[:len(chunk)] += chunk
        for i, f in enumerate((2093, 2637, 3136)):
            s = tone(f, 0.9, 0.3, ((1, 1), (2.4, 0.3)))
            st = int((0.07 + i * 0.05) * SR)
            out[st:st + len(s)] += s[:len(out) - st] * 0.22
        sh = noise(0.6, 0.18, seed=11) * 0.06
        st = int(0.07 * SR); out[st:st + len(sh)] += sh
        return out
    if kind == "boom":
        n = int(0.6 * SR); t = np.arange(n) / SR
        f = 40 + 80 * np.exp(-t / 0.05)
        return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.25)).astype(np.float32) * 0.5
    raise ValueError(kind)

def write_wav(path, mono):
    peak = np.max(np.abs(mono)) + 1e-9
    mono = mono / peak * 0.85
    st = np.stack([mono, mono], 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype(np.int16).tobytes())
