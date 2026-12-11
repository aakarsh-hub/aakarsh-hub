# Never Noticed: house style (December 2026)

Reference videos: `videos2/*_v4.mp4` and `videos3/*_v8.mp4` on this branch.

## Rendering
- `engine.py` (skia-python + ffmpeg): 1080x1920, 30 fps, multi-photo Ken Burns cuts, burned-in word captions, `@nevernoticed.daily` watermark, synthesized music bed with a drop at the answer, the last frame crossfades into frame 0 so the video loops.
- Needs: `pip install skia-python numpy soundfile` (+ `kokoro-onnx onnxruntime` only for the fallback voice), ffmpeg, the Inter font.
- A spec is a dict: `name`, `img`, `lines` (each with `say`, `fl` flags, `img`, `cam`, overlays), optional `clip` (opening motion clip), `pclip` (answer-moment motion clip), `vo` (folder of per-line voiceover files `l0.mp3`…), `vo_whisper` (line indexes to level a little lower).
- Flags: H = hook, P = payoff/answer (music drop, pclip plays here), N = big cut.
- Examples: `specs3d.py`, `specs_rw.py`; render scripts `render3e.py`, `render_rw.py`.
- Pace with voiceover: `PACE = dict(speed=0.88, hook=1.02, payoff=0.86, gap=0.2, gapN=0.28, preP=0.22)`.
- Photos: vidIQ image generation at 1152x2048 (12 credits each). Motion clips: vidIQ MiniMax H3 768p, 4–6 s (24–36 credits), one opening clip and one answer-moment clip per video.

## Voice
- vidIQ voiceover, voice **Brian - Deep, Resonant** (`nPczCjzI2devNBz1zQrb`), generated with `scriptLines` (one file per line) so captions line up.
- Direction tags (see `vo_tags.py`): hook `[intrigued]` (or `[curious]` for a question, `[excited]` for a list), twist line `[mysterious]` (`[whispers]` only for dark stories), answer `[dramatic]`, last line `[calm]` or `[amazed]`; list items `[intrigued]`, a safety item `[serious]`. Tags are not in the captions.
- vidIQ audio is on assets.vidiq.com, which a cloud workspace cannot download; it has to be downloaded on Aakarsh's Mac (~/Movies/Never Noticed/vo/<video>/) and staged in.
- Fallback when that is not possible: local Kokoro voice `am_onyx` with `voicefx.py` (pitch −1.5 to −3 semitones by line role, tone chain).
- Loudness ends around −14 LUFS.

## Scripts
- 20–30 s. Do NOT reuse one fixed skeleton: YouTube's July 2026 "generic or repetitive content" guidance flags templated videos. Rotate at least three structures across a week, e.g.
  1. myth → twist → answer ("Most people think…").
  2. cold open on a date or event → what happened → how the object changed because of it.
  3. "try this" demo → why it works.
  4. countdown list (3–4 items, the strongest last).
- Vary the wording of the twist line; never repeat the exact same sentence across videos in a week.
- Add one line of real perspective or a practical tip where it fits.
- Only use "terrifying/scary" when the story genuinely involves danger. No invented numbers; verify facts against two reliable sources.

## Posting
- Every day at 22:00 Europe/London, one video to Instagram, TikTok and YouTube via Buffer (org 6b0fc54dffd664ac9d35b76e; IG 6b13c0908541f09ecb52618b, TikTok 6b13c27f8541f09ecb526d9b, YouTube 6b13c11b8541f09ecb52651e).
- Cover frame: thumbnailOffset 1000 on IG and TikTok. YouTube: type short, category 27, not made for kids, public, AI-generated on. TikTok: AI-generated on.
- Audience: ~55–70% US, then UK; ages 13–17, 25–34 and 35–44 roughly equal; ~69% male.
