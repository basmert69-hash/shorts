import sys, os, time, wave, io
sys.path.insert(0, "/home/claude/shorts")
import numpy as np
from piper import PiperVoice
from piper.config import SynthesisConfig
import render as R
from engine import SR, music, sfx, add, write_wav
from content4 import VIDEOS4 as VIDEOS2

voice = PiperVoice.load(sys.argv[1])
cfg = SynthesisConfig(length_scale=0.85, noise_scale=0.667, noise_w_scale=0.8)
LEAD = 0.2

def tts(text):
    buf = io.BytesIO()
    with wave.open(buf, "wb") as w:
        voice.synthesize_wav(text, w, syn_config=cfg)
    buf.seek(0)
    with wave.open(buf, "rb") as w:
        sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    nz = np.where(np.abs(x) > 0.01)[0]
    if len(nz): x = x[max(0, nz[0] - 200): nz[-1] + 800]
    t = np.arange(int(len(x) * SR / sr)) / SR
    return np.interp(t, np.arange(len(x)) / sr, x).astype(np.float32)

def build_audio(th, slides, total, path):
    mus = music(total, th.get("mood"), th.get("key", 0), th.get("bpm", 96), seed=th.get("seed", 1))
    fx = np.zeros_like(mus); vo = np.zeros_like(mus)
    for s in slides:
        for off, k in s.get("sfx", []): add(fx, s["start"] + off, sfx(k))
        add(vo, s["start"] + LEAD, s["voice"])
    vo /= (np.max(np.abs(vo)) + 1e-9)
    env = np.convolve(np.abs(vo), np.ones(4410) / 4410, mode="same")
    duck = 1 - 0.6 * np.clip(env * 8, 0, 1)
    write_wav(path, mus * 0.45 * duck + fx * 0.35 + vo)

R.build_audio = build_audio
os.makedirs("out_trend", exist_ok=True)
for v in VIDEOS2:
    for i, (s, line) in enumerate(zip(v["slides"], v["vo"])):
        a = tts(line); s["voice"] = a
        s["dur"] = max(1.6, LEAD + len(a) / SR + (1.0 if i == len(v["slides"]) - 1 else 0.3))
    out, total = R.render(v["id"], v["theme"], v["slides"], "out_trend")
    print(v["id"], round(total, 1), "s", flush=True)
