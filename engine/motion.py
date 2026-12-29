"""How much of a video really MOVES, and how much is a still picture under a moving camera? (29 Dec 2026)
  python3 engine/motion.py <video.mp4> [more ...]
Five times a second it finds the camera move (shift, zoom, turn) between two frames, undoes it and looks at what still differs.
Title, captions and the handle are left out. A moment counts as moving when at least 4% of the picture moves by itself.
A flat picture stays flat when the camera glides over it; in 3D near and far things shift against each other, and that counts.
LIMITS: 3D videos at least 85% and never longer than 1.5 s without movement. Reels made only of AI video (--clips) at least 60% and 2.5 s.
Measured on 29 Dec: picture videos 20 to 54% (longest still stretch 3.6 to 7.8 s), our 3D 87 to 99% (0.2 to 0.8 s), the floor story, all AI video, 46% (3.6 s)."""
import cv2, sys, os, numpy as np
W, H, STEP, PART = 270, 480, .2, .04
MASK = np.ones((H, W), np.uint8); MASK[:int(.17 * H)] = 0; MASK[int(.60 * H):int(.86 * H)] = 0; MASK[int(.90 * H):] = 0


def own(a, b):
    """Share of the picture that moves by itself between two grey frames, or None at a cut."""
    pts = cv2.goodFeaturesToTrack(a, 300, .01, 6, mask=MASK)
    if pts is None or len(pts) < 12: return 0.
    q, st, _ = cv2.calcOpticalFlowPyrLK(a, b, pts, None, winSize=(21, 21), maxLevel=3); p, q = pts[st.ravel() == 1], q[st.ravel() == 1]
    if len(p) < 10: return None
    M, _ = cv2.estimateAffinePartial2D(p, q, method=cv2.RANSAC, ransacReprojThreshold=1.2)
    if M is None: return None
    w, v = cv2.warpAffine(a, M, (W, H)), cv2.warpAffine(np.ones_like(a), M, (W, H)); ok = (MASK > 0) & (v > 0)
    return float((cv2.absdiff(cv2.GaussianBlur(w, (5, 5), 0), cv2.GaussianBlur(b, (5, 5), 0))[ok] > 14).mean())


def measure(path):
    """(seconds, share of the time with own movement, longest stretch without it in seconds)"""
    c = cv2.VideoCapture(path); fps = c.get(5); k = max(1, int(round(fps * STEP))); prev = None; s = []; i = 0
    while c.grab():
        if i % k == 0:
            g = cv2.cvtColor(cv2.resize(c.retrieve()[1], (W, H), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
            if prev is not None:
                raw = float(np.abs(prev.astype(int) - g)[MASK > 0].mean()); h = [cv2.normalize(cv2.calcHist([x], [0], MASK, [32], [0, 256]), None) for x in (prev, g)]
                cut = (cv2.compareHist(h[0], h[1], cv2.HISTCMP_CORREL) < .75 and raw > 18) or raw > 38
                s.append(None if cut else own(prev, g))
            prev = g
        i += 1
    real = [x for x in s if x is not None]; share = float(np.mean([x > PART for x in real])) if real else 0.
    m = [x is None or x > PART for x in s]                                                    # a cut from still to still doesn't end the stretch
    for j in range(1, len(m) - 1):
        if m[j] and not m[j - 1] and not m[j + 1]: m[j] = False
    best = run = 0
    for x in m: run = 0 if x else run + 1; best = max(best, run)
    return i / fps, share, best * STEP


if __name__ == '__main__':
    clips = '--clips' in sys.argv; lo, hi = (.60, 2.5) if clips else (.85, 1.5)
    for p in [a for a in sys.argv[1:] if not a.startswith('--')]:
        d, a, b = measure(p); print(f"{os.path.basename(p):34s} {d:5.1f} s   moves {100 * a:3.0f}% of the time   longest still stretch {b:3.1f} s   {'ok' if a >= lo and b <= hi else 'LOOK'}")
