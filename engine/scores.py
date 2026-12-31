"""Background music of our own in seven styles, so that no two films of a week sound alike.
Why: YouTube's spam rules name "the exact same background music" in many AI videos as a sign of mass production (read 31 Dec 2026, STYLE.md "v29").

    score(style, samples, bpm=None, key=0, payoff=4.0, seed=1)  ->  stereo array of `samples` at 48 kHz
In a scene's .json:  "music": {"style": "tabla", "bpm": 92, "key": 2, "seed": 7, "lufs": -32}      (without "style" the old music of engine.py plays)
Styles: pulse (the old one), mallets, tabla, strings, keys, ticks, bounce.   seed = another melody and rhythm, key = semitones up or down (-5 to 6).
Listen to all of them:  python3 scores.py <folder>     Everything is calculated here: no recordings, no licences."""
import sys
import numpy as np

SR = 48000
BPM = dict(mallets=100, tabla=92, strings=84, keys=82, ticks=112, bounce=106)
SCALE = dict(major=[0, 2, 4, 5, 7, 9, 11], minor=[0, 2, 3, 5, 7, 8, 10], penta=[0, 2, 4, 7, 9], yaman=[0, 2, 4, 6, 7, 9, 11], dorian=[0, 2, 3, 5, 7, 9, 10])
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)


def parts(m, sec, dec, ps, atk=.003):
    """a tone of partials: [(multiple, strength, decay factor), ...]"""
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m)
    return sum(g * np.sin(2 * np.pi * f * k * t) * np.exp(-t / (dec * q)) for k, g, q in ps if f * k < 16000) * np.minimum(1, t / atk)


mallet = lambda m: parts(m, .9, .30, [(1, 1, 1), (3.93, .22, .3), (9.2, .06, .12)])
pluck = lambda m: parts(m, 1.1, .34, [(k, 1 / k ** 1.25, 1 / k ** .55) for k in range(1, 12)], .002)
santoor = lambda m: parts(m, 1.4, .42, [(1, 1, 1), (2.003, .55, .8), (3.01, .32, .6), (4.02, .2, .45), (5.04, .12, .35)], .0015) + .6 * parts(m + .06, 1.4, .40, [(1, 1, 1), (2, .4, .7)], .0015)
bass = lambda m, sec=.5: parts(m, sec, .32, [(1, 1, 1), (2, .4, .7), (3, .14, .5)], .006)


def ep(m, sec):
    n = int(sec * SR); t = np.arange(n) / SR; f = hz(m)
    return np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t / .22) * np.sin(2 * np.pi * f * 14 * t) * (f < 700) + .5 * np.exp(-t / .5) * np.sin(2 * np.pi * f * t)) * env(n, .004, .9)


