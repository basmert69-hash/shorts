"""Vertont alle Videos: python3 voiced.py <modell.onnx> [ids...]"""
import sys, os, time, wave, io
sys.path.insert(0, "/home/claude/shorts")
import numpy as np
from piper import PiperVoice
from piper.config import SynthesisConfig
import render as R
from engine import SR, music, sfx, add, write_wav
from content import VIDEOS
from vo_genz import VO

model = sys.argv[1]
ids = sys.argv[2:]
voice = PiperVoice.load(model)
cfg = SynthesisConfig(length_scale=0.88, noise_scale=0.667, noise_w_scale=0.8)

def tts(text):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        voice.synthesize_wav(text, w, syn_config=cfg)
    buf.seek(0)
    with wave.open(buf, "rb") as w:
        sr = w.getframerate()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    # trim silence, resample to 44.1k
    nz = np.where(np.abs(x) > 0.01)[0]
    if len(nz):
        x = x[max(0, nz[0] - 200): nz[-1] + 800]
    t_new = np.arange(int(len(x) * SR / sr)) / SR
    return np.interp(t_new, np.arange(len(x)) / sr, x).astype(np.float32)

LEAD = 0.25   # voice starts shortly after the slide pops in

def prepare_slides(vid, slides):
    lines = VO[vid[:2]]
    assert len(lines) == len(slides), vid
    for s, line in zip(slides, lines):
        a = tts(line)
        s["voice"] = a
        vlen = len(a) / SR
        if s.get("countdown"):
            think = s["countdown"][1]
            st = LEAD + vlen + 0.2
            s["countdown"] = (st, think)
            s["sfx"] = [x for x in s["sfx"] if x[1] != "tick"] + [(st + k, "tick") for k in range(int(think))]
            s["dur"] = st + think + 0.1
        else:
            s["dur"] = max(1.6, s["dur"] * 0.7, LEAD + vlen + 0.35)

def build_audio(th, slides, total, path):
    mus = music(total, th.get("mood", "festive"), th.get("key", 0), th.get("bpm", 96), seed=th.get("seed", 1))
    fx = np.zeros_like(mus); vo = np.zeros_like(mus)
    for s in slides:
        for off, k in s.get("sfx", []):
            add(fx, s["start"] + off, sfx(k))
        add(vo, s["start"] + LEAD, s["voice"])
    vo /= (np.max(np.abs(vo)) + 1e-9)
    # duck music while voice is speaking
    env = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
    duck = 1 - 0.6 * np.clip(env * 8, 0, 1)
    write_wav(path, mus * 0.45 * duck + fx * 0.35 + vo * 1.0)

R.build_audio = build_audio
os.makedirs("out_voice", exist_ok=True)
for v in VIDEOS:
    if ids and v["id"][:2] not in ids:
        continue
    t = time.time()
    prepare_slides(v["id"], v["slides"])
    out, total = R.render(v["id"], v["theme"], v["slides"], "out_voice")
    print(v["id"], round(total, 1), "s in", round(time.time() - t, 1), "s", flush=True)
