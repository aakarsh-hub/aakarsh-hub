"""Is this still our narrator? Compares recordings with Liam's own (engine/vo/seat, noises, planes, street) and says SAME VOICE or ANOTHER VOICE.
ElevenLabs retires its default voices, Liam among them, on 31 December 2026: his number may then give a different voice without a word of warning (STYLE.md "v26").

    python3 engine/same_voice.py <folder with l0.mp3, l1.mp3, ...  or single .mp3/.wav files>      # compare with Liam
    python3 engine/same_voice.py --as engine/vo/<name> <new folder>                               # compare with another reference, for example the new narrator

First time in a workspace:  pip install --break-system-packages torch --index-url https://download.pytorch.org/whl/cpu
It uses the small speaker model of Resemblyzer (Apache 2.0), fetched from PyPI once. Give it at least 20 seconds of speech."""
import glob, os, subprocess, sys, tempfile, zipfile
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); LIAM = [os.path.join(HERE, 'vo', n) for n in ('seat', 'noises', 'planes', 'street')]
SAME, OTHER = .93, .82      # 29 Dec 2026: Liam's 24 folders .971 to .993, Liam straight from ElevenLabs .972, a 2-second sample of him .827; Adam, Bill, Callum, Chris, Eric, Harry, Roger, Will .62 to .75; Kokoro .69 to .75


def model():
    import torch
    d = os.path.join(tempfile.gettempdir(), 'resemblyzer_model'); pt = os.path.join(d, 'resemblyzer', 'pretrained.pt')
    if not os.path.exists(pt):
        os.makedirs(d, exist_ok=True); subprocess.run([sys.executable, '-m', 'pip', 'download', '-q', 'resemblyzer==0.1.4', '--no-deps', '-d', d], check=True)
        zipfile.ZipFile(glob.glob(os.path.join(d, '*.whl'))[0]).extract('resemblyzer/pretrained.pt', d)

    class Net(torch.nn.Module):
        def __init__(s):
            super().__init__(); s.lstm = torch.nn.LSTM(40, 256, 3, batch_first=True); s.linear = torch.nn.Linear(256, 256); s.relu = torch.nn.ReLU()

        def forward(s, m):
            _, (h, _) = s.lstm(m); e = s.relu(s.linear(h[-1])); return e / torch.norm(e, dim=1, keepdim=True)
    n = Net(); n.load_state_dict(torch.load(pt, map_location='cpu', weights_only=False)['model_state'], strict=False); return n.eval()


def mel(sr=16000, nfft=400, n=40):
    f = lambda h: np.where(h < 1000, h / (200 / 3), 15 + np.log(np.maximum(h, 1e-9) / 1000) / (np.log(6.4) / 27)); g = lambda m: np.where(m < 15, m * 200 / 3, 1000 * np.exp((m - 15) * np.log(6.4) / 27))
    p = g(np.linspace(f(np.array(0.)), f(np.array(sr / 2)), n + 2)); q = np.linspace(0, sr / 2, nfft // 2 + 1); W = np.zeros((n, len(q)))
    for i in range(n):
        W[i] = np.maximum(0, np.minimum((q - p[i]) / (p[i + 1] - p[i]), (p[i + 2] - q) / (p[i + 2] - p[i + 1]))) * 2 / (p[i + 2] - p[i])
    return W


def load(p):
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    e = np.array([np.sqrt((x[i:i + 480] ** 2).mean()) for i in range(0, len(x) - 480, 480)]); on = e > .05 * np.percentile(e, 95); on = np.convolve(on, np.ones(7), 'same') > 0      # leave out the pauses
    x = np.concatenate([x[i * 480:(i + 1) * 480] for i in range(len(on)) if on[i]]) if on.any() else x; return x * 10 ** ((-30 - 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)) / 20)


def files(a):
    return sorted(glob.glob(os.path.join(a, '*.mp3')) + glob.glob(os.path.join(a, '*.wav'))) if os.path.isdir(a) else [a]


def embed(net, fs, W=mel()):
    import torch
    x = np.concatenate([load(f) for f in fs]); x = np.pad(x, 200, mode='reflect'); w = np.hanning(401)[:-1]; S = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, 400)[::160] * w, axis=1)) ** 2
    M = (S @ W.T).astype(np.float32); k = 160
    if len(M) < k:
        M = np.pad(M, ((0, k - len(M)), (0, 0)))
    with torch.no_grad():
        e = net(torch.from_numpy(np.stack([M[i:i + k] for i in range(0, len(M) - k + 1, 60)]))).numpy()
    e = e.mean(0); return e / np.linalg.norm(e)


if __name__ == '__main__':
    a = sys.argv[1:]; ref = LIAM
    if a and a[0] == '--as':
        ref, a = [a[1]], a[2:]
    if not a:
        sys.exit(__doc__)
    net = model(); R = embed(net, sum((files(r) for r in ref), []))
    for d in a:
        s = float(R @ embed(net, files(d))); print(f"{d:60s} {s:.3f}  " + ('SAME VOICE' if s >= SAME else 'ANOTHER VOICE' if s < OTHER else 'NOT SURE: record more (20 seconds at least) or let Aakarsh listen'))