def pad(m, sec, bright=1.7):
    n = int(sec * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for det in (-.07, 0, .08):
        f = hz(m + det)
        for k in range(1, 9):
            if f * k < 9000:
                x += np.sin(2 * np.pi * f * k * t + k * det * 40) / k ** bright
    a = min(.6, sec * .3); return x / 3 * np.minimum(1, t / a) * np.minimum(1, (sec - t) / a)


def noise(rng, sec, dec, lo, hi):
    n = int(sec * SR); x = np.fft.rfft(rng.standard_normal(n)); f = np.fft.rfftfreq(n, 1 / SR); x *= np.exp(-((np.log(np.maximum(f, 1)) - np.log((lo * hi) ** .5)) / (np.log(hi / lo) / 2)) ** 2)
    x = np.fft.irfft(x, n); return x / (np.abs(x).max() + 1e-9) * np.exp(-np.arange(n) / SR / dec) * np.minimum(1, np.arange(n) / 60)


def kick(sec=.4, lo=46, hi=95, dec=.16):
    t = np.arange(int(sec * SR)) / SR; return np.sin(2 * np.pi * np.cumsum(lo + hi * np.exp(-t / .03)) / SR) * np.exp(-t / dec)


def ge(up=1.0):
    """the low drum of a tabla pair: its pitch slides up"""
    t = np.arange(int(.55 * SR)) / SR; f = 78 + 34 * up * (1 - np.exp(-t / .07)); return (np.sin(2 * np.pi * np.cumsum(f) / SR) + .25 * np.sin(4 * np.pi * np.cumsum(f) / SR)) * np.exp(-t / .19) * np.minimum(1, t / .002)


def na(ring=1.0):
    """the high drum: a clear ring with a click"""
    t = np.arange(int(.45 * SR)) / SR; return sum(g * np.sin(2 * np.pi * f * t) * np.exp(-t / (d * ring)) for f, g, d in ((392, .9, .12), (784, .55, .10), (1176, .3, .07), (1570, .12, .05))) * np.minimum(1, t / .001)


def melody(rng, scale, steps, lo=0, hi=9, rest=.35):
    """a short tune in steps of the scale: mostly neighbours, now and then a jump, ends near home"""
    out, p = [], int(rng.integers(0, 5))
    for i in range(steps):
        if rng.random() < rest and i % 4:
            out.append(None); continue
        p += int(rng.choice([-2, -1, -1, 1, 1, 2, 4, -3])); p = lo + abs(p - lo); p = hi - abs(hi - p) if p > hi else p; out.append(p)
    out[-1] = None; out[-2 if steps > 2 else -1] = lo; return out


def score(style, N, bpm=None, key=0, payoff=4.0, seed=1):
    rng = np.random.default_rng(1000 + seed); bpm = bpm or BPM[style]; beat = 60 / bpm; dur = N / SR; out = np.zeros((N, 2)); hum = lambda: float(rng.normal(0, .004))

    def add(x, t, g=1.0, pan=0.0):
        i = int(max(0, t) * SR)
        if i < N:
            e = min(700, len(x)); x = np.r_[x[:-e], x[-e:] * np.linspace(1, 0, e)][:N - i] * g; out[i:i + len(x), 0] += x * (1 - max(0, pan)); out[i:i + len(x), 1] += x * (1 + min(0, pan))
    home = {'mallets': 62, 'tabla': 60, 'strings': 57, 'keys': 60, 'ticks': 57, 'bounce': 59}[style] + key
    scale = SCALE[{'mallets': 'penta', 'tabla': 'yaman', 'strings': 'minor', 'keys': 'major', 'ticks': 'minor', 'bounce': 'dorian'}[style]]
    deg = lambda p: home + 12 * (p // len(scale)) + scale[p % len(scale)]
    steps = 24 if style == 'tabla' and seed % 2 else 16                                  # odd seeds of tabla run in six, the others in eight
    A, B = melody(rng, scale, steps), melody(rng, scale, steps, 2, 11); form = [A, A, B, A]; bars = {'major': [0, 5, 3, 4], 'minor': [0, 5, 2, 6], 'penta': [0, 3, 1, 2], 'yaman': [0, 0, 4, 0], 'dorian': [0, 3, 0, 4]}
    chords = bars[{'mallets': 'penta', 'tabla': 'yaman', 'strings': 'minor', 'keys': 'major', 'ticks': 'minor', 'bounce': 'dorian'}[style]]; chords = chords[:1] + [chords[1 + (k + seed) % 3] for k in range(3)]
    s = beat / 4 if style in ('ticks',) else beat / 2; phrase = steps * s; k = 0; t = 0.0
    while t < dur:
        i = k % steps; tune = form[(k // steps) % 4]; hot = t >= payoff; calm = .58 * dur < t < .58 * dur + 2 * phrase / 2 and dur > 40; full = hot and not calm; on_ = i % 2 == 0; bar = int(k // (steps / 2)) % 4; root = chords[bar]
        p = tune[i]; h = t + hum(); v = .8 + .2 * rng.random()
        if style == 'mallets':
            if p is not None:
                add(mallet(deg(p) + 12), h, .11 * v, .4 if k % 2 else -.4)
            if on_:
                add(mallet(deg(root + [0, 2, 1, 3][i // 2 % 4])), h, .07 * v, -.2)
            if i % 8 == 0:
                add(bass(deg(root) - 24, .9), t, .20)
            if full:
                add(noise(rng, .07, .018, 5000, 11000), h, .022 if on_ else .038, .25)
                if i % 8 in (0, 5):
                    add(kick(dec=.12), t, .26)
        elif style == 'tabla':
            if i % (steps // 2) == 0:                                                     # the drone: four slow plucks, home, fifth, home, low home
                for q, m in enumerate((home - 5, home, home, home - 12)):
                    add(santoor(m) * .8, t + q * phrase / 8, .055, -.3 + .2 * q)
            if p is not None and (hot or i % 4 == 0):
                add(santoor(deg(p) + 12), h, .075 * v, .3)
            pat = 'G.n.t.G.n.n.' * 2 if steps == 24 else 'G.nn.nG.n.G.nn.t'
            c = pat[i]
            if hot or t > 1.2:
                w = 1 if full else .45
                if c == 'G':
                    add(ge(.6 + .6 * rng.random()), h, .24 * w, -.15)
                if c in 'nG':
                    add(na(), h, .085 * w * v, .2)
                if c == 't':
                    add(na(.35), h, .07 * w, .25)
                if full and rng.random() < .22:
                    add(na(.25), h + s / 2, .035, .25)
        elif style == 'strings':
            if i % 8 == 0:
                for q, m in enumerate((root, root + 2, root + 4)):
                    add(pad(deg(m) - (12 if q == 0 else 0), 4 * beat * 1.12), t, .055, (-.4, .4, 0)[q])
                add(bass(deg(root) - 24, 1.4), t, .20)
            if p is not None and full:
                add(pluck(deg(p) + 12), h, .055 * v, .3 if k % 4 else -.3)
            if on_:
                add(pluck(deg(root + [0, 4, 2, 4][i // 2 % 4])), h, .045 * v, -.25)
            if full and i % 8 == 4:
                add(noise(rng, .30, .09, 300, 1600), t, .05)
        elif style == 'keys':
            sw = .10 * beat if k % 2 else 0
            if i % 8 == 0 or (i % 8 == 5 and full):
                for q, m in enumerate((root, root + 2, root + 4, root + 6)):
                    add(ep(deg(m), 2.2 if i % 8 == 0 else .9), h + q * .008, .05 if i % 8 == 0 else .032, (-.35, -.1, .1, .35)[q])
            if i % 8 in (0, 3, 6):
                add(bass(deg(root) - 24, .7), t + sw, .20 if i % 8 == 0 else .12)
            if p is not None and hot and i % 4 != 1:
                add(ep(deg(p) + 12, .8), h + sw, .04 * v, .3)
            if hot or i % 4 == 0:
                add(noise(rng, .05, .012, 6000, 12000), h + sw, .020 if on_ else .032, .2)
            if full and i % 8 in (0, 5):
                add(kick(dec=.13), t, .30)
            if full and i % 8 == 4:
                add(noise(rng, .16, .05, 900, 5000), t, .075)
        elif style == 'ticks':
            add(pluck(deg(root) - (0 if i % 4 else 12)) * np.exp(-np.arange(int(1.1 * SR)) / SR / .07)[:len(pluck(60))], h, .10 if i % 4 == 0 else .052 * v, .3 if k % 2 else -.3)
            if i % 4 == 0:
                add(noise(rng, .03, .005, 2500, 7000), t, .07 if i % 8 == 0 else .045, .1)
            if i == 0:
                add(pad(deg(root) - 24, phrase * 1.05, 1.4), t, .085); add(bass(deg(root) - 24, 1.2), t, .18)
            if full and i in (0, 6, 10):
                add(kick(dec=.18), t, .30)
            if p is not None and hot and i % 2 == 0:
                add(mallet(deg(p) + 12), h, .05 * v, .2)
        elif style == 'bounce':
            if i % 8 in (0, 3, 4, 7):
                add(bass(deg(root + (2 if i % 8 == 7 else 0)) - 12, .34), h, .19, 0)
            if i % 8 in (2, 6):
                add(noise(rng, .10, .025, 1400, 5200), h, .085 if hot else .05, .15)
                for q, m in enumerate((root + 2, root + 4)):
                    add(pluck(deg(m)), h, .045, (-.35, .35)[q])
            if p is not None and hot:
                add(parts(deg(p) + 12, .34, .3, [(1, 1, 1), (2, .10, .6)], .02), h, .045 * v, .25)
            if full and on_ and i % 4 == 0:
                add(kick(dec=.12), t, .28)
            if full and not on_:
                add(noise(rng, .04, .010, 7000, 13000), h, .022, -.2)
        k += 1; t = k * s
    return out / (np.abs(out).max() + 1e-9) * .8


if __name__ == '__main__':
    import os, soundfile as sf
    d = sys.argv[1] if len(sys.argv) > 1 else '.'; os.makedirs(d, exist_ok=True)
    for st in BPM:
        for sd in (1, 2):
            x = score(st, 24 * SR, seed=sd, payoff=4); sf.write(os.path.join(d, f'{st}_{sd}.wav'), x.astype(np.float32), SR); print(st, sd, 'rms', round(float(np.sqrt((x ** 2).mean())), 3))
