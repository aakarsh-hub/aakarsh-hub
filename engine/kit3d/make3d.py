"""Never Noticed 3D videos, start to finish.   python3 make3d.py <step> <scene> [options]
  voice  <scene> [--vo DIR] [--standin]  Liam's files (vo/<scene>/l0.mp3 ...) -> one track with the pauses of "gap", at his own pace + the time of every word
  stills <scene> [t,t,t...]              contact sheet to look at (no times given = one a second)
  frame  <scene> <second> [OUT.jpg]      one full-size picture without captions: the start frame for an AI video clip in our own look (weekly_batch_prompt.md V27 B)
  draft  <scene>                         a quick rough version (10 frames a second, half size, with the voice) to judge the movement: about 2 minutes
  render <scene>                         every frame, in pieces, on all processor cores. Safe to stop and start again: finished pieces are kept
  sound  <scene>                         voice + the channel's music + ambience + effects, at -14 LUFS
  finish <scene> [OUT.mp4]               join, add the sound, run every check
  all    <scene> [OUT.mp4]               voice, render, sound, finish
  film   <name>                          a film in two languages: <name>_hi draws the picture, <name>_en puts its own words on it; sound, checks, movement, videos_3d, light and AI-marked copies. Safe to start again
A scene is two files: scenes/<scene>.json (words, sounds) and scenes/<scene>.js (the 3D). README.md explains both."""
import concurrent.futures as cf, difflib, hashlib, itertools, json, math, os, re, subprocess, sys
import numpy as np
ROOT = os.path.dirname(os.path.abspath(__file__)); ENGINE = os.path.dirname(ROOT)
sys.path[:0] = [ROOT, ENGINE]
SR, FPS, SEG = 48000, 30, 75
PASS = dict(length=(20, 37), wpm=(135, 178), pauses=4, rest=(10, 24), tune=14, speech=95, move=8, first=8, cuts=1, loop=9, answer=5.2, calm=.35, lufs=(-15.2, -12.8), peak=-0.9)
REAL = dict(length=(20, 60), shot=7.0)                       # the realistic look ("look": "real" in the .json): several shots.  "long": true = just over a minute, 60.5 to 80 s
norm = lambda s: re.sub(r"[^a-z0-9' ]", ' ', s.lower().replace('’', "'").replace('-', ' ')).replace("'", '').split()
P = lambda n, *a: os.path.join(ROOT, 'out', n, *a)
read_ = lambda n: json.load(open(os.path.join(ROOT, 'scenes', n + '.json'), encoding='utf-8'))
def spec(n):
    """The scene's .json.  A version ("picture": "suitcase_hi" = another narration over a picture that exists) takes the look, the length rule, the clips and the music from the picture unless it says otherwise"""
    s = read_(n); b = read_(s['picture']) if s.get('picture') else {}; return {**{k: b[k] for k in ('look', 'long', 'clips', 'music') if k in b}, **s}
pic = lambda n: read_(n).get('picture', n)
layered = lambda n: bool(spec(n).get('layers') or spec(n).get('fit'))      # the picture is drawn once without words; every narration gets its own words laid over it
data = lambda n: json.load(open(os.path.join(ROOT, 'data', n + '.json')))
run = lambda *a: subprocess.run(a, check=True)


# ------------------------------------------------------------------ voice and word times
def standin(lines, wpm):
    """A free stand-in voice for building the scene before Liam is paid for: Kokoro if its files are here, else silence of the right length."""
    import engine as E
    try:
        return [E.tts(s, 1.04 * wpm / 195, 'am_michael') for s in lines], 'Kokoro stand-in'
    except Exception:
        return [(np.zeros(int(24000 * (len(s.split()) * 60 / wpm + .05)), np.float32), 24000) for s in lines], 'silent stand-in'


def spread(line, a, b):
    """Word times by length of the word, used when speech recognition isn't available or misses a word."""
    w = line.split(); k = [sum(c.isalnum() for c in x) + 1.5 + (2.5 if x[-1] in ',.?!:' else 0) for x in w]; t = sum(k); out = []; q = 0
    for x, y in zip(w, k):
        out.append(dict(w=x, s=round(a + (b - a) * q / t, 3), e=round(a + (b - a) * (q + y) / t, 3))); q += y
    return out


