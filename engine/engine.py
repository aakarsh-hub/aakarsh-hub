"""Never Noticed — batch 2 engine.
Photo-real close-up opening, question spoken in the first second, no dead air,
answer by ~6 s, bonus fact, either/or question, follow prompt, seamless loop."""
import math, os, subprocess, hashlib, wave
import numpy as np
import skia
import soundfile as sf

W, H, FPS = 1080, 1920, 30
IW, IH = 1152, 2048
BASE = W / IW            # 0.9375, image fills the frame exactly at zoom 1
SR = 48000
ROOT = os.path.dirname(os.path.abspath(__file__))
YEL, RED, GRN, BLU, WHT = "#FFD400", "#FF3B30", "#34C759", "#4FC3FF", "#FFFFFF"


def C(hexs, a=1.0):
    h = hexs.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return skia.Color(r, g, b, int(max(0, min(1, a)) * 255))


def P(col, a=1.0, **kw):
    return skia.Paint(AntiAlias=True, Color=C(col, a), **kw)


_FONTS = {}


def font(weight, size):
    key = (weight, round(size, 1))
    if key not in _FONTS:
        w = {"black": skia.FontStyle.kBlack_Weight, "xbold": skia.FontStyle.kExtraBold_Weight,
             "bold": skia.FontStyle.kBold_Weight, "semi": skia.FontStyle.kSemiBold_Weight}[weight]
        tf = skia.Typeface.MakeFromName("Inter", skia.FontStyle(w, skia.FontStyle.kNormal_Width, skia.FontStyle.kUpright_Slant))
        _FONTS[key] = skia.Font(tf, size)
    return _FONTS[key]


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def prog(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def ease(k):
    return k * k * (3 - 2 * k)


def e_out(k):
    return 1 - (1 - k) ** 3


def e_back(k):
    c = 1.70158
    return 1 + (c + 1) * (k - 1) ** 3 + c * (k - 1) ** 2


def lerp(a, b, k):
    return a + (b - a) * k


def text_c(c, s, x, y, size, col="#FFFFFF", weight="black", a=1.0, stroke=0, track=0):
    f = font(weight, size)
    w = f.measureText(s) + track * max(0, len(s) - 1)
    x0 = x - w / 2
    if track:
        for ch in s:
            if stroke:
                c.drawString(ch, x0, y, f, skia.Paint(AntiAlias=True, Color=C("#000000", a), Style=skia.Paint.kStroke_Style, StrokeWidth=stroke, StrokeJoin=skia.Paint.kRound_Join))
            c.drawString(ch, x0, y, f, P(col, a))
            x0 += f.measureText(ch) + track
        return w
    if stroke:
        c.drawString(s, x0, y, f, skia.Paint(AntiAlias=True, Color=C("#000000", a), Style=skia.Paint.kStroke_Style, StrokeWidth=stroke, StrokeJoin=skia.Paint.kRound_Join))
    c.drawString(s, x0, y, f, P(col, a))
    return w


# --------------------------------------------------------------------------------------------- voice
_K = None


def kokoro():
    global _K
    if _K is None:
        from kokoro_onnx import Kokoro
        _K = Kokoro("/home/claude/tts/kokoro-v1.0.onnx", "/home/claude/tts/voices-v1.0.bin")
    return _K


def tts(s, speed, voice="af_heart"):
    d = os.path.join(ROOT, "voice")
    os.makedirs(d, exist_ok=True)
    p = os.path.join(d, hashlib.md5(f"{voice}|{speed}|{s}".encode()).hexdigest()[:12] + ".wav")
    if os.path.exists(p):
        return sf.read(p, dtype="float32")
    sig, sr = kokoro().create(s, voice=voice, speed=speed, lang="en-us")
    sig = np.asarray(sig, dtype=np.float32)
    env = np.convolve(np.abs(sig), np.ones(240) / 240, mode="same")
    idx = np.where(env > 0.012)[0]
    if len(idx):
        sig = sig[max(0, idx[0] - int(0.015 * sr)): idx[-1] + int(0.04 * sr)]
    sf.write(p, sig, sr)
    return sig, sr


def vo_line(d, i, whisper=False, sr=24000, tempo=1.0):
    """Load a pre-made voiceover line (l{i}.mp3), speed it up without changing pitch, trim silence, level it."""
    p = os.path.join(d, f"l{i}.mp3")
    af = ["-af", f"atempo={tempo:.3f}"] if abs(tempo - 1.0) > 1e-3 else []
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, *af, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    sig = np.frombuffer(raw, np.float32).copy()
    env = np.convolve(np.abs(sig), np.ones(240) / 240, mode="same")
    idx = np.where(env > 0.008)[0]
    if len(idx):
        sig = sig[max(0, idx[0] - int(0.02 * sr)): idx[-1] + int(0.06 * sr)]
    act = sig[np.abs(sig) > 0.01]
    rms = np.sqrt((act ** 2).mean()) if len(act) else 0.1
    sig *= (0.14 * (0.8 if whisper else 1.0)) / max(rms, 1e-4)
    pk = np.abs(sig).max()
    if pk > 0.97:
        sig *= 0.97 / pk
    return sig.astype(np.float32), sr


# --------------------------------------------------------------------------------------------- grade
_GRADE = None


def grade_layer():
    """vignette + darker top/bottom so text always reads, plus light film grain"""
    global _GRADE
    if _GRADE is None:
        s = skia.Surface(W, H)
        c = s.getCanvas()
        c.clear(C("#000000", 0))
        c.drawRect(skia.Rect(0, 0, W, H), skia.Paint(Shader=skia.GradientShader.MakeRadial(
            (W / 2, H * 0.5), 1150, [C("#000000", 0), C("#000000", 0), C("#000000", 0.55)], [0, 0.55, 1])))
        c.drawRect(skia.Rect(0, 0, W, 640), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [(0, 0), (0, 640)], [C("#000000", 0.55), C("#000000", 0)])))
        c.drawRect(skia.Rect(0, 1220, W, H), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [(0, 1220), (0, H)], [C("#000000", 0), C("#000000", 0.7)])))
        rng = np.random.default_rng(3)
        g = skia.Paint()
        for _ in range(7000):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            g.setColor(C("#FFFFFF" if rng.random() > 0.5 else "#000000", 0.04))
            c.drawRect(skia.Rect(x, y, x + 2, y + 2), g)
        _GRADE = s.makeImageSnapshot()
    return _GRADE


_IMGS = {}


def load_img(name):
    if name not in _IMGS:
        _IMGS[name] = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(ROOT, "img", name + ".jpg")))
    return _IMGS[name]


# --------------------------------------------------------------------------------------------- video
CAP_X, CAP_Y, CAP_W = 520, 1420, 760   # captions: clear of right-hand buttons (x>930) and bottom text (y>1540)
BADGE_Y, END_Y = 364, 1292
STAMP_MAX = 1240   # lowest edge of a screen-positioned stamp
SUBSHOTS = [(1.18, 70, -40), (1.08, -80, 30), (1.26, 30, 60), (1.12, -50, -60)]   # zoom, shift (image px at 1x)
TAG_Y = 800        # end tagline


