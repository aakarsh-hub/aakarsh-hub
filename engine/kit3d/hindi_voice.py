"""Makes the Hindi narrator (Raju in vidIQ, voice id zT03pEAEi0VHKciJODfn, licensed for posted videos) a touch deeper and calmer: the voice Aakarsh called "Perfect" on 30 Dec 2026.

  python3 hindi_voice.py <folder with the downloaded l0.mp3, l1.mp3, ...> <name> [--keep '{"3": {"0": 0.30, "2": 0.42}}']

Writes engine/vo/<name>/l0.mp3 ... (then: python3 make3d.py voice <name>).  For every line: the pitch goes from about 152 to 138 Hz (a line that starts higher stays a little higher, so the tune of the story is kept),
the vocal tract 3.5% larger, silence cut from both ends, pauses inside a line at most .27 s.  --keep gives a pause its own length: line 3, first pause .30 s, third pause .42 s.
Only for this narrator, who may be used this way; never to make one person sound like another.  Needs praat-parselmouth, soundfile, numpy, ffmpeg."""
import argparse, glob, json, os, re, subprocess, tempfile
import numpy as np, soundfile as sf, parselmouth
from parselmouth.praat import call
ENGINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def median(x, sr):
    f = parselmouth.Sound(x, sr).to_pitch_ac(time_step=.01, pitch_floor=70, pitch_ceiling=300).selected_array['frequency']; f = f[f > 0]; return float(np.median(f))


def cut(x, sr, keep, most=.27):
    h = int(.01 * sr); e = np.array([np.sqrt((x[k:k + 2 * h] ** 2).mean()) for k in range(0, len(x) - 2 * h, h)]); on = e > max(1e-4, np.percentile(e, 95) * .05); w = np.where(on)[0]
    a, b = max(0, w[0] * h - int(.03 * sr)), min(len(x), (w[-1] + 2) * h + int(.05 * sr)); rests, c = [], None
    for k in range(w[0], w[-1] + 1):
        if not on[k] and c is None:
            c = k
        if on[k] and c is not None:
            if (k - c) * .01 >= .2:
                rests.append((c * h, k * h))
            c = None
    out, p = [], a
    for j, (s, t) in enumerate(rests):
        k = int(min((t - s) / sr, keep.get(str(j), most)) * sr / 2); f = int(.012 * sr); l = x[p:s + k].copy(); r = t - k; l[-f:] *= np.linspace(1, 0, f); out.append(l); p = r; x[r:r + f] *= np.linspace(0, 1, f)
    out.append(x[p:b]); return np.concatenate(out)


if __name__ == '__main__':
    A = argparse.ArgumentParser(); A.add_argument('raw'); A.add_argument('name'); A.add_argument('--keep', default='{}'); o = A.parse_args(); keep = json.loads(o.keep); out = os.path.join(ENGINE, 'vo', o.name); os.makedirs(out, exist_ok=True)
    num = lambda f: int(re.search(r'l(\d+)\.\w+$', f).group(1))
    with tempfile.TemporaryDirectory() as d:
        files = {num(f): f for f in sorted(glob.glob(os.path.join(o.raw, 'l*.*'))) if re.search(r'l\d+\.(mp3|wav)$', f)}      # one file per line; .wav wins over .mp3
        for i in sorted(files):
            f = files[i]; w = os.path.join(d, 'a.wav'); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f, '-ac', '1', w], check=True); x, sr = sf.read(w); m = median(x, sr); y = cut(x.copy(), sr, keep.get(str(i), {}))
            z = call(parselmouth.Sound(y, sr), 'Change gender', 72, 320, .965, 138 * (m / 152) ** .45, .95, 1.0).values[0]; z = z / np.abs(z).max() * .89; sf.write(w, z, sr); subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', w, '-b:a', '192k', os.path.join(out, f'l{i}.mp3')], check=True)
            print(i, f'{len(x) / sr:.2f} -> {len(z) / sr:.2f} s, {median(y, sr):.0f} -> {median(z, sr):.0f} Hz')