def hear(path):
    """Recognised words with times: [(word, start, end)], or None when the recogniser can't be loaded."""
    try:
        import soundfile as sf
        from faster_whisper import WhisperModel
        from scipy.signal import resample_poly
        x, sr = sf.read(path, dtype='float32', always_2d=True); g = math.gcd(sr, 16000)        # samples, not the path: its own file reader breaks with some PyAV versions
        m = WhisperModel('small.en', device='cpu', compute_type='int8')
        seg, _ = m.transcribe(resample_poly(x.mean(1), 16000 // g, sr // g).astype('float32'), beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        return [(x.word.strip(), x.start, x.end) for s in seg for x in s.words]
    except Exception as e:
        print('speech recognition not available:', str(e)[:120]); return None


def pauses(s, clips):
    """ "pause": {"7": [[2.05, .5]]} = half a second more silence at second 2.05 of line 7 (inside a pause the narrator makes anyway) """
    out = []
    for i, (a, sr) in enumerate(clips):
        for t, k in sorted(s.get('pause', {}).get(str(i), []), reverse=True):
            a = np.r_[a[:int(t * sr)], np.zeros(int(k * sr), a.dtype), a[int(t * sr):]] if k > 0 else np.r_[a[:int(t * sr)], a[int((t - k) * sr):]]
        out.append((a, sr))
    return out


def track(n, s, clips, usual):
    """The lines one after the other with the pauses of "gap".  "with": "film_en" (in the picture's own .json) leaves room after every line for the longer of the two narrations; "fit": true (in the version's .json) starts every line where the picture's own line starts"""
    import engine as E
    sr = clips[0][1]; gap = list(s.get('gap', [usual] * len(clips))); L = s['say']; t = .10; out = []; late = 0
    if s.get('with'):
        o = read_(s['with']); other = pauses(o, [E.vo_line(os.path.join(ENGINE, 'vo', o.get('vo', s['with'])), i) for i in range(len(clips))])
        more = [len(b) / sb - len(a) / sr for (a, _), (b, sb) in zip(clips, other)]; gap = [max(g, m + .15) for g, m in zip(gap, more)]; late = max(0, more[-1])      # late: the other narration's last line needs its calm end as well
    at_ = [l['start'] for l in data(s['picture'])['lines']] if s.get('fit') else None
    for i, (a, _) in enumerate(clips):
        if at_:
            if t > at_[i] + .02:
                raise SystemExit(f'{n}: line {i - 1} is {t - at_[i]:.2f} s too long for the picture (shorten it, never speed it up)')
            t = at_[i]
        out.append(dict(say=L[i], start=round(t, 3), end=round(t + len(a) / sr, 3))); t += len(a) / sr + (.10 if at_ else gap[i])
    dur = data(s['picture'])['dur'] if at_ else math.ceil((out[-1]['end'] + late + s.get('tail', .5)) * FPS) / FPS; v = np.zeros(int(dur * sr), np.float32)
    for l, (a, _) in zip(out, clips):
        i = int(l['start'] * sr); v[i:i + len(a)] = a[:len(v) - i]
    return v, out, dur


def link(n):
    """Ties a second narration to its picture: for every frame of the version the second of the picture, so that the same thing is said and shown at the same time.  "anchor": {"7": [["tips", "झुकती"]]} ties words inside a line: the version's word, the picture's word"""
    s = spec(n)
    if not s.get('picture'):
        return
    d, D = data(n), data(s['picture']); clean = lambda x: re.sub(r'[^\w\u0900-\u097f]', '', x.lower())
    if d.get('lang') != 'hi':                                   # small captions: up to about 22 letters at a time, never across a comma or a full stop
        d['lang'] = s.get('lang', 'en')
        for l in d['lines']:
            W = l['words']; i = g = 0
            while i < len(W):
                j = i
                while j < len(W) - 1 and W[j]['w'][-1] not in ',.?!:':
                    j += 1
                part = [len(w['w']) + 1 for w in W[i:j + 1]]; k = max(1, math.ceil((sum(part) - 1) / 23)); best = None
                for cut in itertools.combinations(range(1, len(part)), k - 1):
                    e = [0, *cut, len(part)]; m = max(sum(part[a:b]) for a, b in zip(e, e[1:])); best = min(best or (m, e), (m, e))
                for a, b in zip(best[1], best[1][1:]):
                    for w in W[i + a:i + b]:
                        w['g'] = g
                    g += 1
                i = j + 1
            for w in W:                                          # "show": {"twenty": "20"} = what is written when the narrator says it
                x = w['w'].strip(',.?!:'); w['w'] = w['w'].replace(x, s.get('show', {}).get(x, x)) if x else w['w']
    if not s.get('fit'):
        from scipy.interpolate import PchipInterpolator
        A = [(0, 0)]
        for i, (l, p) in enumerate(zip(d['lines'], D['lines'])):
            A.append((l['start'], p['start']))
            for a, b in s.get('anchor', {}).get(str(i), []):
                x = [w for w, o in zip(l.get('hi') or l['words'], l['say'].split()) if clean(o) == clean(a)]; y = [w for w, o in zip(p.get('hi') or p['words'], p['say'].split()) if clean(o) == clean(b)]
                if not x or not y:
                    raise SystemExit(f'{n}: anchor {a} / {b} not found in line {i}')
                A.append((x[0]['s'], y[0]['s']))
        A.append((d['dur'], D['dur'])); x, y = zip(*sorted(A)); N = round(d['dur'] * FPS); d['warp'] = [round(float(v), 4) for v in PchipInterpolator(x, y)(np.minimum(np.arange(N + 2) / FPS, d['dur']))]
        q = np.diff(d['warp'])[:N] * FPS; print('  the picture runs at ' + ', '.join(f'{(b[1] - a[1]) / (b[0] - a[0]):.2f}' for a, b in zip(sorted(A)[1:], sorted(A)[2:])) + f' of its own speed (line by line and between the anchors); at any moment {q.min():.2f} to {q.max():.2f}')
    json.dump(d, open(os.path.join(ROOT, 'data', n + '.json'), 'w'), indent=1, ensure_ascii=False)


def voice(n, vo=None, stand=False):
    if spec(n).get('lang') == 'hi':
        return voice_hi(n, vo)
    import engine as E, soundfile as sf
    s = spec(n); L = s['say']; target = s.get('wpm', 155); vo = vo or os.path.join(ENGINE, 'vo', s.get('vo', n)); os.makedirs(P(n), exist_ok=True); os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    take = [(os.path.join(vo, os.path.dirname(str(t))), os.path.basename(str(t))) for t in s.get('takes', range(len(L)))]      # "takes": which recording each line uses, [0, 1, 3] or [0, "uk/1", 2]: leaves a line out or swaps one without renaming files
    if len(take) != len(L):
        raise SystemExit(f'{n}.json: {len(take)} takes for {len(L)} lines')
    have = all(os.path.exists(os.path.join(d, f'l{i}.mp3')) for d, i in take)
    if have and not stand:
        raw = [E.vo_line(*t) for t in take]; words = sum(len(x.split()) for x in L); talk = sum(len(a) / sr for a, sr in raw)
        gaps = sum(s.get('gap', [.3] * len(L))[:-1]); tempo = s.get('tempo') or (1.0 if s.get('picture') or s.get('narrator') else float(np.clip(talk / max(.1, words * 60 / target - gaps), .95, 1.06))); clips = pauses(s, [E.vo_line(*t, tempo=tempo) for t in take]); who = s.get('narrator') or f'Liam at tempo {tempo:.2f}'
    else:
        if not stand:
            print(f'No voice files l0.mp3 to l{len(L) - 1}.mp3 in {vo}: using a stand-in. Not for publishing.')
        clips, who = standin(L, target)
    sr = clips[0][1]; v, out, dur = track(n, s, clips, .3); sf.write(P(n, 'voice.wav'), v, sr)
    heard = None if 'silent' in who else hear(P(n, 'voice.wav')); same = 0
    for l in out:
        l['words'] = spread(l['say'], l['start'], l['end'])
    if heard:
        A = [(i, j, norm(w['w'])) for i, l in enumerate(out) for j, w in enumerate(l['words'])]; a = [''.join(digits(x[2])) for x in A]; b = [''.join(digits(norm(w))) for w, _, _ in heard]
        for i, j, k in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
            for q in range(k):
                li, wi, _ = A[i + q]; w = out[li]['words'][wi]; w['s'], w['e'], w['ok'] = round(float(heard[j + q][1]), 3), round(float(heard[j + q][2]), 3), 1; same += 1
        for l in out:                                         # words the recogniser missed share the time between their neighbours; keep everything in order and inside its line
            W = l['words']; i = 0
            while i < len(W):
                if W[i].get('ok'):
                    i += 1; continue
                j = i
                while j < len(W) and not W[j].get('ok'):
                    j += 1
                a0 = W[i - 1]['e'] if i else l['start']; b0 = W[j]['s'] if j < len(W) else l['end']
                for q, x in enumerate(spread(' '.join(w['w'] for w in W[i:j]), a0, max(b0, a0 + .08 * (j - i)))):
                    W[i + q].update(s=x['s'], e=x['e'])
                i = j
            for q, w in enumerate(W):                         # the recogniser often starts the word after a pause inside the pause: a word can't start in a silence
                for x, y in rests_in(P(n, 'voice.wav')):
                    if l['start'] < x and y < l['end'] and x - .10 <= w['s'] < y - .04 and (q == 0 or W[q - 1]['s'] < x - .10):
                        w['s'], w['e'] = y, max(w['e'], y + .08)
                        if q:
                            W[q - 1]['e'] = min(W[q - 1]['e'], max(x + .03, W[q - 1]['s'] + .05))
            for q, w in enumerate(W):
                w.pop('ok', None); w['s'] = round(max(w['s'], l['start'] - .02 if q == 0 else W[q - 1]['s'] + .04), 3); w['e'] = round(max(w['e'], w['s'] + .05), 3)
    for li, fix in s.get('times', {}).items():               # word times put right by hand: {"9": [[number of the word, from, to], ...]}, in seconds after the start of the line
        for q, a, b in fix:
            out[int(li)]['words'][q].update(s=round(out[int(li)]['start'] + a, 3), e=round(out[int(li)]['start'] + b, 3))
    nw = sum(len(x.split()) for x in L)
    json.dump(dict(name=n, dur=round(dur, 4), voice=who, lines=out, hot=s.get('hot', [])), open(os.path.join(ROOT, 'data', n + '.json'), 'w'), indent=1)
    link(n); q = delivery(P(n, 'voice.wav')); print(f'{n}: {who}, {dur:.2f} s, {nw} words, {nw / dur * 60:.0f} words a minute, {q[0]} pauses of 0.3 s or more, {q[1]:.0f}% silence' + (f', voice moves {q[2]:.0f} semitones' if q[2] else '') + (f', {same} of {nw} word times from the recording' if heard else ', word times estimated'))
    for i, l in enumerate(out):
        print(f"  {i} {l['start']:5.2f}-{l['end']:5.2f}  " + ' '.join(f"{w['w']}@{w['s']:.2f}" for w in l['words']))


# ------------------------------------------------------------------ Hindi: the narrator speaks Hindi, the captions are English (kit.js, "small captions")
def plain_hi(x):
    """Devanagari without the marks that people and the listening model write differently"""
    x = x.translate({0x93C: None, 0x901: 0x902, 0x95B: 0x91C, 0x95E: 0x92B, 0x95C: 0x921, 0x95D: 0x922, 0x958: 0x915, 0x959: 0x916, 0x95A: 0x917, 0x200C: None, 0x200D: None})
    return re.sub(r'[^\u0900-\u0963a-z0-9]', '', x.lower())


def hear_hi(path, spans):
    """Hindi words with times, from the big multilingual model, each line on its own (over a minute at once it skips lines)"""
    import soundfile as sf
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    x, sr = sf.read(path, dtype='float32', always_2d=True); g = math.gcd(sr, 16000); x = resample_poly(x.mean(1), 16000 // g, sr // g).astype('float32'); out = []
    m = WhisperModel('deepdml/faster-whisper-large-v3-turbo-ct2', device='cpu', compute_type='int8')
    for a, b in spans:
        a = max(0, a - .08); q = np.r_[np.zeros(1600, np.float32), x[int(a * 16000):int((b + .10) * 16000)], np.zeros(4800, np.float32)]
        seg, _ = m.transcribe(q, language='hi', beam_size=5, word_timestamps=True, condition_on_previous_text=False)
        out.append([(w.word.strip(), w.start + a - .1, w.end + a - .1) for s in seg for w in s.words])
    return out


def voice_hi(n, vo=None):
    """ "lang": "hi": "say" = the Hindi lines, "cap" = for each line [[Hindi words, English caption], ...] in the order they are spoken (all Hindi words of the line, once) """
    import engine as E, soundfile as sf
    s = spec(n); L = s['say']; vo = vo or os.path.join(ENGINE, 'vo', s.get('vo', n)); os.makedirs(P(n), exist_ok=True); os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    clips = pauses(s, [E.vo_line(vo, i) for i in range(len(L))]); sr = clips[0][1]; v, out, dur = track(n, s, clips, .2); sf.write(P(n, 'voice.wav'), v, sr)
    heard = hear_hi(P(n, 'voice.wav'), [(l['start'], l['end']) for l in out]); rests = rests_in(P(n, 'voice.wav')); good = tot = 0
    for li, l in enumerate(out):
        rec = [(plain_hi(w), a, b) for w, a, b in heard[li]]; rc = [(c, a + (b - a) * (k + .5) / len(w)) for w, a, b in rec if w for k, c in enumerate(w)]
        words = l['say'].split(); sc = []; at_ = []
        for w in words:
            at_.append(len(sc)); sc += list(plain_hi(w))
        X, Y = [0], [l['start'] + .02]
        for i, j, k in difflib.SequenceMatcher(None, sc, [c for c, _ in rc], autojunk=False).get_matching_blocks():
            for q in range(k):
                if rc[j + q][1] > Y[-1]:
                    X.append(i + q + .5); Y.append(rc[j + q][1]); good += 1
        tot += len(sc); X.append(len(sc)); Y.append(max(l['end'] - .04, Y[-1] + .01)); hi = []
        for w, a, b in zip(words, at_, at_[1:] + [len(sc)]):
            t0, t1 = (float(np.interp(q, X, Y)) for q in (a, b))
            for x, y in rests:                               # a word can't start or end inside a silence
                if x - .06 < t0 < y - .02 and y < l['end']:
                    t0 = y
                if x + .02 < t1 < y + .06 and x > l['start']:
                    t1 = x
            hi.append(dict(w=w, s=round(t0, 3), e=round(max(t1, t0 + .06), 3)))
        for a, b in zip(hi, hi[1:]):
            a['e'] = min(a['e'], b['s']) if b['s'] > a['s'] + .05 else a['e']; b['s'] = max(b['s'], round(a['s'] + .05, 3))
        l['hi'] = hi; l['words'] = []; k = 0; cap = s['cap'][li]
        if [plain_hi(w) for h, _ in cap for w in h.split()] != [plain_hi(w) for w in words]:
            raise SystemExit(f'line {li}: the Hindi words of "cap" are not those of "say"')
        for g, (h, en) in enumerate(cap):
            m = len(h.split()); a, b = hi[k]['s'], hi[k + m - 1]['e']; k += m
            l['words'] += [dict(w, g=g) for w in spread(en, a, b)]
    nw = sum(len(x.split()) for x in L); json.dump(dict(name=n, dur=round(dur, 4), voice=s.get('narrator', 'Hindi narrator'), lang='hi', lines=out, hot=s.get('hot', [])), open(os.path.join(ROOT, 'data', n + '.json'), 'w'), indent=1, ensure_ascii=False)
    link(n); q = delivery(P(n, 'voice.wav')); print(f'{n}: {dur:.2f} s, {nw} Hindi words, {nw / dur * 60:.0f} a minute, {q[0]} pauses of 0.3 s or more, {q[1]:.0f}% silence, voice moves {q[2]:.0f} semitones, {100 * good / tot:.0f}% of the letters found in the recording')
    for i, l in enumerate(out):
        print(f"  {i} {l['start']:5.2f}-{l['end']:5.2f}  " + ' '.join(f"{w['w']}@{w['s']:.2f}" for w in l['hi'])); print('       ' + ' | '.join(' '.join(w['w'] for w in l['words'] if w['g'] == g) + f"@{next(w['s'] for w in l['words'] if w['g'] == g):.2f}" for g in range(len(s['cap'][i]))))


_RESTS = {}


def rests_in(path, short=.2):
    """The silences of the narration: [(from, to)] in seconds, 0.2 s or longer"""
    k = (path, os.path.getmtime(path))
    if k not in _RESTS:
        import soundfile as sf
        x, sr = sf.read(path); x = x if x.ndim == 1 else x.mean(1); h = int(.01 * sr); e = np.array([np.sqrt((x[i:i + 2 * h] ** 2).mean()) for i in range(0, len(x) - 2 * h, h)]); off = e <= max(1e-4, np.percentile(e, 95) * .06); out, a = [], None
        for i, q in enumerate(np.r_[off, False]):
            if q and a is None:
                a = i
            elif not q and a is not None:
                if (i - a) * .01 >= short:
                    out.append((round(a * .01, 3), round(i * .01, 3)))
                a = None
        _RESTS[k] = out
    return _RESTS[k]


def delivery(path):
    """How the narration sounds: (pauses of 0.3 s or more, share of the time that is silence, how many semitones the voice moves over), or None for the last when parselmouth is missing.
    Our picture videos with Liam, which Aakarsh prefers: 11-13% silence and 17-18 semitones. The flat stand-in voice: 10 semitones."""
    import soundfile as sf
    x, sr = sf.read(path); x = x if x.ndim == 1 else x.mean(1); h = int(.01 * sr); e = np.array([np.sqrt((x[i:i + 2 * h] ** 2).mean()) for i in range(0, len(x) - 2 * h, h)]); on = e > max(1e-4, np.percentile(e, 95) * .06); i = np.where(on)[0]
    if not len(i):
        return 0, 0, None
    run_, runs = 0, []
    for q in on[i[0]:i[-1] + 1]:
        if q:
            runs.append(run_ * .01); run_ = 0
        else:
            run_ += 1
    tune = None
    try:
        import parselmouth
        f = parselmouth.Sound(x, sr).to_pitch_ac(time_step=.01, pitch_floor=70, pitch_ceiling=350).selected_array['frequency']; f = f[f > 0]; st = 12 * np.log2(f / np.median(f)); st = st[np.abs(st) < 14]; tune = float(np.percentile(st, 95) - np.percentile(st, 5))
    except Exception:
        pass
    return sum(r >= .3 for r in runs), 100 * sum(r for r in runs if r >= .15) / (len(x) / sr), tune


def at(d, a):
    """A time in the spec: seconds, or [line, "word", offset]."""
    if isinstance(a, (int, float)):
        return float(a)
    li, w = a[0], ''.join(norm(a[1])); hit = [x for x in d['lines'][li]['words'] if ''.join(norm(x['w'])) == w]
    if not hit:
        raise SystemExit(f'line {li} has no word "{a[1]}"')
    return hit[0]['s'] + (a[2] if len(a) > 2 else 0)


# ------------------------------------------------------------------ pictures
def stamp(n):
    h = hashlib.sha256(); m = pic(n)
    for f in ('kit.js', 'nev.js', 'stage.html', f'scenes/{m}.js', f'data/{m}.json') + ((f'data/{n}.json',) if m != n else ()) + (('real.js', 'props.js') if spec(n).get('look') == 'real' else ()) + tuple(q for q in ('people.js', 'plane.js', 'cine.js', 'land.js') if f"'../{q}'" in open(os.path.join(ROOT, 'scenes', m + '.js')).read()):
        h.update(open(os.path.join(ROOT, f), 'rb').read())
    for c in spec(n).get('clips', []):                      # AI video clips between the 3D shots
        h.update(open(clip_file(c), 'rb').read())
    return h.hexdigest()


def clip_file(c):
    f = os.path.join(ENGINE, 'clips', c + '.mp4')
    if not os.path.exists(f):
        raise SystemExit(f'"clips" names {c}, but {f} is missing')
    return f


def clips(n):
    """Cuts the AI clips named in the scene's .json ("clips": ["br_cloud"]) into single pictures, 30 a second and 1080x1920: data/clips/<name>/0001.jpg ..."""
    for c in spec(n).get('clips', []):
        f, d = clip_file(c), os.path.join(ROOT, 'data', 'clips', c); j = os.path.join(d, 'n.json')
        if os.path.exists(j) and os.path.getmtime(j) > os.path.getmtime(f):
            continue
        os.makedirs(d, exist_ok=True)
        for x in os.listdir(d):
            os.remove(os.path.join(d, x))
        run('ffmpeg', '-loglevel', 'error', '-y', '-i', f, '-an', '-vf', 'framerate=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920', '-q:v', '2', os.path.join(d, '%04d.jpg'))
        json.dump(dict(n=len([x for x in os.listdir(d) if x.endswith('.jpg')])), open(j, 'w')); print(f'clip {c}: {json.load(open(j))["n"]} pictures')


def inside(n):
    """What the scene itself says: its sounds (K.sfx), backgrounds (K.bed) and the seconds of its cuts (K.shots)"""
    if not re.search(r'K\.(sfx|bed|shots)\(', open(os.path.join(ROOT, 'scenes', pic(n) + '.js')).read()):
        return dict(fx=[], beds=[], cuts=[])
    f = P(n, 'inside.json'); st = stamp(n)
    if not os.path.exists(f) or json.load(open(f)).get('stamp') != st:
        import shoot
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b, pg, _ = shoot.open_scene(p, n); d = pg.evaluate('inside()'); b.close()
        json.dump(dict(d, stamp=st), open(f, 'w'))
    return json.load(open(f))


def pieces(n, sub, st, N, seg, how=(), end='mp4'):
    """Draws a film in pieces into out/<n>/<sub>, on all cores.  Finished pieces are kept; they are thrown away when the scene has changed (st)"""
    d = P(n, sub); os.makedirs(d, exist_ok=True); sf_ = os.path.join(d, 'stamp.txt')
    if not os.path.exists(sf_) or open(sf_).read() != st:
        for f in os.listdir(d):
            os.remove(os.path.join(d, f))
        open(sf_, 'w').write(st)
    todo = [(a, min(N, a + seg)) for a in range(0, N, seg)]; f = lambda a: os.path.join(d, f's{a:05d}.{end}'); left = [x for x in todo if not os.path.exists(f(x[0]))]
    print(f'{n}: {N} frames ({sub}), {len(left)} of {len(todo)} pieces to draw', flush=True)
    work = lambda x: subprocess.run([sys.executable, os.path.join(ROOT, 'shoot.py'), n, *how, str(x[0]), str(x[1]), f(x[0])]).returncode
    with cf.ThreadPoolExecutor(max(1, os.cpu_count() or 1)) as ex:
        for x, r in zip(left, ex.map(work, left)):
            print(f'  frames {x[0]}-{x[1]}', 'done' if r == 0 else 'FAILED', flush=True)
    miss = [x for x in todo if not os.path.exists(f(x[0]))]
    if miss:
        raise SystemExit(f'{len(miss)} pieces missing: run render again')
    lst, out = P(n, sub + '.txt'), P(n, {'seg': 'silent'}.get(sub, sub) + ('.mov' if end == 'mov' else '.mp4')); open(lst, 'w').write(''.join(f"file '{sub}/s{a:05d}.{end}'\n" for a, _ in todo)); run('ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out); return out


def render(n):
    N = round(data(n)['dur'] * FPS)
    if not layered(n):
        pieces(n, 'seg', stamp(n), N, SEG)
    else:                                                       # the picture once without words, then this narration's own words
        pieces(pic(n), 'clean', stamp(pic(n)), N, SEG, ('--plain',)); pieces(n, 'words', stamp(n), N, 450, ('--words',), 'mov')
    print('all pieces drawn')


def draft(n):
    N = round(data(n)['dur'] * 10); cores = max(1, os.cpu_count() or 1); cut = [round(i * N / cores) for i in range(cores + 1)]; f = [P(n, f'draft{i}.mp4') for i in range(cores)]
    jobs = [subprocess.Popen([sys.executable, os.path.join(ROOT, 'shoot.py'), n, '--draft', str(cut[i]), str(cut[i + 1]), f[i]]) for i in range(cores)]
    if any(j.wait() for j in jobs):
        raise SystemExit('the draft failed')
    open(P(n, 'draft.txt'), 'w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in f)); out = P(n, 'draft.mp4')
    run('ffmpeg', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', P(n, 'draft.txt'), '-i', P(n, 'voice.wav'), '-map', '0:v', '-map', '1:a', '-vf', 'scale=540:960', '-c:v', 'libx264', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', out)
    D, med, first, cuts, _ = movement(out); print(f'{n}: {out}  movement {med:.1f}, first second {first:.1f}, cuts {cuts}')
    run('ffmpeg', '-loglevel', 'error', '-y', '-i', out, '-vf', f'fps=5,scale=160:-1,tile=15x{-(-(N // 2) // 15)}', '-frames:v', '1', '-q:v', '3', P(n, 'draft.jpg')); print('  strip, 5 a second:', P(n, 'draft.jpg'))


# ------------------------------------------------------------------ sound
def lufs(x):
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'ebur128', '-f', 'null', '-'], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode()
    return float(p.split('Integrated loudness:')[1].split('I:')[1].split('LUFS')[0])


def tame(x):
    """The narrator's loudest syllables come down a little (2:1 above -12 dB, nothing above -6 dB). Without this the volume step at the end had to squash them, and the voice sounded pressed"""
    y = subprocess.run(['ffmpeg', '-loglevel', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-af', 'acompressor=threshold=0.25:ratio=2:attack=2:release=100:knee=3:detection=peak,alimiter=limit=0.5:attack=4:release=80:level=0:latency=1', '-f', 'f32le', '-'], input=x.astype(np.float32).tobytes(), capture_output=True).stdout
    y = np.frombuffer(y, np.float32).reshape(-1, 2).astype(float); return np.pad(y, ((0, max(0, len(x) - len(y))), (0, 0)))[:len(x)]


def foley(E, R, k, a):
    """one sound: [seconds, from second, speed] works for the engine's own sounds (pop, ding, thud ...) just as for the recordings"""
    if len(a) == 3 and k != 'vox' and dict.__contains__(E.FOLEY, k):
        x = np.asarray(E.FOLEY[k](R), float)[int((a[1] or 0) * SR):]; x = np.interp(np.arange(0, len(x) - 1, a[2] or 1), np.arange(len(x)), x)
        return x[:int(a[0] * SR)] if a[0] else x
    return E.FOLEY[k](R, *a)


def sound(n):
    import engine as E, soundfile as sf
    from scipy.signal import resample_poly
    s, d = spec(n), data(n); N = round(d['dur'] * FPS) * SR // FPS; v, sr = sf.read(P(n, 'voice.wav')); v = resample_poly(v, SR // sr, 1); v = np.pad(v, (0, max(0, N - len(v))))[:N]; quiet = np.abs(v).max() < 1e-4; V = np.stack([v, v], 1); lvl = lambda x, t: x * 10 ** ((t - lufs(x)) / 20)
    if not quiet:
        V = lvl(tame(lvl(V, -16)), -16)                                     # the loudest syllables come down here, so that nothing has to squash them at the end
    m = s.get('music', {}); drop = at(d, m.get('drop', s['answer'])); mus = E.music(N / SR, N, m.get('bpm', 112), m.get('prog', 0), payoff=drop) if m.get('style', 'pulse') == 'pulse' else __import__('scores').score(m['style'], N, m.get('bpm'), m.get('key', 0), drop, m.get('seed', 1)); L = int(.5 * SR); r = np.linspace(0, 1, L)[:, None]; mus[N - L:] = mus[N - L:] * (1 - r) + mus[:L] * r; mus = lvl(mus, m.get('lufs', -34))
    talk = np.convolve((np.abs(v) > .01).astype(float), np.ones(9600) / 9600, 'same') > .04; duck = np.convolve(talk.astype(float), np.ones(7200) / 7200, 'same'); mus *= (1.6 - .6 * duck)[:, None]
    F = np.zeros((N, 2)); R = np.random.default_rng(11)
    own = inside(n)
    for q in s.get('fx', []) + own['fx']:
        i = int(at(d, q['at']) * SR)
        if 0 <= i < N:
            x = foley(E, R, q['k'], q.get('args', [])); x = (x / (np.abs(x).max() + 1e-9) * q.get('g', .5) * .30)[:N - i]; pan = .15 * math.sin(i); F[i:i + len(x), 0] += x * (1 - pan); F[i:i + len(x), 1] += x * (1 + pan)
    F = np.tanh(F * 1.2) / 1.2; A = np.zeros((N, 2))
    for q in s.get('ambience', []) + own['beds']:                           # ["rain", -41] for the whole video, or ["wind", -39, from, to]
        x = np.asarray(E.AMBIENCE[q[0]](R, N / SR))[:N]; x = np.pad(x, (0, N - len(x))); x = x / (np.sqrt((x ** 2).mean()) + 1e-9) * 10 ** (q[1] / 20); t = np.arange(N) / SR
        if len(q) > 2:
            a, b = at(d, q[2]), at(d, q[3]); x = x * np.clip((t - a) / .5, 0, 1) * np.clip((b - t) / .5, 0, 1)
        A += np.stack([x, x], 1)
    if not quiet and d.get('lines'):                                        # THE FIRST SENTENCE HAS TO BE CRYSTAL CLEAR: while it is spoken, effects and backgrounds stay far below it
        first = np.clip((d['lines'][0]['end'] + .25 - np.arange(N) / SR) / .3, 0, 1) * np.maximum(duck, .75); F *= (1 - .7 * first)[:, None]; A *= (1 - .6 * first)[:, None]; mus *= (1 - .37 * first)[:, None]
    mix = V + mus + F + A; mix = mix * 10 ** ((-14 - lufs(mix)) / 20); over = 20 * math.log10(np.abs(mix).max() / .79 + 1e-9); tmp = P(n, 'mix.wav'); sf.write(tmp, np.clip(mix, -1.5, 1.5).astype(np.float32), SR, subtype='FLOAT')
    run('ffmpeg', '-loglevel', 'error', '-y', '-i', tmp, *(['-af', 'alimiter=limit=0.79:attack=5:release=60:level=0:latency=1'] if over > 0 else []), '-ar', '48000', '-c:a', 'pcm_s16le', P(n, 'sound.wav'))   # ONE fixed volume for the whole film: loudnorm used to ride the volume up and down whenever a peak was too high, and that squashed the narrator; now only a single peak is held
    if over > 1.5:
        print(f'LOOK at {n}: the loudest moment of the sound was {over:.1f} dB too high and is held by the limiter')
    k = duck > .6; q = lambda x: 20 * np.log10(np.sqrt((x[k] ** 2).mean()) + 1e-9) if k.any() else 0
    print(f'{n}: voice is {q(V) - q(mus):.0f} dB above the music and {q(V) - q(F):.0f} dB above the effects' if not quiet else f'{n}: no voice in this track (stand-in)')


# ------------------------------------------------------------------ finish and check
def movement(f):
    D = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'fps=4,scale=48:84:flags=bilinear', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    a = np.frombuffer(r, np.uint8).reshape(-1, 84, 48, 3).astype(int); d = np.abs(a[1:] - a[:-1]).mean((1, 2, 3)); med = np.median(d)
    # a cut is ONE frame that jumps while its neighbours move calmly; a fast swing of the camera changes many frames in a row and is fine
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=48:84:flags=bilinear', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    b = np.frombuffer(r, np.uint8).reshape(-1, 84, 48, 3).astype(np.int16); e = np.array([np.abs(b[k + 1] - b[k]).mean() for k in range(len(b) - 1)]); cuts = []
    for k in range(len(e)):
        near = np.r_[e[max(0, k - 4):k], e[k + 1:k + 5]]
        if e[k] > 14 and e[k] > 2.5 * near.max():
            cuts.append(round((k + 1) / FPS, 1))
    return D, float(med), float(d[:4].mean()), cuts, float(np.abs(a[0] - a[-1]).mean())


NUM = {w: str(i) for i, w in enumerate('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split())}
digits = lambda ws: [NUM.get(w, w) for w in ws]                              # the listening model writes "13" where the script says "thirteen"


def check(n, f):
    d = data(n); D, med, first, cuts, _ = movement(f); g = lambda ss: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', *ss, '-i', f, '-frames:v', '1', '-vf', 'scale=108:192', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).astype(int)
    a0, a1, z0, z1 = g([]), g(['-ss', '0.034']), g(['-sseof', '-0.085']), g(['-sseof', '-0.05']); loop = float(np.abs(a0 - z1).mean()); flow = float((np.abs(a1 - a0).mean() + np.abs(z1 - z0).mean()) / 2)      # flow = how much the picture changes there anyway, from one frame to the next
    p = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'loudnorm=print_format=json', '-f', 'null', '-'], capture_output=True).stderr.decode(); j = json.loads(p[p.rindex('{'):p.rindex('}') + 1])
    hi = d.get('lang') == 'hi'; nw = sum(len(l['say'].split()) for l in d['lines'])
    if hi:                                                  # Hindi: compared letter by letter, line by line, with the music and the sounds on
        heard = hear_hi(P(n, 'sound.wav'), [(l['start'], l['end']) for l in d['lines']]); one = lambda l, h: (''.join(plain_hi(w) for w in l['say'].split()), ''.join(plain_hi(w) for w, _, _ in h)); pairs = [one(l, h) for l, h in zip(d['lines'], heard)]
        match = round(100 * 2 * sum(k for x, y in pairs for _, _, k in difflib.SequenceMatcher(None, x, y, autojunk=False).get_matching_blocks()) / max(1, sum(len(x) + len(y) for x, y in pairs)))
    else:
        said = norm(' '.join(l['say'] for l in d['lines'])); heard = hear(P(n, 'sound.wav')); match = round(100 * difflib.SequenceMatcher(None, digits(said), digits(norm(' '.join(w for w, _, _ in heard))), autojunk=False).ratio()) if heard else None
    rests, quiet, tune = delivery(P(n, 'voice.wav')); fr = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height,nb_frames,r_frame_rate', '-of', 'csv=p=0', f]).decode().strip(); size = os.path.getsize(f) / 1e6; r = PASS; w = nw / D * 60; ans = at(d, spec(n)['answer'])
    import re, soundfile as sf
    x, sr = sf.read(P(n, 'voice.wav')); calm = (len(x) - np.where(np.abs(x) > .02)[0][-1]) / sr; end = d['lines'][-1]['say'].strip()        # a last line that only the replay completes sounds cut off (Aakarsh, 23 Dec)
    real = spec(n).get('look') == 'real'; plan = inside(n)['cuts'] if real else []; longest = max(b - a for a, b in zip([0] + plan, plan + [D]))
    if real:
        r = dict(r, length=(60.5, 80) if spec(n).get('long') else REAL['length'])
    whole = end[-1] in '.!?।' and not re.search(r"\b(ask|asks|wonder|wonders|why|and|to|because|that|time)[.!?]*$", end, re.I)
    rows = [('voice', hi or d['voice'].startswith('Liam') or d['voice'] == spec(n).get('narrator'), d['voice']), ('size', fr.startswith('1080,1920,30/1'), fr), ('length', r['length'][0] <= D <= r['length'][1], f'{D:.1f} s'), ('words a minute', r['wpm'][0] <= w <= r['wpm'][1], f'{w:.0f}'),
            ('pauses', rests >= r['pauses'] and r['rest'][0] <= quiet <= r['rest'][1], f'{rests} of 0.3 s or more, {quiet:.0f}% of the time silent'), ('voice movement', tune is None or tune >= r['tune'], 'not checked (pip install praat-parselmouth)' if tune is None else f'{tune:.0f} semitones (our picture videos 17-18, a flat voice 10)'),
            ('answer said by', ans <= r['answer'], f'{ans:.1f} s'), ('movement', med >= r['move'], f'{med:.1f} (our picture videos score about 3, the hits 12 to 30)'), ('movement, first second', first >= r['first'], f'{first:.1f}'),
            ('cuts', len(cuts) <= r['cuts'], f'{len(cuts)} {cuts}') if not real else ('shots', longest <= REAL['shot'] and len(cuts) >= .5 * len(plan), f'{len(plan) + 1} shots, {D / (len(plan) + 1):.1f} s each, the longest {longest:.1f} s; {len(cuts)} of {len(plan)} cuts seen'), ('loop join', loop <= max(r['loop'], 1.6 * flow), f'{loop:.1f} difference between last and first frame ({flow:.1f} between two frames there)'), ('ending', whole and calm >= r['calm'], f'"{end}" and then {calm:.1f} s (a finished sentence, then {r["calm"]} s or more)'), ('loudness', r['lufs'][0] <= float(j['input_i']) <= r['lufs'][1], f"{j['input_i']} LUFS"),
            ('peak', float(j['input_tp']) <= r['peak'], f"{j['input_tp']} dB"), ('speech understood', match is None or match >= (88 if hi else r['speech']), 'not checked' if match is None else f'{match}%'), ('file', size < 95, f'{size:.0f} MB')]
    for a, ok, b in rows:
        print(f"  {'ok  ' if ok else 'LOOK'} {a}: {b}")
    k = max(1, round(D)); run('ffmpeg', '-loglevel', 'error', '-y', '-i', f, '-vf', f'fps=1,scale=216:384,tile=11x{-(-k // 11)}', '-frames:v', '1', '-q:v', '3', P(n, 'sheet.jpg')); print('  contact sheet:', P(n, 'sheet.jpg'), '(look at it with the sound off: is every second clear?)'); return all(x[1] for x in rows)


def finish(n, out=None):
    out = out or P(n, n + '.mp4'); run('ffmpeg', '-loglevel', 'error', '-y', *(['-i', P(n, 'silent.mp4'), '-i', P(n, 'sound.wav'), '-map', '0:v', '-map', '1:a'] if not layered(n) else ['-i', P(pic(n), 'clean.mp4'), '-i', P(n, 'sound.wav'), '-i', P(n, 'words.mov'), '-filter_complex', '[2:v]scale=out_color_matrix=bt709:out_range=tv,format=yuva444p[w];[0:v][w]overlay=format=yuv420,format=yuv420p[v]', '-map', '[v]', '-map', '1:a']), '-c:v', 'libx264', '-crf', '20', '-preset', 'slow', *(['-maxrate', '9M', '-bufsize', '18M'] if spec(n).get('look') == 'real' else []), '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out)
    print(f'{n}: {out}'); ok = check(n, out); print('all checks passed' if ok else 'look at the lines marked LOOK'); return ok


def film(name):
    """<name>_hi and <name>_en over one picture, from the drawing to the files that are sent and posted.  Voices, scene and draft must be right before.  Start it in the background: about 75 minutes, finished pieces are kept"""
    import shutil, time
    both = [name + x for x in ('_hi', '_en') if os.path.exists(os.path.join(ROOT, 'scenes', name + x + '.json'))]; bad = []; V = os.path.join(os.path.dirname(ENGINE), 'videos_3d'); os.makedirs(V, exist_ok=True)
    if not both:
        raise SystemExit(f'no scenes/{name}_hi.json or {name}_en.json')
    for n in both:                                              # the Hindi version first: the English lines start where its lines start
        if not (os.path.exists(P(n, 'voice.wav')) and os.path.exists(os.path.join(ROOT, 'data', n + '.json'))):
            voice(n)
    for n in both:
        t0 = time.time(); clips(n); render(n); sound(n); f = P(n, n + '.mp4'); ok = finish(n)
        m = subprocess.run([sys.executable, os.path.join(ENGINE, 'motion.py'), f], capture_output=True, text=True); print(m.stdout.strip() or m.stderr[-300:]); bad += [] if ok and m.stdout.strip().endswith('ok') else [n]
        shutil.copy(f, os.path.join(V, n + '.mp4')); run('ffmpeg', '-loglevel', 'error', '-y', '-i', f, '-vf', 'scale=720:1280', '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-maxrate', '2700k', '-bufsize', '5400k', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', P(n, n + '_light.mp4'))
        try:                                                    # the marked copy is for Facebook, which has no switch for "made with AI" in its scheduling
            import c2pa                                         # noqa: F401
        except ImportError:
            subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'c2pa-python'])
        k = subprocess.run([sys.executable, os.path.join(ENGINE, 'ai_mark.py'), f, P(n, n + '_ai.mp4')], capture_output=True, text=True); mb = lambda x: os.path.getsize(x) / 1e6 if os.path.exists(x) else 0
        print(f"{n}: videos_3d/{n}.mp4 {mb(f):.0f} MB, to send: {n}_light.mp4 {mb(P(n, n + '_light.mp4')):.0f} MB, for Facebook: " + (f'{n}_ai.mp4' if k.returncode == 0 else 'NO marked copy: ' + k.stderr[-200:]) + f', {(time.time() - t0) / 60:.0f} minutes', flush=True)
    print(f'FILM {name}: ' + ('everything ok' if not bad else 'LOOK at ' + ', '.join(bad)), flush=True); return not bad


if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) < 2:
        raise SystemExit(__doc__)
    step, n, rest = a[0], a[1], a[2:]; opt = {'--vo': None}; stand = '--standin' in rest; rest = [x for x in rest if x != '--standin']
    if '--vo' in rest:
        i = rest.index('--vo'); opt['--vo'] = rest[i + 1]; del rest[i:i + 2]
    if step in ('voice', 'all'):
        voice(n, opt['--vo'], stand)
    if step in ('stills', 'frame', 'draft', 'render', 'sound', 'finish', 'all'):
        clips(n)
    if step == 'stills':
        import shoot
        shoot.stills(n, [float(x) for x in rest[0].split(',')] if rest else [i + .5 for i in range(int(data(n)['dur']))], cols=int(rest[1]) if len(rest) > 1 else 8)
    if step == 'frame':
        import shoot
        from playwright.sync_api import sync_playwright
        out = rest[1] if len(rest) > 1 else P(n, f'frame_{float(rest[0]):05.2f}.jpg'); os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        with sync_playwright() as p:
            b, pg, errs = shoot.open_scene(p, n); open(out, 'wb').write(shoot.grab(pg, float(rest[0]), True)); b.close()
        print(out)
    if step == 'draft':
        draft(n)
    if step in ('render', 'all'):
        render(n)
    if step in ('sound', 'all'):
        sound(n)
    if step in ('finish', 'all'):
        finish(n, rest[0] if rest else None)
    if step == 'film':
        sys.exit(0 if film(n) else 1)