class Video:
    LOOP = 0.3

    def __init__(self, spec):
        self.sp = spec
        self.KEYS = {w.upper() for w in spec.get("keys", ())}   # v14: words drawn in a second colour (cyan) in captions
        self.name = spec["name"]
        if spec.get("loop"):                 # v15: seamless loop — longer visual crossfade into frame 0, audio flows back into the start
            self.LOOP = 0.5
        self.narrate()
        self.groups = self.caption_groups()

    # narration: one clip per line, tight gaps, no dead air
    def narrate(self):
        self.L, self.words, parts = [], [], []
        t, sr = 0.0, 24000
        for i, ln in enumerate(self.sp["lines"]):
            fl = ln.get("fl", "")
            pc = self.sp.get("pace", {})
            if i:
                t += pc.get("gapN", 0.16) if "N" in fl else pc.get("gap", 0.07)
                if "P" in fl:
                    t += pc.get("preP", 0.0)
            sp = pc.get("hook", 1.16) if "H" in fl else (pc.get("payoff", 1.04) if "P" in fl else pc.get("speed", 1.1))
            if self.sp.get("vo"):
                vi = ln.get("vo_i", i)
                sig, sr = vo_line(self.sp["vo"], vi, vi in self.sp.get("vo_whisper", ()), tempo=self.sp.get("vo_tempo", 1.0))
            else:
                sig, sr = tts(ln["say"], sp, self.sp.get("voice", "af_heart"))
            d = len(sig) / sr
            self.L.append(dict(ln, start=t, end=t + d))
            toks = ln["say"].split()
            wts = [sum(ch.isalnum() for ch in w) + 1.5 + (2.5 if w[-1] in ",.?!:" else 0) for w in toks]
            tot, acc = sum(wts), 0.0
            for w, wt in zip(toks, wts):
                self.words.append((i, w, t + d * acc / tot, t + d * (acc + wt) / tot))
                acc += wt
            pad = int(t * sr) - sum(len(p) for p in parts)
            parts.append(np.zeros(max(0, pad), np.float32))
            parts.append(sig)
            t += d
        self.vsr = sr
        self.voice = np.concatenate(parts)
        self.DUR = round(t + 0.45, 2)
        self.iP = next((i for i, l in enumerate(self.L) if "P" in l.get("fl", "")), 1)

    def caption_groups(self):
        runs, cur = [], []
        for i, wd in enumerate(self.words):
            cur.append(wd)
            if wd[1][-1] in ",.?!:" or i == len(self.words) - 1 or self.words[i + 1][0] != wd[0]:
                runs.append(cur)
                cur = []
        out = []
        for r in runs:
            n = len(r)
            k = max(1, math.ceil(n / 3))
            sizes = [n // k + (1 if j < n % k else 0) for j in range(k)]
            i = 0
            for s in sizes:
                out.append(r[i:i + s])
                i += s
        return out

    def line_at(self, t):
        return max([i for i, l in enumerate(self.L) if t >= l["start"] - 0.04] or [0])

    # camera: each line names a zoom and a focus point in image pixels
    def cam(self, t):
        i = self.line_at(t)
        cur = self.L[i]
        prev = self.L[i - 1] if i else cur
        a = prev.get("cam", self.sp["cam0"])
        b = cur.get("cam", a)
        if i == 0:
            a = b = cur.get("cam", self.sp["cam0"])
        if cur.get("img", self.sp.get("img")) != prev.get("img", self.sp.get("img")):
            a = b                       # hard cut to a new photo: no pan between photos
        k = ease(prog(t, cur["start"] - 0.05, cur["start"] + 0.55))
        z = lerp(a[0], b[0], k) * (1 + 0.035 * prog(t, cur["start"], cur["end"] + 0.3))
        cx, cy = lerp(a[1], b[1], k), lerp(a[2], b[2], k)
        newimg = i > 0 and cur.get("img", self.sp.get("img")) != prev.get("img", self.sp.get("img"))
        punch = 0.05 * math.exp(-max(0, t - cur["start"]) * 7) if ("P" in cur.get("fl", "") or "N" in cur.get("fl", "") or newimg) else 0
        q, tq = self.subshot(i, t)
        if q:                                     # hard reframe inside a long line: a new shot every ~1.6 s
            zm, dx, dy = SUBSHOTS[(q - 1 + i) % len(SUBSHOTS)]
            z *= zm
            cx += dx / z
            cy += dy / z
            punch += 0.045 * math.exp(-max(0, t - tq) * 8)
        z *= 1 + punch
        s = BASE * z
        cx = clamp(cx, W / 2 / s, IW - W / 2 / s)
        cy = clamp(cy, H / 2 / s, IH - H / 2 / s)
        return s, cx, cy

    def subshot(self, i, t):
        """Which sub-shot of line i is on screen at t (0 = the line's own framing) and when it started."""
        if not self.sp.get("subshots"):
            return 0, 0.0
        l = self.L[i]
        end = self.L[i + 1]["start"] if i + 1 < len(self.L) else self.DUR
        d = end - l["start"]
        n = max(1, round(d / self.sp.get("shot_len", 1.6)))
        if n == 1:
            return 0, 0.0
        q = min(n - 1, int((t - l["start"]) / (d / n)))
        return max(0, q), l["start"] + max(0, q) * d / n

    def subshot_times(self):
        out = []
        for i, l in enumerate(self.L):
            end = self.L[i + 1]["start"] if i + 1 < len(self.L) else self.DUR
            d = end - l["start"]
            n = max(1, round(d / self.sp.get("shot_len", 1.6))) if self.sp.get("subshots") else 1
            out += [l["start"] + q * d / n for q in range(1, n)]
        return out

    def to_screen(self, cam, x, y):
        s, cx, cy = cam
        return W / 2 + (x - cx) * s, H / 2 + (y - cy) * s

    # ---- optional motion clip that replaces the first photo while that photo is on screen
    def _clip_dir(self, clip):
        d = os.path.join(ROOT, "clipcache", os.path.basename(clip).rsplit(".", 1)[0])
        if not os.path.isdir(d):
            os.makedirs(d)
            subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-vf",
                            f"fps={FPS},scale={IW}:{IH}:force_original_aspect_ratio=increase,crop={IW}:{IH}",
                            "-q:v", "2", os.path.join(d, "%04d.jpg")], check=True)
        return d, sorted(os.listdir(d))

    def clip_frame(self, t, i):
        lc = self.L[i].get("clip")              # per-line mechanism clip: plays from the start of that line
        if lc:
            if not hasattr(self, "_lclips"):
                self._lclips = {}
            if i not in self._lclips:
                d, files = self._clip_dir(lc)
                self._lclips[i] = (d, files, {})
            d, files, cache = self._lclips[i]
            n = min(max(int((t - self.L[i]["start"]) * FPS), 0), len(files) - 1)
            if n not in cache:
                cache.clear()
                cache[n] = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(d, files[n])))
            return cache[n]
        pclip = self.sp.get("pclip")
        if pclip:
            if not hasattr(self, "_pclip"):
                d, files = self._clip_dir(pclip)
                ip = next(j for j, l in enumerate(self.L) if "P" in l.get("fl", ""))
                self._pclip = (d, files, ip, {})
            d, files, ip, cache = self._pclip
            if i == ip:
                n = min(max(int((t - self.L[ip]["start"]) * FPS), 0), len(files) - 1)
                if n not in cache:
                    cache.clear()
                    cache[n] = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(d, files[n])))
                return cache[n]
        clip = self.sp.get("clip")
        if not clip:
            return None
        if not hasattr(self, "_clip"):
            d = os.path.join(ROOT, "clipcache", os.path.basename(clip).rsplit(".", 1)[0])
            if not os.path.isdir(d):
                os.makedirs(d)
                subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-vf",
                                f"fps={FPS},scale={IW}:{IH}:force_original_aspect_ratio=increase,crop={IW}:{IH}",
                                "-q:v", "2", os.path.join(d, "%04d.jpg")], check=True)
            files = sorted(os.listdir(d))
            base = self.sp.get("img")
            k = 0
            while k < len(self.L) and self.L[k].get("img", base) == base:
                k += 1
            self._clip = (d, files, k, {})
        d, files, k, cache = self._clip
        if i >= k:
            return None
        n = min(int(t * FPS), len(files) - 1)
        if n not in cache:
            cache.clear()
            cache[n] = skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(os.path.join(d, files[n])))
        return cache[n]

    # ---- frame
    def frame(self, c, t, base=True):
        i = self.line_at(t)
        ln = self.L[i]
        img = self.clip_frame(t, i) or load_img(ln.get("img", self.sp.get("img")))
        cam = self.cam(t)
        s, cx, cy = cam
        c.save()
        c.translate(W / 2, H / 2)
        c.scale(s, s)
        c.translate(-cx, -cy)
        c.drawImageRect(img, skia.Rect(0, 0, IW, IH), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
        c.restore()
        c.drawImage(grade_layer(), 0, 0)

        te = self.DUR - self.LOOP - self.sp.get("endsec", 1.7)
        ova = 1 - prog(t, te - 0.15, te + 0.15) if self.sp.get("tagline") else 1
        if ova > 0:
            if ova < 1:
                c.saveLayerAlpha(None, int(255 * ova))
            act = []
            for j, l in enumerate(self.L):           # overlays belong to the line that starts them
                for ov in l.get("ov", []):
                    t0 = l["start"] + ov.get("at", 0)
                    t1 = (self.L[j + ov.get("span", 1)]["start"] if j + ov.get("span", 1) < len(self.L) else self.DUR) + 0.15
                    if t0 - 0.01 <= t <= t1:
                        act.append((ov, t0, t1))
            if self.sp.get("one_label"):             # v16: only the newest text label is on screen
                worded = [a for a in act if a[0]["k"] in ("label", "stamp", "counter") or (a[0]["k"] == "glow" and a[0].get("text"))]
                keep = max(worded, key=lambda a: a[1])[0] if worded else None
                act = [(ov if ov is keep or ov["k"] != "glow" else {k: v for k, v in ov.items() if k != "text"}, t0, t1)
                       for ov, t0, t1 in act if ov is keep or ov["k"] not in ("label", "stamp", "counter")]
            for ov, t0, t1 in act:
                self.overlay(c, t, cam, ov, t0, t1)
            if ova < 1:
                c.restore()

        p1 = self.L[self.iP]["start"]
        if t >= p1:
            fa = 0.32 * math.exp(-(t - p1) * 10)
            if fa > 0.004:
                c.drawRect(skia.Rect(0, 0, W, H), P("#FFFFFF", fa))
        for j, l in enumerate(self.L):            # flash on photo cuts
            cut = j > 0 and l.get("img", self.sp.get("img")) != self.L[j - 1].get("img", self.sp.get("img"))
            if ("N" in l.get("fl", "") or cut) and t >= l["start"]:
                fa = (0.5 if "N" in l.get("fl", "") else 0.22) * math.exp(-(t - l["start"]) * (12 if "N" in l.get("fl", "") else 18))
                if fa > 0.004:
                    c.drawRect(skia.Rect(0, 0, W, H), P("#FFFFFF", fa))

        self.hook_title(c, t)
        self.hud(c, t)
        self.end_chips(c, t)
        self.karaoke(c, t)
        self.tagline(c, t)
        self.series(c, t)
        text_c(c, "@nevernoticed.daily", W / 2, 1668, 30, "#FFFFFF", "semi", a=0.55)
        if base and t > self.DUR - self.LOOP:
            k = prog(t, self.DUR - self.LOOP, self.DUR)
            c.saveLayerAlpha(None, int(255 * ease(k)))
            self.frame(c, 0.0, base=False)
            c.restore()

    # ---- the question on screen: big for the first line, then a small title that stays
    def hook_title(self, c, t):
        l1, l2 = self.sp["title"]
        off = self.sp.get("title_secs")               # v16: the title leaves after this many seconds
        ta = 1 - prog(t, off, off + 0.25) if off else 1
        if ta <= 0:
            return
        e0 = self.L[0]["end"]
        k = ease(prog(t, e0 + 0.05, e0 + 0.45))
        y0 = lerp(380, 250, k)
        sz = lerp(84, 50, k)
        pop = 1 + 0.12 * (1 - e_out(prog(t, 0, 0.25)))
        c.save()
        c.translate(W / 2, y0)
        c.scale(pop, pop)
        for j, (line, col) in enumerate(((l1, WHT), (l2, YEL))):
            f = font("black", sz)
            w = f.measureText(line)
            zz = min(1.0, 960 / max(1, w * pop))
            c.save()
            c.translate(0, j * sz * 1.12)
            c.scale(zz, zz)
            text_c(c, line, 0, 0, sz, col, "black", a=ta, stroke=sz * 0.2)
            c.restore()
        c.restore()

    # ---- v14 HUD: one persistent counter for what-ifs ("YEAR 2026" -> "YEAR ∞"), value pops when it changes
    # spec "hud": {"label": "YEAR", "at": [[line_index, "2026"], [3, "2100"], ...]}
    def hud(self, c, t):
        h = self.sp.get("hud")
        if not h:
            return
        cur, ts = None, 0
        for li, val in h["at"]:
            if li < len(self.L) and t >= self.L[li]["start"] - 0.05:
                cur, ts = val, self.L[li]["start"]
        if cur is None:
            return
        a = ease(prog(t, ts - 0.05, ts + 0.15)) if ts == self.L[h["at"][0][0]]["start"] else 1
        te = self.DUR - self.LOOP - self.sp.get("endsec", 1.7)
        a *= 1 - 0.6 * prog(t, te - 0.1, te + 0.2)
        e0 = self.L[0]["end"]
        a *= ease(prog(t, e0 + 0.35, e0 + 0.7))       # waits until the big hook title has shrunk
        pop = 1 + 0.18 * (1 - e_out(prog(t, ts, ts + 0.3)))
        f1, f2 = font("black", 34), font("black", 44)
        s1, s2 = h["label"].upper() + "  ", str(cur)
        w1, w2 = f1.measureText(s1), f2.measureText(s2)
        w = w1 + w2
        c.save()
        c.translate(W / 2, BADGE_Y)
        c.drawRoundRect(skia.Rect(-w / 2 - 26, -42, w / 2 + 26, 18), 28, 28, P("#000000", 0.62 * a))
        c.drawString(s1, -w / 2, 0, f1, P(WHT, a))
        c.save()
        c.translate(-w / 2 + w1 + w2 / 2, -12)
        c.scale(pop, pop)
        c.drawString(s2, -w2 / 2, 12, f2, P(YEL, a))
        c.restore()
        c.restore()

    # ---- series branding: episode badge under the small title, "new one every night" near the end
    def series(self, c, t):
        ep = self.sp.get("ep")
        if not ep:
            return
        e0 = self.L[0]["end"]
        a = ease(prog(t, e0 + 0.35, e0 + 0.7)) if self.sp.get("badge", True) else 0
        if a > 0:
            f1, f2 = font("black", 34), font("black", 34)
            s1, s2 = "NEVER NOTICED ", f"#{ep}"
            w1, w2 = f1.measureText(s1), f2.measureText(s2)
            w = w1 + w2
            y = BADGE_Y
            c.drawRoundRect(skia.Rect(W / 2 - w / 2 - 22, y - 34, W / 2 + w / 2 + 22, y + 14), 24, 24, P("#000000", 0.55 * a))
            c.drawString(s1, W / 2 - w / 2, y, f1, P(WHT, a))
            c.drawString(s2, W / 2 - w / 2 + w1, y, f2, P(YEL, a))
        t0 = self.DUR - self.LOOP - self.sp.get("endsec", 1.7)
        k = prog(t, t0, t0 + 0.3)
        if k > 0:
            # end card: question line (white on dark) + follow line (black on yellow)
            top = self.sp.get("endtop", "LEARNED SOMETHING?")
            lab = self.sp.get("endline", f"FOLLOW FOR #{int(ep) + 1} TOMORROW")
            al = min(1, k * 2)
            sc = lerp(0.6, 1.0, e_back(k))
            c.save()
            c.translate(W / 2, END_Y)
            c.scale(sc, sc)
            if top:
                ft = font("black", 40)
                wt = ft.measureText(top)
                c.drawRoundRect(skia.Rect(-wt / 2 - 28, -124, wt / 2 + 28, -66), 29, 29, P("#000000", 0.72 * al))
                c.drawString(top, -wt / 2, -81, ft, P(WHT, al))
            f = font("black", 46)
            if f.measureText(lab) > 850:       # long lines (v25) get a little smaller, so the card stays clear of the buttons
                f = font("black", 46 * 850 / f.measureText(lab))
            w = f.measureText(lab)
            c.drawRoundRect(skia.Rect(-w / 2 - 34, -48, w / 2 + 34, 22), 35, 35, P(YEL, al))
            c.drawString(lab, -w / 2, 0, f, P("#0B0B0B", al))
            c.restore()

    def tagline(self, c, t):
        tag = self.sp.get("tagline")
        if not tag:
            return
        t0 = self.DUR - self.LOOP - self.sp.get("endsec", 1.7)
        k = prog(t, t0, t0 + 0.28)
        if k <= 0:
            return
        words = tag.upper().split()
        size = 96
        f = font("black", size)
        sp = f.measureText(" ")
        tot = sum(f.measureText(w) for w in words) + sp * (len(words) - 1)
        if tot > 900:
            size = int(size * 900 / tot)
            f = font("black", size)
            sp = f.measureText(" ")
            tot = sum(f.measureText(w) for w in words) + sp * (len(words) - 1)
        sc = lerp(1.35, 1.0, e_out(k))
        a = min(1, k * 2)
        c.save()
        c.translate(W / 2, TAG_Y)
        c.scale(sc, sc)
        c.drawRoundRect(skia.Rect(-tot / 2 - 40, -size - 10, tot / 2 + 40, size * 0.42), 30, 30, P("#000000", 0.55 * a))
        x = -tot / 2
        for j, w in enumerate(words):
            col = YEL if j == len(words) - 1 else WHT
            stroke = skia.Paint(AntiAlias=True, Color=C("#000000", a), Style=skia.Paint.kStroke_Style, StrokeWidth=10, StrokeJoin=skia.Paint.kRound_Join)
            c.drawString(w, x, 0, f, stroke)
            c.drawString(w, x, 0, f, P(col, a))
            x += f.measureText(w) + sp
        c.restore()

    def end_chips(self, c, t):
        for l in self.L:
            if "Q" in l.get("fl", "") or "F" in l.get("fl", ""):
                k = prog(t, l["start"], l["start"] + 0.3)
                if k <= 0:
                    continue
                fade = 1 - prog(t, self.DUR - self.LOOP - 0.05, self.DUR - self.LOOP + 0.05)
                lab = l.get("chip", "YES or NO?" if "Q" in l["fl"] else "FOLLOW FOR MORE")
                y = 1215 if "Q" in l["fl"] else 1325
                col = YEL if "Q" in l["fl"] else WHT
                sc = lerp(0.6, 1.0, e_back(k))
                c.save()
                c.translate(W / 2, y)
                c.scale(sc, sc)
                f = font("black", 52)
                w = f.measureText(lab)
                c.drawRoundRect(skia.Rect(-w / 2 - 40, -52, w / 2 + 40, 48), 50, 50, P(col, fade))
                c.drawString(lab, -w / 2, 18, f, P("#0B0B0B", fade))
                c.restore()

    def karaoke(self, c, t):
        cur = None
        for gi, g in enumerate(self.groups):
            if (g[0][2] - 0.04 if gi else -1) <= t <= g[-1][3] + 0.1:
                cur = g
        if cur is None:
            return
        ws = [w.upper() for (_, w, a, b) in cur]
        size = 92
        f = font("black", size)
        sp = f.measureText(" ") * 1.7
        tot = sum(f.measureText(w) for w in ws) + sp * (len(ws) - 1)
        if tot > CAP_W:
            size = 92 * CAP_W / tot
            f = font("black", size)
            sp = f.measureText(" ") * 1.7
        widths = [f.measureText(w) for w in ws]
        tot = sum(widths) + sp * (len(ws) - 1)
        k = prog(t, cur[0][2] - 0.04, cur[0][2] + 0.08)
        sc = lerp(0.82, 1.0, e_back(k))
        c.save()
        c.translate(CAP_X, CAP_Y)
        c.scale(sc, sc)
        x = -tot / 2
        st = skia.Paint(AntiAlias=True, Color=C("#000000"), Style=skia.Paint.kStroke_Style, StrokeWidth=18, StrokeJoin=skia.Paint.kRound_Join)
        for (li, w, a, b), word, wd in zip(cur, ws, widths):
            on = a - 0.03 <= t <= b + 0.05
            pop = 1 + (0.08 * math.sin(math.pi * prog(t, a - 0.03, min(b, a + 0.16))) if on else 0)
            c.save()
            c.translate(x + wd / 2, 0)
            c.scale(pop, pop)
            c.drawString(word, -wd / 2, size * 0.35, f, st)
            key = word.strip(".,!?;:'\"").upper() in self.KEYS
            c.drawString(word, -wd / 2, size * 0.35, f, P(YEL if on else (BLU if key else WHT)))
            c.restore()
            x += wd + sp
        c.restore()

    # ---- overlays, positioned in photo pixels so they stay glued to the object
    def overlay(self, c, t, cam, ov, t0, t1):
        kind = ov["k"]
        fade = 1 - prog(t, t1 - 0.2, t1)
        k = prog(t, t0, t0 + 0.45)
        s = cam[0]
        if kind == "circle":
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            r = ov["r"] * s * (1 + 0.04 * math.sin((t - t0) * 6))
            col = ov.get("col", RED)
            sweep = 360 * e_out(k)
            glow = skia.Paint(AntiAlias=True, Color=C(col, 0.45 * fade), Style=skia.Paint.kStroke_Style, StrokeWidth=22,
                              MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 10))
            ring = skia.Paint(AntiAlias=True, Color=C(col, fade), Style=skia.Paint.kStroke_Style, StrokeWidth=11, StrokeCap=skia.Paint.kRound_Cap)
            rect = skia.Rect(x - r, y - r, x + r, y + r)
            c.drawArc(rect, -90, sweep, False, glow)
            c.drawArc(rect, -90, sweep, False, ring)
        elif kind == "arrow":
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            ang = math.radians(ov.get("ang", -135))
            L = 150
            bob = 14 * math.sin((t - t0) * 7)
            gap = ov["gap_r"] * s + 28 if "gap_r" in ov else ov.get("gap", 60)
            tip = (x + math.cos(ang) * (gap + bob), y + math.sin(ang) * (gap + bob))
            tail = (tip[0] + math.cos(ang) * L * e_out(k), tip[1] + math.sin(ang) * L * e_out(k))
            col = ov.get("col", RED)
            pa = skia.Paint(AntiAlias=True, Color=C(col, fade), Style=skia.Paint.kStroke_Style, StrokeWidth=14, StrokeCap=skia.Paint.kRound_Cap)
            c.drawLine(*tail, *tip, pa)
            for d in (-0.6, 0.6):
                c.drawLine(*tip, tip[0] + math.cos(ang + d) * 46, tip[1] + math.sin(ang + d) * 46, pa)
        elif kind == "label":
            if "sx" in ov:
                x, y = ov["sx"], ov["sy"]
            else:
                x, y = self.to_screen(cam, ov["x"], ov["y"])
                x += ov.get("dx", 0)
                y += ov.get("dy", -140)
            col = ov.get("col", YEL)
            sc = lerp(0.5, 1.0, e_back(prog(t, t0, t0 + 0.3)))
            c.save()
            c.translate(x, y)
            c.scale(sc, sc)
            f = font("black", ov.get("size", 46))
            w = f.measureText(ov["text"])
            c.drawRoundRect(skia.Rect(-w / 2 - 26, -44, w / 2 + 26, 30), 18, 18, P(col, 0.95 * fade))
            tcol = "#FFFFFF" if col.upper() in (RED, "#0B0B0B", "#000000", "#1E5BFF") else "#0B0B0B"
            c.drawString(ov["text"], -w / 2, 13, f, P(tcol, fade))
            c.restore()
        elif kind in ("air", "drops", "heat"):
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            n = ov.get("n", 7)
            for j in range(n):
                ph = ((t - t0) * ov.get("rate", 1.3) + j / n) % 1.0
                a = fade * math.sin(math.pi * ph) * prog(t, t0, t0 + 0.3)
                if kind == "air":
                    px = x + (j % 3 - 1) * 48 + math.sin(j * 2.1 + ph * 6) * 18
                    py = y - 30 - ph * 560
                    glow = skia.Paint(AntiAlias=True, Color=C("#4FC3FF", 0.6 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=20, StrokeCap=skia.Paint.kRound_Cap,
                                      MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 8))
                    pa = skia.Paint(AntiAlias=True, Color=C("#FFFFFF", a), Style=skia.Paint.kStroke_Style, StrokeWidth=11, StrokeCap=skia.Paint.kRound_Cap)
                    for pp in (glow, pa):
                        c.drawLine(px, py + 70, px, py, pp)
                        c.drawLine(px, py, px - 26, py + 28, pp)
                        c.drawLine(px, py, px + 26, py + 28, pp)
                elif kind == "drops":
                    px = x + (j - n / 2) * 18 * ov.get("spread", 1)
                    py = y - 380 + ph * 760 * ov.get("fall", 1) + (380 if ov.get("from_hole") else 0)
                    pth = skia.Path()
                    pth.moveTo(px, py - 46)
                    pth.cubicTo(px + 25, py - 7, px + 25, py + 25, px, py + 25)
                    pth.cubicTo(px - 25, py + 25, px - 25, py - 7, px, py - 46)
                    c.drawPath(pth, P(BLU, 0.9 * a))
                else:
                    pa = skia.Paint(AntiAlias=True, Color=C("#FF8A3D", 0.9 * a), Style=skia.Paint.kStroke_Style, StrokeWidth=8, StrokeCap=skia.Paint.kRound_Cap)
                    pth = skia.Path()
                    px0 = x + (j % 3 - 1) * 46 * ov.get("spread", 1)
                    py0 = y - ph * 420
                    pth.moveTo(px0, py0)
                    for q in range(1, 7):
                        pth.lineTo(px0 + math.sin(q * 1.4 + (t - t0) * 8) * 12, py0 - q * 16)
                    c.drawPath(pth, pa)
        elif kind == "pulse":                     # sonar rings spreading from the point that matters
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            r0 = ov.get("r", 60) * s
            for j in range(3):
                ph = ((t - t0) * 1.1 + j / 3) % 1.0
                a = fade * (1 - ph) * prog(t, t0, t0 + 0.3)
                c.drawCircle(x, y, r0 * (1 + 1.1 * ph), skia.Paint(AntiAlias=True, Color=C(ov.get("col", YEL), 0.8 * a),
                             Style=skia.Paint.kStroke_Style, StrokeWidth=7))
        elif kind == "glow":                      # part lights up green + capital label when it is named
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            col = ov.get("col", GRN)
            pul = 0.75 + 0.25 * math.sin((t - t0) * 7)
            kk = e_out(prog(t, t0, t0 + 0.25))
            if "w" in ov:
                w_, h_ = ov["w"] * s / 2, ov["h"] * s / 2
                rect = skia.Rect(x - w_, y - h_, x + w_, y + h_)
                rr = min(w_, h_) * 0.35
                c.drawRoundRect(rect, rr, rr, P(col, 0.22 * fade * kk))
                c.drawRoundRect(rect, rr, rr, skia.Paint(AntiAlias=True, Color=C(col, 0.8 * pul * fade * kk), Style=skia.Paint.kStroke_Style,
                                StrokeWidth=26, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
                c.drawRoundRect(rect, rr, rr, skia.Paint(AntiAlias=True, Color=C(col, fade * kk), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
                top = y - h_
            else:
                r = ov.get("r", 100) * s
                c.drawCircle(x, y, r, P(col, 0.22 * fade * kk))
                c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(col, 0.8 * pul * fade * kk), Style=skia.Paint.kStroke_Style,
                             StrokeWidth=26, MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14)))
                c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=C(col, fade * kk), Style=skia.Paint.kStroke_Style, StrokeWidth=8))
                top = y - r
            if ov.get("text"):
                ly = max(430, top - 50)
                f = font("black", ov.get("size", 44))
                w = f.measureText(ov["text"])
                lx = min(max(x, w / 2 + 50), W - w / 2 - 170)
                c.drawString(ov["text"], lx - w / 2, ly, f, skia.Paint(AntiAlias=True, Color=C("#000000", fade * kk), Style=skia.Paint.kStroke_Style,
                             StrokeWidth=10, StrokeJoin=skia.Paint.kRound_Join))
                c.drawString(ov["text"], lx - w / 2, ly, f, P("#FFFFFF", fade * kk))
        elif kind == "counter":                   # a number that counts up: 0 -> 90,000
            kk = e_out(prog(t, t0, t0 + ov.get("dur", 1.2)))
            v = ov.get("from", 0) + (ov["to"] - ov.get("from", 0)) * kk
            dec = ov.get("dec", 0)
            # years never get a thousands comma ("2020", not "2,020"); "comma": True/False overrides the guess
            year = not dec and not ov.get("pre") and not ov.get("suf") and 1000 <= ov["to"] <= 2100
            txt = ov.get("pre", "") + (f"{v:,.{dec}f}" if ov.get("comma", not year) else f"{v:.{dec}f}") + ov.get("suf", "")
            sc = lerp(0.6, 1.0, e_back(prog(t, t0, t0 + 0.3)))
            c.save()
            c.translate(ov.get("sx", W / 2), ov.get("sy", 620))
            c.scale(sc, sc)
            f = font("black", ov.get("size", 130))
            w = f.measureText(txt)
            c.drawString(txt, -w / 2, 0, f, skia.Paint(AntiAlias=True, Color=C("#000000", 0.9 * fade), Style=skia.Paint.kStroke_Style,
                         StrokeWidth=16, StrokeJoin=skia.Paint.kRound_Join))
            c.drawString(txt, -w / 2, 0, f, P(ov.get("col", YEL), fade))
            if ov.get("sub"):
                text_c(c, ov["sub"], 0, 62, 44, WHT, "black", a=fade, stroke=8)
            c.restore()
        elif kind == "band":
            x0, y0 = self.to_screen(cam, 0, ov["y0"])
            x1, y1 = self.to_screen(cam, IW, ov["y1"])
            pa = skia.Paint(AntiAlias=True, Color=C(YEL, fade), Style=skia.Paint.kStroke_Style, StrokeWidth=9,
                            PathEffect=skia.DashPathEffect.Make([34, 20], (t - t0) * 120))
            r = skia.Rect(26, y0, W - 26, y0 + (y1 - y0) * e_out(k))
            c.drawRoundRect(r, 20, 20, P(YEL, 0.12 * fade))
            c.drawRoundRect(r, 20, 20, pa)
        elif kind == "mark":                      # ✓ or ✗ in a disc
            x, y = self.to_screen(cam, ov["x"], ov["y"])
            x += ov.get("dx", 0)
            y += ov.get("dy", 0)
            ok = ov.get("ok", True)
            sc = e_back(prog(t, t0, t0 + 0.3))
            c.save()
            c.translate(x, y)
            c.scale(sc, sc)
            c.drawCircle(0, 0, 46, P(GRN if ok else RED, fade))
            pa = skia.Paint(AntiAlias=True, Color=C("#FFFFFF", fade), Style=skia.Paint.kStroke_Style, StrokeWidth=11, StrokeCap=skia.Paint.kRound_Cap, StrokeJoin=skia.Paint.kRound_Join)
            pth = skia.Path()
            if ok:
                pth.moveTo(-20, 2)
                pth.lineTo(-6, 17)
                pth.lineTo(22, -16)
            else:
                pth.moveTo(-17, -17)
                pth.lineTo(17, 17)
                pth.moveTo(17, -17)
                pth.lineTo(-17, 17)
            c.drawPath(pth, pa)
            c.restore()
        elif kind == "stamp":
            sc = lerp(2.2, 1.0, e_out(prog(t, t0, t0 + 0.22)))
            a = prog(t, t0, t0 + 0.12) * fade
            if self.sp.get("ep"):                 # make room for the end card
                te = self.DUR - self.LOOP - self.sp.get("endsec", 1.7)
                a *= 1 - prog(t, te - 0.15, te + 0.1)
            c.save()
            sy = min(ov["sy"], STAMP_MAX - 0.6 * ov.get("size", 100))   # keep clear of captions and the end pill
            c.translate(ov["sx"], sy)
            c.rotate(ov.get("rot", -8))
            c.scale(sc, sc)
            f = font("black", ov.get("size", 120))
            w = f.measureText(ov["text"])
            c.drawRoundRect(skia.Rect(-w / 2 - 34, -110, w / 2 + 34, 40), 22, 22,
                            skia.Paint(AntiAlias=True, Color=C(ov.get("col", RED), a), Style=skia.Paint.kStroke_Style, StrokeWidth=12))
            c.drawString(ov["text"], -w / 2, 0, f, P(ov.get("col", RED), a))
            c.restore()
        elif kind == "dim":                       # night-mode mirror: dims the bright lights
            c.drawRect(skia.Rect(0, 0, W, H), P("#000000", 0.45 * e_out(k) * fade))
        elif kind == "lace":
            pts = [self.to_screen(cam, *p) for p in ov["pts"]]
            pth = skia.Path()
            pth.moveTo(*pts[0])
            for a_, b_ in zip(pts[1::2], pts[2::2]):
                pth.quadTo(*a_, *b_)
            m = skia.PathMeasure(pth, False)
            seg = skia.Path()
            m.getSegment(0, m.getLength() * e_out(prog(t, t0, t0 + 0.8)), seg, True)
            c.drawPath(seg, skia.Paint(AntiAlias=True, Color=C("#000000", 0.5 * fade), Style=skia.Paint.kStroke_Style, StrokeWidth=34, StrokeCap=skia.Paint.kRound_Cap))
            c.drawPath(seg, skia.Paint(AntiAlias=True, Color=C("#F4EEDF", fade), Style=skia.Paint.kStroke_Style, StrokeWidth=26, StrokeCap=skia.Paint.kRound_Cap))
        elif kind == "stress":                    # square vs round window: where the stress goes
            x0, y0 = self.to_screen(cam, ov["box"][0], ov["box"][1])
            x1, y1 = self.to_screen(cam, ov["box"][2], ov["box"][3])
            rr = ov.get("round", 0) * s
            outline = skia.Paint(AntiAlias=True, Color=C("#FFFFFF", 0.9 * fade), Style=skia.Paint.kStroke_Style, StrokeWidth=10)
            c.drawRoundRect(skia.Rect(x0, y0, x1, y1), rr, rr, outline)
            if not ov.get("round"):
                for (cx_, cy_) in ((x0, y0), (x1, y0), (x0, y1), (x1, y1)):
                    pul = 0.6 + 0.4 * math.sin((t - t0) * 9)
                    c.drawCircle(cx_, cy_, 70 * e_out(k), skia.Paint(AntiAlias=True, Color=C(RED, 0.55 * pul * fade),
                                 MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 24)))
                    c.drawCircle(cx_, cy_, 16, P(RED, fade))
                if ov.get("crack"):
                    kk = prog(t, t0 + 0.5, t0 + 1.4)
                    pa = skia.Paint(AntiAlias=True, Color=C(RED, fade), Style=skia.Paint.kStroke_Style, StrokeWidth=7)
                    pth = skia.Path()
                    pth.moveTo(x1, y0)
                    pts = [(x1 + 40, y0 - 50), (x1 + 25, y0 - 110), (x1 + 75, y0 - 170), (x1 + 60, y0 - 240)]
                    n = int(len(pts) * kk)
                    for p_ in pts[:n]:
                        pth.lineTo(*p_)
                    c.drawPath(pth, pa)
            else:
                pa = skia.Paint(AntiAlias=True, Color=C(GRN, 0.8 * fade), Style=skia.Paint.kStroke_Style, StrokeWidth=6)
                for j in range(14):
                    ang = j / 14 * 2 * math.pi + (t - t0) * 0.6
                    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
                    rx, ry = (x1 - x0) / 2, (y1 - y0) / 2
                    px, py = mx + math.cos(ang) * rx, my + math.sin(ang) * ry
                    c.drawLine(px, py, px + math.cos(ang) * 46 * e_out(k), py + math.sin(ang) * 46 * e_out(k), pa)
        elif kind == "badge":                     # countdown number for the compilation
            sc = e_back(prog(t, t0, t0 + 0.3))
            c.save()
            c.translate(ov.get("sx", 150), ov.get("sy", 560))
            c.scale(sc, sc)
            c.drawCircle(0, 0, 92, P(YEL, fade))
            text_c(c, ov["text"], 0, 34, 100, "#0B0B0B", "black", a=fade)
            c.restore()

    # ------------------------------------------------------------------------------------- render
    def still(self, t, path):
        s = skia.Surface(W, H)
        with s as c:
            self.frame(c, t)
        s.makeImageSnapshot().save(path, skia.kPNG)

    def render_video(self, path):
        n = int(round(self.DUR * FPS))
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
                              "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18",
                              "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
        arr = np.zeros((H, W, 4), np.uint8)
        surf = skia.Surface(arr)
        for f in range(n):
            with surf as c:
                c.clear(C("#000000"))
                self.frame(c, f / FPS)
            p.stdin.write(arr.tobytes())
        p.stdin.close()
        p.wait()

    def build(self, outdir):
        os.makedirs(outdir, exist_ok=True)
        v = os.path.join(outdir, self.name + "_v.mp4")
        self.render_video(v)
        N = int((self.DUR + 0.1) * SR)
        voice = np.interp(np.arange(int(len(self.voice) * SR / self.vsr)) * self.vsr / SR, np.arange(len(self.voice)), self.voice)
        vv = np.zeros(N)
        vv[:min(N, len(voice))] = voice[:N]
        vv /= max(1e-6, np.max(np.abs(vv)))
        mus = music(self.DUR, N, self.sp.get("bpm", 112), self.sp.get("prog", 0),
                    payoff=self.L[self.iP]["start"], cuts=[l["start"] for l in self.L if "N" in l.get("fl", "")])
        if self.sp.get("loop"):              # v15: music tail crossfades into the music's own start, so a replay has no seam
            L = int(self.LOOP * SR)
            r = np.linspace(0, 1, L)[:, None]
            mus[N - L:] = mus[N - L:] * (1 - r) + mus[:L] * r
        fx = sfx(N, self)
        env = np.convolve(np.abs(vv), np.ones(int(0.06 * SR)) / int(0.06 * SR), mode="same")
        env = np.clip(env / (np.percentile(env[env > 1e-4], 90) + 1e-9), 0, 1)
        duck = 1 - 0.55 * np.convolve(env, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same")
        out = mus * duck[:, None] * 0.38 + fx * 0.45 + np.stack([vv, vv], 1) * 0.95
        e = int((self.DUR - 0.35) * SR)
        fade = np.ones(N)
        fade[e:] = np.linspace(1, 1.0 if self.sp.get("loop") else 0.6, N - e)
        out *= fade[:, None]
        out /= np.max(np.abs(out)) / 0.92
        wav = os.path.join(outdir, self.name + ".wav")
        with wave.open(wav, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((out * 32767).astype("<i2").tobytes())
        final = os.path.join(outdir, self.name + ".mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", v, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
                        "-movflags", "+faststart", final], check=True)
        os.remove(v)
        os.remove(wav)
        return final


# --------------------------------------------------------------------------------------------- audio
PROGS = [[(57, 1), (53, 0), (60, 0), (55, 0)], [(57, 1), (55, 0), (53, 0), (52, 0)],
         [(50, 1), (58, 0), (53, 0), (60, 0)], [(52, 1), (48, 0), (55, 0), (50, 0)]]


def mf(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def noise(n, rng, smooth=0.0):
    x = rng.standard_normal(n)
    if smooth:
        k = int(max(1, smooth * 40))
        x = np.convolve(x, np.ones(k) / k, mode="same")
    return x / (np.max(np.abs(x)) + 1e-9)


def music(dur, N, bpm, prog_i, payoff, cuts=()):
    out = np.zeros((N, 2))
    rng = np.random.default_rng(5)

    def add(sig, t, g=1.0, pan=0.0):
        i = int(t * SR)
        if i < 0 or i >= N:
            return
        s = sig[: N - i] * g
        out[i:i + len(s), 0] += s * (1 - max(0, pan))
        out[i:i + len(s), 1] += s * (1 + min(0, pan))

    def tone(f, d, dec, parts=((1, 1),), atk=0.004):
        n = int(d * SR)
        tt = np.arange(n) / SR
        return sum(w * np.sin(2 * np.pi * f * m * tt) for m, w in parts) * np.minimum(1, tt / atk) * np.exp(-tt / dec)

    beat = 60 / bpm
    bar = 4 * beat
    prog = PROGS[prog_i % 4]
    tt = np.arange(int(0.4 * SR)) / SR
    kick = np.sin(2 * np.pi * np.cumsum(42 + 90 * np.exp(-tt / 0.035)) / SR) * np.exp(-tt / 0.17)
    hn = int(0.05 * SR)
    hat = np.diff(noise(hn, rng), prepend=0) * np.exp(-np.arange(hn) / (0.01 * SR))
    cn = int(0.22 * SR)
    clap = np.diff(noise(cn, rng), prepend=0) * np.exp(-np.arange(cn) / (0.05 * SR)) * 0.6
    step = beat / 2
    t, k = 0.0, 0
    while t < dur:
        root, minor = prog[int(t // bar) % 4]
        triad = [root, root + (3 if minor else 4), root + 7]
        hot = t >= payoff
        arp = [0, 1, 2, 1, 2, 0, 1, 2][k % 8]
        add(tone(mf(triad[arp] + 12), 0.35, 0.1, ((1, 1), (2, 0.25), (3, 0.08))), t, 0.08 + 0.03 * hot, 0.35 if k % 2 else -0.35)
        if k % 2 == 0:
            add(kick, t, 0.5 if (hot or k % 4 == 0) else 0.0)
            add(tone(mf(root - 12), beat * 0.9, 0.28, ((1, 1), (2, 0.35))), t, 0.24)
        add(hat, t, 0.06 if k % 2 else 0.035, 0.2)
        if hot and k % 8 in (2, 6):
            add(clap, t, 0.12)
        if k % 8 == 0:
            pn = int(bar * SR)
            pt = np.arange(pn) / SR
            pad = sum(np.sin(2 * np.pi * mf(m) * pt) + 0.4 * np.sin(2 * np.pi * mf(m) * 1.005 * pt) for m in triad)
            add(pad * np.minimum(1, pt / 0.4) * np.minimum(1, (bar - pt) / 0.4), t, 0.02)
        t += step
        k += 1
    pump = np.ones(N)
    bt = 0.0
    while bt < dur:
        i = int(bt * SR)
        m = min(N - i, int(beat * SR))
        if m > 0:
            pump[i:i + m] = 1 - 0.4 * np.exp(-np.arange(m) / (0.08 * SR))
        bt += beat
    out *= pump[:, None]
    rn = int(1.0 * SR)
    sw = np.sin(2 * np.pi * np.cumsum(np.linspace(220, 1500, rn)) / SR) * 0.3 + noise(rn, rng, 0.2) * 0.5
    add(sw * (np.arange(rn) / rn) ** 2.4, payoff - 1.0, 0.35)
    for d_t, g in [(payoff, 1.0)] + [(c_, 0.55) for c_ in cuts]:
        add(kick, d_t, 1.1 * g)
        bn = int(1.2 * SR)
        b_t = np.arange(bn) / SR
        add(np.sin(2 * np.pi * np.cumsum(np.linspace(70, 32, bn)) / SR) * np.exp(-b_t / 0.45), d_t, 0.8 * g)
    return out / (np.max(np.abs(out)) + 1e-9) * 0.9


def sfx(N, vid):
    fx = np.zeros((N, 2))
    rng = np.random.default_rng(9)

    def add(sig, t, g=1.0):
        i = int(t * SR)
        if i < 0 or i >= N:
            return
        s = sig[: N - i] * g
        fx[i:i + len(s), 0] += s
        fx[i:i + len(s), 1] += s
    for l in vid.L[1:]:
        n = int(0.4 * SR)
        x = noise(n, rng, 0.4)
        add(x * np.sin(np.pi * np.arange(n) / n) ** 2, l["start"] - 0.22, 0.22)
    pn = int(0.12 * SR)
    pt = np.arange(pn) / SR
    pop = np.sin(2 * np.pi * (900 + 1400 * np.exp(-pt / 0.02)) * pt) * np.exp(-pt / 0.03)
    foley = vid.sp.get("foley_on")
    for l in vid.L:
        for ov in l.get("ov", []):
            t0 = l["start"] + ov.get("at", 0)
            k = ov["k"]
            if foley and k == "stamp":
                add(FOLEY["thud"](rng), t0, 0.5)
            elif foley and k == "mark":
                add(FOLEY["ding" if ov.get("ok", True) else "buzz"](rng), t0, 0.35)
            elif k in ("circle", "label", "mark", "badge", "stamp"):
                add(pop, t0, 0.25)
            if foley and k == "air":
                add(FOLEY["hiss"](rng), t0, 0.35)
            if foley and k == "heat":
                add(FOLEY["hiss"](rng, 1.4, 2500), t0, 0.22)
            if foley and k == "drops":
                for q in range(4):
                    add(FOLEY["drip"](rng, 700 + 160 * q), t0 + 0.25 + q * 0.42, 0.4)
    amb = vid.sp.get("ambience")
    if amb:                                       # a quiet bed that sets the scene, under the whole video
        for a_ in ([amb] if isinstance(amb, str) else amb):
            name, g = (a_, 0.12) if isinstance(a_, str) else (a_[0], a_[1])
            bed = AMBIENCE[name](rng, N / SR)[:N]
            fx[:len(bed), 0] += bed * g
            fx[:len(bed), 1] += bed * g
    if foley:
        for tq in vid.subshot_times():           # a light whoosh on every sub-shot cut
            n = int(0.25 * SR)
            x = noise(n, rng, 0.2)
            add(x * np.sin(np.pi * np.arange(n) / n) ** 2, tq - 0.12, 0.14)
        for fo in vid.sp.get("foley", []):
            l = vid.L[min(fo["line"], len(vid.L) - 1)]
            add(FOLEY[fo["kind"]](rng, *fo.get("args", ())), l["start"] + fo.get("at", 0.0), fo.get("g", 0.45))
    return fx / max(np.max(np.abs(fx)) / 0.8, 1e-9)


# --------------------------------------------------------------------------------------------- foley
def _env(n, atk, dec):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(atk, 1e-4)) * np.exp(-t / dec)


def _bp(x, lo, hi):
    """crude band-pass via FFT mask"""
    F = np.fft.rfft(x)
    f = np.fft.rfftfreq(len(x), 1 / SR)
    F[(f < lo) | (f > hi)] = 0
    y = np.fft.irfft(F, len(x))
    return y / (np.max(np.abs(y)) + 1e-9)


def f_click(rng, freq=3200):
    n = int(0.06 * SR)
    t = np.arange(n) / SR
    return (_bp(rng.standard_normal(n), 1500, 9000) * 0.7 + np.sin(2 * np.pi * freq * t) * 0.6) * _env(n, 0.0005, 0.008)


def f_thud(rng, freq=70):
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * np.cumsum(freq + 60 * np.exp(-t / 0.03)) / SR) * _env(n, 0.002, 0.12)
    return body + _bp(rng.standard_normal(n), 80, 900) * _env(n, 0.001, 0.03) * 0.5


def f_metal(rng, base=1100):
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    modes = [(1.0, 1.0, 0.35), (2.76, 0.6, 0.22), (5.40, 0.35, 0.12), (8.93, 0.2, 0.07)]
    return sum(a * np.sin(2 * np.pi * base * m * t) * np.exp(-t / d) for m, a, d in modes) * np.minimum(1, t / 0.001)


def f_hiss(rng, dur=1.2, centre=4500):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), centre * 0.5, centre * 2) * np.sin(np.pi * t / dur) ** 1.5


