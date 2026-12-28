"""The barking pump of "3 scary plane noises", made from nothing: no recording, so nobody's licence.  python3 sounds/pump.py  writes pump_bark.ogg and pump_run.ogg.
bark = a short rough tone that jumps up and falls again, through three "mouth" resonances, with the knock of a valve at both ends; the numbers were tuned until the sound recogniser in find.py heard "Dog 0.85, Bark 0.50"."""
import os, subprocess, numpy as np
from scipy.signal import butter, sosfilt, lfilter
SR = 48000; HERE = os.path.dirname(os.path.abspath(__file__))
BARK = dict(d=.266, f0=420, up=98, bend=.765, fm=21.8, rough=25, tilt=1.2, n0=308, n1=2000, noise=1.43, F1=936, F2=1523, F3=2200, g2=.877, g3=.539, dry=.211, att=.03, dec=2.17, am=.161, valve=.576)
RUN = dict(d=.62, f0=140, up=120, bend=.62, fm=10, rough=27, tilt=.85, n0=350, n1=2600, noise=.8, F1=560, F2=1080, F3=2350, g2=.75, g3=.30, dry=.18, att=.018, dec=1.0, am=.28, valve=.8)


def voice(p, seed=1):
    R = np.random.default_rng(seed); n = int((p['d'] + .10) * SR); t = np.arange(n) / SR; q = np.clip(t / p['d'], 0, 1)
    f = p['f0'] + p['up'] * np.sin(np.pi * q ** p['bend']) + p['fm'] * np.sin(2 * np.pi * p['rough'] * t); ph = 2 * np.pi * np.cumsum(f) / SR
    x = sum(np.sin(k * ph + .3 * k) / k ** p['tilt'] for k in range(1, 20)); no = sosfilt(butter(2, [p['n0'], p['n1']], 'band', fs=SR, output='sos'), R.normal(size=n)); x = x / np.abs(x).max() + p['noise'] * no / np.abs(no).max()

    def mouth(fc, bw, g):
        r = np.exp(-np.pi * bw / SR); y = lfilter([1 - r], [1, -2 * r * np.cos(2 * np.pi * fc / SR), r * r], x); return g * y / np.abs(y).max()
    v = mouth(p['F1'], 150, 1) + mouth(p['F2'], 220, p['g2']) + mouth(p['F3'], 350, p['g3']) + p['dry'] * x / np.abs(x).max()
    y = v * np.minimum(1, t / p['att']) * np.exp(-q * p['dec']) * np.clip((p['d'] + .05 - t) / .06, 0, 1) * (1 - p['am'] * (.5 + .5 * np.sin(2 * np.pi * p['rough'] * t)))
    for at, g in ((0, p['valve']), (p['d'] * .98, p['valve'] * .4)):
        k = np.maximum(t - at, 0); y += np.where(t > at, g * np.exp(-k * 55) * np.sin(2 * np.pi * (95 + 240 * np.exp(-k * 60)) * k), 0)
    return np.tanh(y / np.abs(y).max() * 1.7) * .9


def save(name, x):
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '6', os.path.join(HERE, name)], input=x.astype(np.float32).tobytes(), check=True)


if __name__ == '__main__':
    run = voice(RUN, 5); b = voice(BARK); n = int(.42 * SR); y = np.zeros(n); y[:len(b)] = b[:n]; y += .35 * run[:n] * np.linspace(1, 0, n) ** .6
    save('pump_run.ogg', run); save('pump_bark.ogg', np.tanh(y * 1.2) * .85)
