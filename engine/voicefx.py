"""Narrator delivery: per-line pitch, pace and weight on top of Kokoro, plus a
"movie-trailer" tone chain (low-end body, presence, compression)."""
import hashlib, os, subprocess
import numpy as np, soundfile as sf

ROOT = os.path.dirname(os.path.abspath(__file__))

# role -> (speed multiplier vs base pace, semitones, gain dB)
ROLE = {
    "H": (0.94, -2.0, 1.5),   # hook: deliberate, deep, punchy
    "N": (0.86, -3.0, -2.5),  # suspense turn: slow, deepest, hushed
    "P": (0.88, -2.5, 1.0),   # reveal: slow and heavy
    "B": (1.00, -1.5, 0.0),   # build lines
    "E": (0.95, -1.5, 0.0),   # final resolve line
}

TONE = ("highpass=f=60,"
        "equalizer=f=110:t=q:w=1.1:g=4,"      # chest / body
        "equalizer=f=320:t=q:w=1.4:g=-2.5,"   # remove boxiness
        "equalizer=f=3200:t=q:w=1.2:g=2.5,"   # presence, keeps words clear on phones
        "acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2.5,"
        "alimiter=limit=0.95")


def role(i, n, fl):
    if "H" in fl: return "H"
    if "N" in fl: return "N"
    if "P" in fl: return "P"
    if i == n - 1: return "E"
    return "B"


def shape(sig, sr, semis, gain_db, tone=True):
    """Pitch-shift (tempo kept) + tone chain via ffmpeg rubberband."""
    key = hashlib.md5(sig.tobytes() + f"{semis}|{gain_db}|{tone}".encode()).hexdigest()[:14]
    d = os.path.join(ROOT, "voicefx"); os.makedirs(d, exist_ok=True)
    out = os.path.join(d, key + ".wav")
    if os.path.exists(out):
        return sf.read(out, dtype="float32")
    src = os.path.join(d, key + "_in.wav"); sf.write(src, sig, sr)
    ratio = 2 ** (semis / 12)
    af = f"rubberband=pitch={ratio:.5f}:formant=shifted:transients=smooth,volume={gain_db}dB"
    if tone:
        af += "," + TONE
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-af", af, "-ar", str(sr), out], check=True)
    os.remove(src)
    return sf.read(out, dtype="float32")