def f_drip(rng, freq=800):
    n = int(0.18 * SR)
    t = np.arange(n) / SR
    tone = np.sin(2 * np.pi * np.cumsum(freq * (1 + 1.2 * (1 - np.exp(-t / 0.02)))) / SR) * _env(n, 0.001, 0.035)
    return tone + _bp(rng.standard_normal(n), 2000, 7000) * _env(n, 0.0005, 0.01) * 0.25


def f_ding(rng):
    n = int(0.7 * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * 1568 * t) + 0.5 * np.sin(2 * np.pi * 2349 * t)) * _env(n, 0.002, 0.22)


def f_buzz(rng):
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    return np.sign(np.sin(2 * np.pi * 110 * t)) * 0.5 * _env(n, 0.003, 0.15)


def f_drill(rng, dur=1.1):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 150 + 25 * np.sin(2 * np.pi * 7 * t)
    saw = 2 * ((np.cumsum(f) / SR) % 1) - 1
    return _bp(saw + 0.3 * rng.standard_normal(n), 120, 4000) * np.minimum(1, t / 0.05) * np.minimum(1, (dur - t) / 0.08) * 0.6


def f_rattle(rng, dur=0.6, rate=18):
    out = np.zeros(int(dur * SR))
    for q in range(int(dur * rate)):
        c_ = f_click(rng, 2400 + 600 * rng.random()) * (0.5 + 0.5 * rng.random())
        i = int(q / rate * SR)
        out[i:i + len(c_)] += c_[: len(out) - i]
    return out


def f_typing(rng, dur=1.2):
    out = np.zeros(int(dur * SR))
    t = 0.0
    while t < dur - 0.06:
        c_ = f_click(rng, 1800 + 900 * rng.random()) * (0.6 + 0.4 * rng.random())
        i = int(t * SR)
        out[i:i + len(c_)] += c_[: len(out) - i]
        t += 0.07 + 0.08 * rng.random()
    return out


def f_swish(rng, dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 300, 2500) * np.sin(np.pi * t / dur) ** 2


def f_crinkle(rng, dur=0.8):
    n = int(dur * SR)
    x = rng.standard_normal(n) * (rng.random(n) < 0.02) * 4
    return _bp(np.convolve(x, np.exp(-np.arange(80) / 12), mode="same"), 1500, 9000) * np.sin(np.pi * np.arange(n) / n)


def f_zip(rng, dur=0.45):
    n = int(dur * SR)
    t = np.arange(n) / SR
    clicks = np.sin(2 * np.pi * np.cumsum(40 + 260 * t / dur) / SR) > 0.97
    return _bp(clicks * 1.0 + 0.2 * rng.standard_normal(n), 800, 6000) * np.sin(np.pi * t / dur)


def f_creak(rng, dur=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    f = 90 + 40 * np.sin(2 * np.pi * 0.8 * t)
    pulses = (np.sin(2 * np.pi * np.cumsum(f) / SR) > 0.9) * 1.0
    return _bp(pulses + 0.1 * rng.standard_normal(n), 200, 2500) * np.sin(np.pi * t / dur)


def f_boing(rng, f0=180):
    n = int(0.6 * SR)
    t = np.arange(n) / SR
    f = f0 * (1 + 0.6 * np.sin(2 * np.pi * 9 * t) * np.exp(-t / 0.25))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(n, 0.003, 0.22)


def f_gasp(rng, dur=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 700, 3500) * np.sin(np.pi * t / dur) ** 0.7 * np.minimum(1, t / 0.05)


def f_pop(rng, f0=900):
    n = int(0.12 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f0 + 1400 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.03)


def f_riser(rng, dur=0.9):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * np.cumsum(np.linspace(200, 1400, n)) / SR) * 0.4 + _bp(rng.standard_normal(n), 2000, 8000) * 0.5) * (t / dur) ** 2


_VOX = {}


def f_vox(rng, text="Ow!", voice="am_puck", speed=1.0):
    """a short character reaction ("Ow!", "Huh?") from the local TTS voice"""
    key = (text, voice, speed)
    if key not in _VOX:
        a, sr = kokoro().create(text, voice=voice, speed=speed, lang="en-us")
        a = np.interp(np.arange(int(len(a) * SR / sr)) * sr / SR, np.arange(len(a)), a)
        _VOX[key] = a / (np.max(np.abs(a)) + 1e-9)
    return _VOX[key]


def amb_rain(rng, dur):
    n = int(dur * SR)
    x = _bp(rng.standard_normal(n), 400, 9000) * 0.6
    drops = (rng.random(n) < 0.0008) * rng.random(n)
    return x + _bp(np.convolve(drops, np.exp(-np.arange(200) / 30), mode="same"), 1500, 8000) * 0.8


def amb_wind(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 150, 900) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t + 1.3))


def amb_night(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = _bp(rng.standard_normal(n), 100, 600) * 0.3
    for k in range(int(dur * 2)):                 # crickets
        i = int(rng.random() * n)
        m = int(0.08 * SR)
        tt = np.arange(m) / SR
        chirp = np.sin(2 * np.pi * 4300 * tt) * (np.sin(2 * np.pi * 40 * tt) > 0) * np.sin(np.pi * tt / 0.08)
        out[i:i + m] += chirp[: n - i] * 0.25
    return out


def amb_room(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 60, 400) * 0.5 + np.sin(2 * np.pi * 50 * t) * 0.05


def amb_city(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 80, 1200) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.11 * t))


def amb_cabin(rng, dur):
    n = int(dur * SR)
    return _bp(rng.standard_normal(n), 60, 700)


def amb_kitchen(rng, dur):
    n = int(dur * SR)
    t = np.arange(n) / SR
    return _bp(rng.standard_normal(n), 2000, 7000) * 0.25 * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t)) + amb_room(rng, dur) * 0.5


AMBIENCE = dict(rain=amb_rain, wind=amb_wind, night=amb_night, room=amb_room, city=amb_city, cabin=amb_cabin, kitchen=amb_kitchen)

# ---------------------------------------------------------------- real recordings (engine/sounds, public domain, see sounds/find.py)
_REC = {}


def rec(name):
    """one recording at 48 kHz, made about as loud as the others: the loudest 60 ms sit at the same level and single hard peaks are rounded off"""
    if name not in _REC:
        f = os.path.join(ROOT, "sounds", name + ".ogg")
        if not os.path.exists(f):
            raise KeyError(f"no sound called {name}: neither made by the engine nor in engine/sounds (python3 sounds/find.py -list)")
        x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
        X = np.fft.rfft(x); X[np.fft.rfftfreq(len(x), 1 / SR) < 70] = 0; x = np.fft.irfft(X, len(x)); w = int(.06 * SR)
        loud = math.sqrt(max(np.convolve(x ** 2, np.ones(w) / w, "same").max(), 1e-12)); _REC[name] = np.tanh(x / loud / 3.0)
    return _REC[name]


def f_rec(rng, name, dur=None, at=0.0, speed=1.0):
    """a real recording; dur and at cut it shorter, speed 0.9 is lower and slower. Every use is up to 3 % faster or slower, so repeats don't sound copied"""
    x = rec(name)[int(at * SR):]; v = speed * (1 + rng.uniform(-.03, .03)); x = np.interp(np.arange(0, len(x) - 1, v), np.arange(len(x)), x)
    if dur: x = x[:int(dur * SR)]
    x = x.copy(); a, b = min(len(x) // 4, int(.004 * SR)), min(len(x) // 2, int((.25 if dur or len(x) > SR else .03) * SR)); x[:a] *= np.linspace(0, 1, a); x[-b:] *= np.linspace(1, 0, b) ** 1.5
    return x


def amb_rec(name):
    """a recording as a background for any length: loops with a soft join"""
    def bed(rng, dur):
        x = rec(name); n = int(dur * SR); k = min(len(x) // 4, int(.6 * SR)); r = np.linspace(0, 1, k); loop = x[k:].copy(); loop[-k:] = loop[-k:] * np.sqrt(1 - r) + x[:k] * np.sqrt(r)
        return np.tile(loop, n // len(loop) + 1)[:n]
    return bed


class _Kinds(dict):
    """the engine's own sounds by name; any other name is looked up in engine/sounds"""
    def __init__(self, own, real): super().__init__(own); self.real = real
    def __missing__(self, name): rec(name); return self.real(name)


AMBIENCE = _Kinds(AMBIENCE, amb_rec)
FOLEY = _Kinds(dict(boing=f_boing, gasp=f_gasp, pop=f_pop, riser=f_riser, vox=f_vox, click=f_click, thud=f_thud, metal=f_metal, hiss=f_hiss, drip=f_drip, ding=f_ding, buzz=f_buzz,
                    drill=f_drill, rattle=f_rattle, typing=f_typing, swish=f_swish, crinkle=f_crinkle, zip=f_zip, creak=f_creak), lambda name: lambda rng, *a: f_rec(rng, name, *a))
