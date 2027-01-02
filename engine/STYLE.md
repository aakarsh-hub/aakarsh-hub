# Never Noticed: house style (December 2026)

Reference videos: `videos2/*_v4.mp4` and `videos3/*_v8.mp4` on this branch.

## Rendering
- `engine.py` (skia-python + ffmpeg): 1080x1920, 30 fps, multi-photo Ken Burns cuts, burned-in word captions, `@nevernoticed.daily` watermark, synthesized music bed with a drop at the answer, the last frame crossfades into frame 0 so the video loops.
- Needs: `pip install skia-python numpy soundfile` (+ `kokoro-onnx onnxruntime` only for the fallback voice), ffmpeg, the Inter font.
- A spec is a dict: `name`, `img`, `lines` (each with `say`, `fl` flags, `img`, `cam`, overlays), optional `clip` (opening motion clip), `pclip` (answer-moment motion clip), `vo` (folder of per-line voiceover files `l0.mp3`…), `vo_whisper` (line indexes to level a little lower).
- Flags: H = hook, P = payoff/answer (music drop, pclip plays here), N = big cut.
- Examples: `specs3d.py`, `specs_rw.py`; render scripts `render3e.py`, `render_rw.py`.
- Pace with voiceover: `PACE = dict(speed=0.88, hook=1.02, payoff=0.86, gap=0.08, gapN=0.14, preP=0.12)` plus `VO_TEMPO = 1.18` (see "Pace" below).
- Photos: vidIQ image generation at 1152x2048 (12 credits each). Motion clips: vidIQ MiniMax H3 768p, 4–6 s (24–36 credits), one opening clip and one answer-moment clip per video.

## Voice
- vidIQ voiceover, voice **Brian - Deep, Resonant** (`nPczCjzI2devNBz1zQrb`), generated with `scriptLines` (one file per line) so captions line up.
- Direction tags (see `vo_tags.py`): hook `[intrigued]` (or `[curious]` for a question, `[excited]` for a list), twist line `[mysterious]` (`[whispers]` only for dark stories), answer `[dramatic]`, last line `[calm]` or `[amazed]`; list items `[intrigued]`, a safety item `[serious]`. Tags are not in the captions.
- vidIQ audio is on assets.vidiq.com. Since 18 Dec 2026 the cloud workspace can download it directly with curl (tested: HTTP 200, valid MP3), so download each line's audioUrl straight into vo/<video>/l<i>.mp3; no Mac needed. Only if that fails: download on Aakarsh's Mac (~/Movies/Never Noticed/vo/<video>/) and stage it in, if the Mac is reachable.
- Fallback when neither works: local Kokoro voice `am_onyx` with `voicefx.py` (pitch −1.5 to −3 semitones by line role, tone chain).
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

## Follower-building (added 11 Dec 2026: ~10K views had brought ~7 followers)
- Episode number = days since 5 Dec 2026 (6 Dec = #1, 28 Dec = #23). Pass it as the spec key `ep`: the engine draws a small "NEVER NOTICED #23" badge under the small title once the big opening question shrinks (top corners are covered by app icons).
- Last ~1.7 s: the engine shows a two-line end card above the captions (only when `ep` is set): "LEARNED SOMETHING?" (white on dark) over a yellow "FOLLOW FOR #<ep+1> TOMORROW". Any stamp still on screen fades out as the card appears. The card is on screen only: no spoken "follow for more", it adds length and breaks the loop. Spec keys `endtop` / `endline` override the two lines.
- Every caption has one series line, e.g. "Never Noticed, episode 23 · a new everyday secret every night at 10pm" (write "episode 23", never "#23" in captions: Instagram turns "#23" into a hashtag), plus a tease of the next day's topic ("Tomorrow: why ...").
- Comment bait: a question with a one-word answer (e.g. "Did you know? Yes or no", "Coins, tickets or watches?"). Put it in Instagram's first comment when Buffer's plan allows firstComment; otherwise in the caption. Buffer can't pin comments; pinning is manual in each app.
- Topic mix: TikTok shows the videos mostly to UK women aged 18–34, YouTube mostly to US men. Each week, mix at least 2–3 home, kitchen, personal-care or travel topics in with car and tool topics.

## Posting
- Every day at 22:00 Europe/London, one video to Instagram, TikTok and YouTube via Buffer (org 6b0fc54dffd664ac9d35b76e; IG 6b13c0908541f09ecb52618b, TikTok 6b13c27f8541f09ecb526d9b, YouTube 6b13c11b8541f09ecb52651e).
- Cover frame: thumbnailOffset 1000 on IG and TikTok. YouTube: type short, category 27, not made for kids, public, AI-generated on. TikTok: AI-generated on.
- Audience (11 Dec 2026): YouTube ~70% US, 69% male, ages 13–17 / 25–34 / 35–44 roughly equal. TikTok viewers 88.5% UK, 83% female, 18–24 41%, most active 9–10pm London. Instagram: 98.9% non-followers, demographics hidden until 100 followers.

## Safe zones (TikTok / Reels / Shorts buttons and text)
- The like/comment/share buttons cover x > 930 from about y 760 to 1540; the account name and caption text cover y > 1540; the top bar covers y < 130.
- Burned-in captions are centred at x 520, y 1420, at most 760 px wide (`CAP_X, CAP_Y, CAP_W` in engine.py), so no word goes under the buttons. Keep labels and circles out of those areas too. Screen-positioned stamps are pushed up so their lower edge stays above y 1240 (`STAMP_MAX`), clear of the captions and the end pill.
- The opening question is capped at 960 px including its pop-in, so it never touches the frame edges.
- Pace: the narration is sped up 18% (`VO_TEMPO = 1.18` in build_q.py, ffmpeg atempo, pitch unchanged) with short gaps between lines (gap 0.08 s, before a new section 0.14 s, before the answer 0.12 s). That puts it at about 185-200 words per minute; top Shorts in this niche measured 184-289 (median ~208) in Dec 2026, and the old pace (~160) was the slowest in the niche. Do not slow it back down.
- Length: aim for 17-25 s. Cut supporting lines before cutting a list item: the voice counts the items. To drop a line but keep its voice file, give the remaining lines `vo_i` (see build_q.py).

## Posting times (rule: each platform posts at its main audience country's peak)
- If that peak is daytime, the caption's series line says "every day"; if it is night, it says "every night". Never put a clock time in captions. (The video's end card says "tomorrow", which fits both, so one render serves all four platforms.)
- TikTok 18:00 UK (from 14 Dec; audience ~90% UK/Ireland, followers most active 9-10pm; posting at 6pm catches the general evening peak and gives the video ~3 h to build before the followers' peak) -> evening: "a new everyday secret every night".
- Instagram 18:00 UK (from 14 Dec; treated as UK) -> evening: "every night".
- YouTube 15:00 UK = 10am US Eastern (from 14 Dec; audience ~70% US; Metricool activity for the connected channel rises from 14:00 and peaks 16:00 UK on weekdays, while 21:00 scored ~40% of the peak) -> day: "a new everyday secret every day".
- Instagram: Metricool shows no activity data for the account (likely not a Business/Creator account linked to the Facebook Page); treated like TikTok until it does.
- Facebook (Metricool) 12:00 UK (Metricool: 10:00 and 12:00 tie for the weekday peak) -> day.
- Render once: `python3 build_q.py <suffix> <names>`; the same file goes to all four platforms.
- Buffer: to turn a draft into a scheduled post, send saveToDraft false with mode customScheduled and dueAt.

## Production v12 (from 14 Dec 2026)
Applied with `UP=1 python3 build_q.py <suffix> <names>` (per-video settings in `upgrades.py`); new videos put the same keys straight in their spec.
- `subshots: True`, `shot_len: 1.6` — long lines are split into punch-in reframes, so there is a new shot every ~1.6 s (competitors cut 4–12 times per 10 s). Each cut gets a light whoosh.
- `foley_on: True` + `foley: [{line, kind, at, args?, g?}]` — object-matched sounds. Since 24 Dec real things use REAL recordings by name (`zip_up`, `flush`, `coin_drop` …, see "v20"); the engine's own made-up sounds (`FOLEY`: click, thud, metal, hiss, drip, ding, buzz, drill, rattle, typing, swish, crinkle, zip, creak) are for what makes no sound in real life. Stamps thud, ✓ dings, ✗ buzzes, `air` hisses, `drops` drip automatically. Don't use vidIQ's sound effects: they can be downloaded, but its terms don't clearly allow them in monetised videos.
- `pulse` overlay (sonar rings) is added under every circle so the point that matters keeps moving; use `arrow`, `air`, `drops`, `heat` to show the mechanism.
- `tagline` — 2–4 words shown big at y≈800 in the last ~1.7 s, above the follow end card; line overlays fade out when it appears. In new videos it is also the last spoken line and loops into the hook.
- Deadpan joke: one dry on-screen line (`joke` in upgrades.py → a white label at y 1215) or spoken, where it fits. Never on a line that has a stamp.
- Motion (new batches): 3 mechanism clips per video showing the "why" in action: spec `clip` (hook), `pclip` (payoff) and a per-line `clip` key (plays from that line's start). minimax-h3 768p 5 s ≈ 30 credits each.

## Production v13 (from the 28 Dec batch) — what the top accounts do, Dec 2026
Studied: doctorhaw cow what-if (40.9M), greyboltsbody eyelash (13.5M), inplainmotion security tag (2.5M), zackdfilms Danish oaks (1.7M), oopslab safety coffin (1M), mud.and.crowns surnames (3.3M), leconfortdanslamaison pencil (1.5M).
- **Look: stylized 3D animation with cutaways.** Every image prompt asks for the same look: "stylized 3D render, Blender style, soft studio lighting, clean simple shapes, vertical 9:16", and the answer shot is a CUTAWAY / X-RAY / CROSS-SECTION showing the inside (inside the lock, under the skin, inside the wall). No realistic people's faces. Motion clips start from these frames. Not photoreal: it reads as animation, which also keeps clear of Instagram's realistic-AI rule (we label anyway).
- **Glow labels:** when the narrator names a part, `glow` it (green outline + CAPITAL label, `x,y,r` or `x,y,w,h` in image px, `text`). Prefer `glow` to `circle` for named parts.
- **Numbers:** `counter` (from, to, pre, suf, sub, col) for any verified number (years, counts, %). Never invent a number.
- **Colour meaning:** `label` with col GRN = good/works, RED = bad/fails (white text), YEL = neutral fact, BLU = measurement.
- **Sound:** a quiet `ambience` bed that sets the scene (rain, wind, night, room, city, cabin, kitchen; or a list of [name, gain]; any recording from engine/sounds works as a bed too, e.g. ["rain_real", 0.12]); character reactions via foley `vox` (args: text, e.g. "Ow!", "Huh?", "Nope."), plus `boing`, `gasp`, `pop`, `riser`. Never use another creator's original audio (Instagram now detects AI copies that reuse it).
- **Script shapes (rotate):** chain of fixes (problem → fix → new problem → fix, ends on irony); "thief/attacker tries X and fails" escalation; multi-question hook ("Why 6? Why not 4? Or 0?"); historical-irony or absurd deadpan ending; a short finished payoff that sends you back to the hook (open mid-sentence endings are out since 23 Dec: "v19").
- **Personal-relevance hooks:** "Check yours right now", "Try this right now", "If your … has this", numbered list episodes that invite "do mine next" comments.
- **Length:** objects 18–25 s; history chains and what-ifs may run 30–45 s when every 2 s has new information.

## Production v14 (from episode 24 / 29 Dec 2026) — from 30 viral AI explainer shorts watched 16 Dec
Findings (30 videos, 1.8M–30M views each, objects / history / what-if-body): 30/30 fully animated with the first frame
already moving; 27 AI voice, 28 of 29 voices male, ~3/4 American, median ~145 wpm (only sub-30 s clips read faster than 180);
23/30 have no follow request at all, the 7 that do use a 3–5 s value card ("to learn how things work"), never an episode number;
1/30 shows an episode number (end only); endings: ~13 punchline, ~8 loop back into the hook, ~5 question to the viewer.
Repeated script shapes: "you build it" chain (You want X → problem → fix → new problem → … → "Congrats, you just built a …"),
myth-flip opener ("Your washing machine doesn't wash by spinning"), strange-history twist, "try it right now" (best retention),
what-if escalation ending on a question.
Rules from v14:
- Voice: Brian on every platform, TikTok included (the af_heart TikTok test ended 16 Dec). VO_TEMPO 0.95 (~160–165 wpm).
  Write scripts for ~155 wpm: 75–115 words for 30–45 s.
- No running "NEVER NOTICED #N" badge and no numbered card: build_q.py sets badge False and a 3 s value card over the last
  line ("NEVER NOTICED THAT?" / "FOLLOW FOR EVERYDAY SECRETS") for episode >= 24. TikTok cut: no card at all.
- No episode numbers in captions either.
- The first motion clip plays from frame 0 of the hook (the first thing on screen moves).
- Length 30–45 s for chains and what-ifs, 20–30 s for single-fact objects, lists up to 35 s; every ~2–3 s brings a new beat.
- End on a punchline or a short finished payoff ("v19"); what-ifs may end on a one-line question to the viewer. No spoken "follow".
v14 additions (16 Dec, approved):
- NEV, the recurring character: engine/img/nev_ref.jpg (raw: https://raw.githubusercontent.com/aakarsh-hub/aakarsh-hub/media/engine/img/nev_ref.jpg).
  A small original stylized 3D clay figure: smooth round matte teal head, two glossy black dot eyes, no mouth/nose/hair,
  bright yellow hoodie, teal mitten hands, white sneakers. Nev acts out the problem in 2–3 shots per video (pushing, trying,
  failing, reacting); objects stay the hero of the answer/cutaway shot. Always pass nev_ref.jpg as a reference image and
  describe him with the exact words above. Never put Nev in a medical or health role.
- Spec "keys": 2–4 key nouns per video drawn in cyan in the captions (the spoken word still turns yellow).
- Spec "hud": a persistent counter under the small title for what-ifs and timelines,
  {"label": "YEAR", "at": [[line_index, "1690"], [4, "TODAY"]]}; appears after the hook title shrinks.
- The first spoken sentence contains the exact phrase people search ("Why are plane windows round?"), because TikTok and
  YouTube search read speech and on-screen text, not only the caption.
- End on a visual punchline where it fits: the last shot shows the ironic or absurd result (Nev's reaction, the fix
  backfiring), not just text.

## Growth additions (16 Dec 2026, approved)
- LONG COMPILATION (watch hours): engine/build_long.py turns TikTok-style cuts into one 16:9 video (blurred background,
  "#n of N" and the question in side panels) and writes YouTube chapter lines. First one covers everything public by
  29 Dec (episodes 6–23, ~8 min); then one every second weekly batch with the videos since the last one, only when it
  reaches 8+ minutes. Strongest video first. Posted as a regular (not Short) YouTube video via vidIQ and on Facebook.
- SECOND DAILY SHORT ("remix", YouTube only, 23:00 London = 6pm US Eastern): a new 25–35 s script that recombines facts
  and pictures we already have (themed lists, speed rounds, "which one did you know", part 2 of a winner) with a new Brian
  voiceover (~15 credits) and no new images or clips. Only topics already public on the remix's date; at least one new
  verified fact each; never re-upload an old video unchanged.
- Profile: Nev avatar on all four accounts; bios in the channel voice (see the 16 Dec chat).

## Voice change (17 Dec 2026, approved)
FROM 31 DECEMBER 2026 "v26" COMES FIRST: 15 scripts are recorded; no new recording with Liam's number before `engine/same_voice.py` says it is still him.
From the remixes (21 Dec) and the main videos of 29 Dec onwards, every platform (TikTok included) uses vidIQ voice
LIAM — "Energetic, Social Media Creator", young American male (voiceId TX3LPaxmHKxFdv7VOQHJ) — instead of Brian
(nPczCjzI2devNBz1zQrb, used until 28 Dec). Reason: the viral explainers studied mostly use a young, conversational
American male; Brian is middle-aged and deep. Liam reads faster than Brian: measure words per minute on the first render
and set VO_TEMPO in build_q.py between 0.88 and 1.0 so speech lands at 150–170 wpm; record the chosen value here.
- Values used so far: 0.98 for the 20 Dec batch (episodes 24–30, 29 Dec – 4 Jan); 0.95 (LIAM_TEMPO) for the 21 Dec re-cut
  of episodes 17–23 (≈162 wpm; Liam reads ≈171 wpm at 1.0).
- Brian was last heard on 21 Dec (plane window). Episodes 17–23 (22–28 Dec) were re-voiced with Liam on 21 Dec, so every
  video from 22 Dec on is Liam. See "Liam/Nev re-cut of 22–28 Dec" below.
- Voice files: download them straight from assets.vidiq.com with curl in the cloud workspace (works since 21 Dec); the Mac is
  only the fallback. Commit them to engine/vo/<base>/ (the 21 Dec re-cut's are in engine/vo_liam/<base>/) so a later
  compilation or remix can rebuild the video.

## Amazon affiliate (17 Dec 2026)
Aakarsh's own Amazon UK Associates tag: nevernotice03-21 (account in his name, payments set up). Never use nevernotice0a-21
(a different person's account). Links: https://www.amazon.co.uk/dp/<ASIN>?tag=nevernotice03-21 — real, in-stock products
found on amazon.co.uk, no third-party link shorteners, never show prices, always the disclosure
"As an Amazon Associate I earn from qualifying purchases."
- CORRECTED 22 Dec: links in YouTube Shorts descriptions and comments can't be tapped (support.google.com/youtube/answer/13748639).
  Links work in the channel profile, in long-video descriptions, in the Instagram bio, in Facebook captions and in Facebook comments. So Shorts point to
  the link page in the channel profile, compilations carry the full list, and on Facebook the link is in the FIRST COMMENT (since 24 Dec, see "v20").
- Every line with a link, or pointing to one, starts with "Ad ·" (UK advertising rules: the label comes before the tap).
- Say what the product is ("Glass milk bottles for your fridge"); "the one from the video" only when it is the same kind of thing.
- 22 Dec: the three queued videos with a product (milk jug 30 Dec, soda bottles 1 Jan, sink 4 Jan) were re-captioned this way on
  YouTube, Facebook and Instagram.

## Link page (new on 31 Dec 2026)
- TWO pages since 31 Dec 2026, 19:40, one per language, and neither names the other: https://thereitgoes.netlify.app (English films and accounts; until 1 January 2027 nevernoticed.netlify.app, which now forwards to it) and https://nevernoticedworld.netlify.app (Hindi films and accounts; until 1 January 2027 nevernoticedhindi.netlify.app, which now forwards to it). Source and how-to: engine/linkpage/README.md. Each shows its channel's newest film by itself (it reads YouTube's public feed). Scheduled runs do nothing for them and put nothing online there.
- The 13 answers of the first videos stand only on the English page, with their Amazon links (tag nevernotice03-21, every such line begins with "Ad", the Associates sentence, no prices). The new films get no product links.
- Amazon Associates refused a claude.ai address on 17 Dec; nevernoticed.netlify.app IS in the Associates website list. The new address thereitgoes.netlify.app has to be added there by Aakarsh himself (told him on 1 January 2027).
- Set as: first link on the YouTube channel and on the Facebook Page of the same language, named "All our films"; under it the links to the other accounts of that language. Instagram bio link must be added in the Instagram app (web can't edit links). TikTok once the account can add a bio link (1,000 followers).
- Captions: exact wording per platform is in the batch prompt, step 7 ("Ad · 🛒 <what it is>…"). YouTube descriptions carry "More everyday secrets: https://nevernoticed.netlify.app" before the hashtags; on Facebook that line is the first comment ("v20"). Never a raw URL in Instagram/TikTok captions. A caption may point to the bio only when that product's card is live.

## v15 (17 Dec 2026, approved by Aakarsh) — loops, shorter singles, two-sided questions
- SEAMLESS LOOP on every v14+ video: build_q's V14_CARD now sets loop=True. The engine crossfades the last 0.5 s into frame 0 (test: last frame vs first differs ~0.6%), the music tail crossfades into the music's own start and the end no longer dips in volume. Script side, CHANGED 23 Dec ("v19"): the last spoken line is a finished sentence; only the picture and the music loop.
- SINGLE-FACT videos 20–25 s (50–62 words at ~155 wpm). Finishing and replaying beats length. Chains, history and what-ifs stay 30–45 s.
- COMMENT QUESTION is two-sided and answerable in a word: "Did you know this? Yes or no 👇", "Team round or team hex? 👇", "Which one surprised you, 1, 2 or 3? 👇". Same question in the TikTok caption, Instagram first comment and YouTube description. The daily reply task answers the first comments.

## Budget plan to 11 Jan (approved by Aakarsh, 18 Dec 2026; changed 21 Dec)
- Balance 18 Dec: 2,355 credits; runs on 20 Dec, 27 Dec, 3 Jan, 10 Jan share it (~550 each after a 150 reserve). vidIQ Max renews 11 Jan (6,000).
- CHANGED 21 Dec (approved by Aakarsh): the Sunday 10 Jan run is SKIPPED and replaced by a one-off run on Mon 11 Jan at
  13:41 London, just after the renewal (12:41 UTC), so the credits left before the renewal went into upgrading 22–28 Dec
  (~411 credits) instead of a third pre-renewal batch. Balance after the upgrade: 1,327 (1,127 monthly + 200 add-on),
  shared by the 27 Dec and 3 Jan runs (~590 each after the 150 reserve). Monthly credits left at the renewal are lost;
  add-on credits stay. Aakarsh offered a top-up of up to £8 this month if a run can't cover its essentials.
- Until the renewal: NO remixes. Every main video still gets ALL v14 + v15 changes. Spend order: Liam voice (~14–28) → ONE 5 s hook clip (30, never cut) → TWO new pictures (12 each): A = Nev with the object (also the hook clip's start frame), B = the answer cutaway; other beats reuse A/B with camera moves, subshots and overlays → 3rd/4th picture only if budget remains.
- From the first run after the renewal (the 11 Jan one-off): 7 main videos with 4–5 pictures and TWO clips (hook + answer), 7 remixes restart, spare credits to a third clip on the strongest scripts. Runs on 11, 17, 24 and 31 Jan and 7 Feb share the 11 Jan refill (~1,170 each); the next renewal is 11 Feb.
- Remix check: after 3 weeks of remixes, if they average under a third of a main Short's YouTube views, recommend stopping them and moving the credits into clips.
- Why: the hook clip (first frame already moving) was common to all 30 viral videos and feeds all four platforms; remixes only add YouTube posts.

## Openers and tone (18 Dec 2026, approved by Aakarsh)
- 14 of the first 18 scripts opened "statement → Most people think… → The real reason is…". Never again as a default:
  - No video opens with "Did you know" / "Do you know".
  - "Most people think…" at most once a week; "The real reason is…" at most once a week; no sentence in more than two videos a week.
  - Open in the shape's own way: chain "You want X. But…", myth-flip "Your coin's ridges aren't for grip.", try-it "Run your thumb over F and J. Feel that?", list "Three things on every plane…", what-if "What if pencils were round?", cold open "1912. A tailor in Nevada…".
- Tone follows the shape (vidIQ audio tags): chain → playful ([curious], [excited], [amused] at the fix that backfires); myth-flip → confident ([confident] or [dramatic] on the flip); try-it → direct and warm ([curious], [warm]); history → storyteller ([calm], [mysterious] on the turn); list → building ([intrigued] per item, [dramatic] for number one). [whispers] only for a genuinely dark history beat, never by default.
- Episodes 16, 17, 19–22 (21–27 Dec) were re-cut on 18 Dec with new lines 1–2 (build_q.NEWLINES) and main renders at VO_TEMPO 0.95 (files *_s.mp4); TikTok cuts re-rendered as *_tt.mp4.
- Swapped on 18 Dec: Instagram/TikTok (Buffer assets), Facebook (Metricool media; also gained the link-page line). YouTube re-uploaded at the same 15:00Z slots: plane sP3E7UfqgAE, keyboard -AtQZ0eQ9ZI, coin i-UCij_mia0, mirror f1UTEvT8oGM, pencil rGtmW7rI10U, tape LD8NjbdGQpA. The old uploads (53RmyaJ_r5Y, SqVAa_oOGXo, uoIOdisvJdU, 5yOewn9gv34, ILxqngYNgiU, OQyr0XVUQoQ) are private with no publish time — never republish them.

## Weekly design-psychology slot (approved by Aakarsh, 20 Dec 2026)
- From the 27 Dec run: exactly 1 of the 7 main videos each week is DESIGN PSYCHOLOGY — a hidden trick built into an
  everyday place or object to steer what people do. Still the "Never Noticed" angle: an object or place first, the trick second.
- Good topics: prices ending in .99; milk and bread at the back of the supermarket; lift "close door" buttons that often do
  nothing; pedestrian-crossing buttons that do nothing at some junctions; no clocks or windows in casinos; sweets at checkout
  height; scented air in shops; red and yellow in fast-food logos; IKEA's one-way maze; "only 2 left" labels; the free gift
  that's the cheapest item; decoy middle sizes (popcorn, coffee); restaurant menus without currency signs.
- Only claims with a solid source (a study, the company itself, or a regulator). No pop-psych about brains, personality,
  body language or "X% of people". If a well-known claim turns out to be a myth, the myth-flip IS the video
  ("The close button works… sometimes").
- Shape: myth-flip or try-it opener; tone confident and a little conspiratorial ([confident], [mysterious] on the reveal, no whispers).
  Comment question two-sided ("Fell for this? Yes or no 👇"). Nev may play the shopper being tricked; never a health or medical role.
- Spread it: not on the same weekday two weeks running; never two psychology videos in a row.
- Tracking: record each one in the approval message as "PSYCH SLOT" with its date. In the 31 Jan run (moved from 17 Jan on
  21 Dec: the third one only goes out 19–25 Jan), compare the three psychology videos (27 Dec, 3 Jan and 11 Jan batches)
  with the same weeks' object videos on 7-day views and follows per platform.
  If they beat the object average → recommend 2 slots a week; if clearly below → recommend dropping it. Report, don't decide.
- Not added (decided 20 Dec): unsolved mysteries, standalone random facts, general pop psychology.

## Liam/Nev re-cut of 22–28 Dec (21 Dec 2026, approved by Aakarsh)
- Episodes 17–23 (keyboard 22 Dec, plane list 23, coin 24, side mirror 25, pencil 26, tape measure 27, kitchen 28) were
  re-made with the full v14/v15 look: Liam voice at LIAM_TEMPO 0.95 (new scripts in engine/liam18.py, one per caption line,
  no "Did you know" openers), a Nev picture with the object as the first shot (engine/img/nev_<topic>.jpg) and a 5 s Nev hook
  clip from frame 0 (engine/clips/nev_<topic>.mp4), the value card (no badge) and the seamless loop.
- Rebuild (from engine/): `LIAM=1 LIAM_TEMPO=0.95 UP=1 python3 build_q.py _l <bases>` and
  `LIAM=1 LIAM_TEMPO=0.95 UP=1 python3 build_tt.py <bases>`; voice files in vo_liam/<base>/l<i>.mp3 (vidIQ job
  job_1ae793ab-5f7f-4ba5-bc1a-2b9285f10e33). Hosted files: videos3/<base>_l.mp4 (main) and videos3/<base>_l_tt.mp4 (TikTok cut).
- Swapped on 21 Dec on every platform: Buffer Instagram/TikTok assets, Metricool Facebook media (posts got new ids), and
  YouTube re-uploaded at the same 15:00Z slots: keyboard 46wniCw4G_4, plane list Q-TgR4PFrYc, coin hPkI4p-RaiU, side mirror
  6iGp1kdZl0w, pencil Vf5pDO2MEUQ, tape measure tLIbDDs5ojE, kitchen 8MpQHNePA1Q. Plane window (21 Dec) stays sP3E7UfqgAE.
- PRIVATE OLD COPIES — never republish them, never count them in analytics: 53RmyaJ_r5Y, SqVAa_oOGXo, uoIOdisvJdU,
  5yOewn9gv34, ILxqngYNgiU, OQyr0XVUQoQ (replaced 18 Dec); -AtQZ0eQ9ZI, XL3U4jK2_ow, i-UCij_mia0, f1UTEvT8oGM,
  rGtmW7rI10U, LD8NjbdGQpA, 7Qw4EvPxdYI (replaced 21 Dec). PhPmqt0L4ZQ is an unrelated private long video from Jan 2026.
- Credits: ~411 (7 Nev pictures 84, Liam voice 42, 7 hook clips 210, YouTube un-scheduling and checks ~75).
- What's still older about these seven: their scripts and most pictures predate v14 (only the hook shot is new), so judge
  "v14/v15 vs earlier" mainly on 29 Dec onwards.

## Buffer queue (free plan: 10 scheduled posts per channel)
- Approved Instagram/TikTok posts that don't fit stay as DRAFTS that already carry their date. Each weekly run first moves
  waiting drafts into the free slots (date order, edit_post with mode customScheduled, the draft's own dueAt at 18:00 London,
  saveToDraft false), then schedules its own approved batch as far as slots allow and leaves the rest as dated drafts.
- 21 Dec: scheduled through 31 Dec on Instagram and 30 Dec on TikTok; waiting drafts: TikTok 31 Dec and both channels 1–4 Jan.

## Files from the 20 Dec batch (episodes 24–30, 29 Dec – 4 Jan)
- That run pushed nothing to the repo (no specs5.py, pictures, clips or voice files), so those videos can't be re-rendered.
  The finished files were recovered from Buffer on 21 Dec: videos_2026-12-29/ep24_goosebumps.mp4, ep25_milk_jug,
  ep26_ball_drop, ep27_soda_list, ep28_wrinkly_fingers, ep29_traffic_lights, ep30_sink_overflow (main renders) and
  videos_tt/<same name>_tt.mp4 (TikTok cuts, used for compilations).
- YouTube: E6lCvuCWX7M (29 Dec), 0_H5j8-A3Js (30), bZAbqR3Jqj0 (31), sL3yy9lradw (1 Jan), H33gYx0OPCQ (2), XQbruANVEEs (3),
  zrKLK6-lwuM (4). Facebook: all seven scheduled in Metricool at 12:00.
- Rule since 21 Dec: every run commits its specs, build_q.py changes, pictures (engine/img/), clips (engine/clips/), voice
  files (engine/vo/<base>/) and renders before asking for approval, and checks the push landed.

## v16 and the Nev story pilot (22 Dec 2026, approved by Aakarsh)
- Year fix: ep24, ep27 and ep28 showed years with a comma ("2,020", "2,024", "2,013"). Their sources are lost, so
  engine/fix_years.py covers the number with a plate in the finished files. Swapped on Instagram, TikTok, Facebook and YouTube.
  Old private YouTube copies, never republish: B8O3-CSLQUU, XUF7BiG__aQ, jLTWXXIR66w. The engine no longer puts commas in years.
- Text (episode >= 31, build_q.V16_TEXT): the title leaves after 3 s (`title_secs`); only the newest text label shows (`one_label`).
- Sound-off picture test for every new picture and clip: what would a stranger say it shows?
- Why (research 22 Dec): median views of recent Shorts on small channels: The Last Shim 60K (440 subs), Hidden Mechanic 61K, You Change
  History 34K, INNER DETOUR 24K, wricy 11K, Why Though? 5K; ours ~1.3K. Their hits are fully animated stories with captions as almost
  the only text and ~170–205 wpm. Big hits are rare even there (Why Though?: 2 of its last 48 passed 100K).
- NEV STORY FORMAT (one pilot in the 27 Dec run; more only if Aakarsh approves):
  - Shape: Nev does something odd to an everyday object (no question first) → a rival laughs → the rival does it the "sensible" way →
    it goes wrong, getting worse → one cutaway, one or two sentences and one everyday comparison → the rival copies Nev, looping to line 1.
  - 45–58 s, ~140–155 words, 155–170 wpm with a pause before each punchline (was 175–185; changed 23 Dec, Aakarsh prefers the calmer voice), every shot moving, one action per clip. Captions are the main text; labels only in the cutaway.
  - Title "Why He…" on screen and on YouTube; the search question goes in the description, tags and TikTok caption.
  - The rival is our own character: "Bo, a small stylized 3D clay character with a smooth round matte orange head, two glossy black dot
    eyes, no mouth, blue dungarees over a white T-shirt, orange mitten hands and brown boots". Make one reference picture of Bo with Nev
    (nev_ref.jpg as reference), save it as engine/img/bo_ref.jpg, and give both references to every clip so they stay the same.
  - Never copy another channel's story, wording or shots. Nobody gets hurt; the rival is embarrassed, never humiliated.

## v17 — what our own numbers say (22 Dec 2026, asked for by Aakarsh)
On 22 Dec Aakarsh had a course written from this channel ("Never On Camera") and asked for its strategies to be applied here too. Most
were already in place (hook clip, loops, sound-off test, one label at a time, TikTok cut, two-sided question, slower voice, AI label,
native YouTube scheduling, daily replies, outreach comments). These were not, and start with the 27 Dec run:
- TRACKER: engine/tracker.csv, one row per main video; `python3 engine/tracker.py` prints medians, verdicts and which kinds do best.
- TOUCHABLE FIRST. 22 Dec, 17 videos: things people can touch or look at the same day lost 39% of Instagram viewers in three seconds
  (14 videos), planes 61% (3 videos). Lowest losses: plastic chair 24%, padlock 26%, Converse 30%, screws 32%. At least 6 of 7 videos a
  week are touchable; planes at most one every second week (until 31 January 2027 one plane list every Sunday instead: "v24").
- REPEAT / TRY AGAIN / DROP by number of platforms at twice our own median (2+ = make two more, 1 = one more try there, under half
  everywhere = drop). Winners so far: cabin lights, 3 tiny details, plastic chair, screws, padlock, towel, jeans rivets, car features.
- FIVE OPENINGS per script, at least three kinds, ten words or fewer, chosen next to the first frame with the sound off. Log the kind
  as `opening` in the tracker. Kinds, with a padlock as the example:
  - contradiction: "The second hole in your padlock isn't a keyhole."
  - question people type: "Why does your padlock have a second hole?"
  - reassure and tease: "There's a hole in the bottom of your padlock. Relax."
  - try-it: "Turn your padlock upside down. See that hole?"
  - start in the middle: "It's raining, and your padlock is quietly drinking it."
  - odd behaviour: "Somebody drilled a hole in this lock on purpose."
  - choice: "One of these two padlocks will rust shut. Which one?"
  - list: "Three holes in your house that aren't mistakes."
  Until now nearly all of ours were plain statements, so there is nothing to compare yet. After about ten videos of two or more kinds,
  compare their three-second loss and say which to use more.
- ONE CHANGE A WEEK, chosen from the weakest of: stayed past 3 seconds; average watched; shares, saves and comments per 1,000 views;
  follows per 1,000 views. Never change voice, length and look in the same week.
- NAMED SERIES in the captions and as YouTube playlists: "Made That Way" (objects, history, body), "Hidden In…" (lists: Hidden in Your
  Kitchen…), "Tricked by Design" (design psychology), "You Asked" (a real viewer question). Not on screen, no part numbers.
  Playlist ids (created 23 Dec 2026, public, newest first): Made That Way PLJdGLH70XmUg, Hidden In… PLYgh5gsVve74,
  Tricked by Design PLPjA40DZ3Vm4 (empty until the first design-psychology video is scheduled). Every video from 6 Dec to 4 Jan is
  already in one of the first two. Add each new one with the Windsor.ai for Social Media action youtube_add_video_to_playlist
  (account "214543", playlist_id, video_id; tested, works on scheduled videos too). There is no playlist for "You Asked" yet: put
  those in Made That Way.
- YOUTUBE AUTOMATIC DUBBING is on since 23 Dec 2026 (Studio, Settings, Channel, Advanced settings; dubs go live without review).
- YOU ASKED: only real questions from comments, their words on screen, never their handle.
- OPEN DOOR: only tease videos that are already made.
- REMAKE, NEVER RE-UPLOAD: new opening, new pictures, after 4 weeks at the earliest.
- COMPILATIONS get a two-sentence spoken introduction and a short connecting line between parts: build_long.py --lines vo/<name>
  (lines.txt plus l0.mp3, l1.mp3 …; tested 22 Dec). Then set the compilation as "Related video" on its five best Shorts: that is the
  one link in a Short people can tap. On 24 Dec the chooser in YouTube Studio (computer) listed none of our Shorts, although YouTube's help page says
  Shorts can be linked; every feature level is switched on for the channel. So the plane list waits for the compilation of 30 Dec.

## v18 — 3D cut-open test, and plainer openings for the rest (23 Dec 2026, approved by Aakarsh)
Why. On 23 Dec we compared our videos with the AI explainers that are pulling millions now (You Made It: about 142M views from 42 Shorts since
16 Oct; OddFrame's pipe filled with sand: 10.75M in 7 days). Theirs are simple 3D models, often cut open, in one shot that never stops moving; ours
are mostly still pictures with a slow zoom. Measured change in the picture (48x84 frames, 4 a second): ours about 3 with 8 cuts, theirs 12 to 30 with
0 to 2 cuts per 10 seconds. On TikTok 28% of our viewers leave in the first second, 53% by second 3. We get 0 to 3 shares or saves a video.
What stays uncertain: the proof is mostly on YouTube (You Made It has 92 TikTok followers), and hits are rare (one small channel: 141,000 views, then
2,000 and 2,000). So it is a TEST: 3 of the 7 videos in the 27 Dec batch and 3 of the 7 in the 3 Jan batch. More only if Aakarsh approves it.

THE THREE 3D VIDEOS (tag "3D TEST"; tool and full how-to: engine/kit3d/README.md)
- Only for things with something hidden inside: locks, latches, plugs, taps, switches, pens, zips. Pictures for everything else.
- One continuous shot. The first frame shows the object and the hidden part, already moving. Cut it open, show it fail, then show the fix.
- KEPT FROM THE PICTURE VIDEOS (Aakarsh asked on 23 Dec in the evening to compare both batches and keep what the older one did better): Nev, in real 3D
  (engine/kit3d/nev.js), as the person in the story, from the first frame; labels on the part being named, one at a time; a year stamp in history videos;
  capital captions with the spoken word in yellow and key words in cyan; the follow line, small, over the last sentence.
- LEFT OUT: the big title for 3 seconds (it covers the object while the captions already show the question), end card, tagline, badge, hook clip, red
  stamps, circles and ticks, still pictures.
- Nev isn't named in these three scripts: he plays the person the narrator talks about (the queen, you). In later 3D videos name him once, if the line needs him.
- VOICE AND STORY, changed the same evening. Aakarsh watched the first previews (free stand-in voice, 182 to 217 words a minute, pauses of 0.1 s):
  "the 3D explanation and graphics are all good but the voice modulation, storytelling etc was better in the previous videos". Measured, he was right:
  the picture videos with Liam run at 143 to 165 words a minute with 11 to 13% silence and a voice that moves over 17 to 18 semitones; the previews had
  half the pauses and moved over 10. So the speed of the hits (214) is NOT copied. Liam reads directed lines (voice tags) at his own pace, 135 to 178
  words a minute, with real pauses: 0.2 to 0.3 s between ordinary lines, 0.4 to 0.55 s before a turn and after a joke. 20 to 37 s.
- A story, not an explanation: the viewer's own thing and something odd → a first piece of the answer within 5 seconds, as a secret or a threat → who had
  the problem and how it went wrong → the turn → how it works → something to use tonight → a finished last line with a small payoff ("v19"). How to write and
  direct it: engine/kit3d/README.md. Model: the toilet (a queen, a stink, a watchmaker).
- Never send Aakarsh a preview with a stand-in voice.
- The same file on all four platforms (no separate TikTok cut). AI labels on, as always.
- Titles follow one pattern: "The Hidden Plug in Your Toilet", "The Hidden Lock in Your Zipper".
- 27 Dec batch: zipper, seatbelt and toilet (stories rewritten and Nev added on 23 Dec in the evening: he is the queen on the toilet, he rides the zip tab like a swing,
  he wears the belt on top of its reel). 3 Jan batch: three new ones. Ideas: click pen, light switch
  that snaps, door lock and key, kettle that switches itself off, pump bottle, stapler, tape measure lock, ballpoint tip, bike bell, tap washer,
  UK plug's long top pin (UK, so not first choice for YouTube). A padlock remake not before 14 Jan (posted 17 Dec; V17 "remake").

THE OTHER FOUR (and every video after the test, until Aakarsh decides otherwise)
- The odd detail is on screen and in the first words within one second.
- Keep the storytelling of the earlier videos (Aakarsh, 23 Dec, evening): directed voice, pauses, the turn, a person where the facts allow it. The first
  piece of the answer comes within 5 seconds in plain words ("It's a drain."); the full reason waits for the turn, then how to use it, with one more surprise
  near the end. A list says what its best item does within 5 seconds. The Nev story keeps its own shape.
- Captions say "Send this to someone who…", not "Tag someone who…": Instagram's head says sends matter more than comments.
- YouTube titles state the fact plainly. Never "Terrifying", "Genius", "Shocking", "The Real Reason", "You Won't Believe".
- Everything else stays (title for 3 s, value card, Liam at 150 to 170 words a minute), so the 3D look can be judged on its own.

WHAT SIMILAR CHANNELS SHOW (checked 23 Dec, evening; facts for later runs, not rules)
- Our reactions per view are normal, our reach is not. Followers per 1,000 plays: ours 0.5 on Facebook; mildly.elsewhere (TikTok, 109,000 followers) at
  most 1.2 on its ten biggest videos. Likes per 1,000 plays on Instagram: ours 8.1; xrayslice (35,600 followers, same topics as ours) 4.8.
- Those channels post two or three a day; we post one.
- Five of mildly.elsewhere's ten biggest videos share one title pattern ("How a hole … becomes a …": 34.5M plays together). Its biggest (20.4M) and its best of
  23 Dec (97,000 against 12,000 and 3,600 the same day) are about one person's odd decision.
- Our lists do best on Instagram: 1,128, 1,730 and 1,720 plays against a median of 602 for the other videos since 11 Dec. The plane list of 23 Dec, the first list with
  Liam, was watched for 19.3 s on average there, the longest of all 18 videos (it is also the longest video). On Facebook and TikTok lists are not ahead.

COMPARE in the 11 Jan and 17 Jan runs, 3D against that batch's picture videos, each at the same age: TikTok watching at 1 s and 3 s, Instagram
three-second loss, YouTube views and average percentage viewed, shares and saves per 1,000 views, follows per 1,000 views. Six videos are few: say so,
report the numbers, recommend, don't decide.

## v19 (23 Dec 2026, late evening, approved by Aakarsh) — finished last lines, length, two posts a day

FINISHED LAST LINES (every new video, picture or 3D; replaces the open "last line runs into the first" of v15 and v18)
- He watched the toilet video, which ended "So next time a kid asks…", and heard a mistake: "The end of the video has been ended abruptly." A sentence that
  only the replay completes sounds cut off to everyone who watches once. Of the 30 viral videos studied on 16 Dec, 13 ended on a punchline and 8 on an open loop.
- So: a whole sentence with a small payoff, then about half a second of calm. "So next time a kid asks, you'll have the answer." "So next time someone asks,
  blame the thieves." "So yes, it lies. For your own good." The picture and the music still run into the start, so replays stay smooth.
- Best last pictures: Nev back on screen, relieved or pleased, in the pose of the first frame.
- Four videos that were already scheduled ended open: coin ridges (24 Dec), side mirror (25 Dec), pencil (26 Dec), sink (4 Jan). Versions with finished last lines were made on
  23 Dec: videos3/<base>_l2.mp4 and videos3/<base>_l2_tt.mp4 (rebuild: LIAM=1 LIAM_TEMPO=0.95 UP=1, build_q.py _l2 / build_tt.py, last lines in liam18.py END), and
  videos_2026-12-29/ep30_sink_overflow_l2.mp4 with videos_tt/ep30_sink_overflow_l2_tt.mp4 (the old file, ended half a second after its last full sentence).
  SWAPPED on all four platforms on 24 Dec after his yes. YouTube ids now: coin nvKr0jN5MVs (24 Dec), side mirror bCI_ODpSAko (25 Dec), pencil DJ2UyV2Uz-k (26 Dec), sink
  FfO0u_BG3DA (4 Jan), all 15:00, AI answer on, in the playlist Made That Way. The old copies hPkI4p-RaiU, 6iGp1kdZl0w, Vf5pDO2MEUQ and zrKLK6-lwuM are private without a
  publish time and out of the playlist: never publish them.

- ASKED AGAIN ON 24 DEC (does a script loop bring more views and followers than an ending?): no, keep the finished last line. What was found on 24 and 25 Dec:
  * Best comparison available: Hidden Mechanic (YouTube, "How You Invented …", 16.3K subscribers), one maker, one format, one Short a day. From 3 Nov to 23 Dec, 31 Shorts ended on an open
    loop ("All because", "And sure,") and 21 on a finished line. Typical (median) views 65K against 56K; in the weeks when he mixed both, 7 to 23 Dec, 52.5K against 52K. A random open one beats a
    random finished one 53% of the time: a coin toss (p = 0.38). Within one kind of ending the views run from 10K to 790K and from 13K to 7.4M: topic and opening decide, not the ending.
  * You Change History (same size, 18.4K) ends every script we read (8 of 8): 38.8M views with 77 Shorts, 8 above a million. Zack D. Films (30M): 12 of 12 end on a finished sentence.
  * Our own first five videos (6–10 Dec) had an open loop. Against 11–21 Dec: 22% against 51% still there in the last seconds on YouTube, 0.7 against 1.9 new subscribers per 1,000 engaged views,
    and fewer replays, not more. Not a clean test (other voice, a spoken follow request).
  * Counting: YouTube's engaged views, which partner earnings are based on, leave loops out (https://support.google.com/youtube/answer/12220281). In 10,110 Facebook Reels of brands seamless loops helped
    videos of up to 7 seconds; the longer the video, the less (https://emplifi.io/resources/facebook-reels-data/). Ours run 20 to 35.
  * A last line that is finished AND happens to lead into the first one ("That's the real reason." → "Your tape measure hook is loose") is fine, but not a goal.

LENGTH (checked 23 Dec, because he found 35 seconds a little long: "if other AI reels are that long, then it's fine")
- Zack D. Films on Instagram (narrated 3D, closest to ours): the 12 latest reels last 26 to 59 s, median 35 s, 0.2M to 3.3M plays.
- mildly.elsewhere, ten biggest on TikTok: 61 to 75 s (4.7M to 20.4M plays). trialandeureka, ten biggest: 68 to 82 s (1.6M to 11.2M).
- Big YouTube Shorts on everyday objects in December: 25, 54, 57 and 58 s (1M to 4.8M views). Short wordless cutaways (xrayslice): 9 to 20 s.
- So 30 to 37 s stays for our 3D stories. Never stretch or cut a story to reach a number: cut a line only when it adds nothing.

TWO POSTS A DAY FROM WED 13 JAN 2027, TWO LISTS A WEEK (his yes of 23 Dec; first made in the 11 Jan run, right after the credit renewal)
- Why: our reactions per view are as good as those of similar channels, our reach is not ("v18"), and those channels post two or three a day. Buffer's data:
  on TikTok 11 or more posts a week bring about 34% more views per post than one a week; on Instagram 10 or more a week bring the fastest follower growth
  (https://buffer.com/resources/how-often-should-you-post-on-tiktok/, https://buffer.com/library/how-often-to-post-on-instagram/). Averages over many accounts, not a promise.
- The second slot replaces the YouTube-only remix Shorts, which never restarted. A new video on four platforms is worth more than a re-cut on one.
- What fills it each week (target 7, never fewer than 4 good ones, a weak idea leaves the slot empty): the week's second LIST; up to 3 NEW 3D scenes; the rest
  SECOND QUESTIONS, a finished 3D scene used for another question with a new story, opening, camera path and labels. Ideas: toilet, why its water moves on a windy night;
  zipper, why it splits open behind the slider (a worn slider, squeezed gently with pliers); seat belt, what the little plastic button on the belt is for.
- Times (Metricool, share of the best hour, week of 11 Jan): TikTok 12:00 (93%), Instagram 12:00 (no data yet), Facebook 18:00 (79%), YouTube 20:00 (50%; the old remix
  hour 23:00 has 24%). The main slot stays: Facebook 12:00, YouTube 15:00, TikTok and Instagram 18:00.
- Posting: Buffer's free plan holds 10 scheduled posts per channel, so the second slot goes through vidIQ (YouTube, Instagram, TikTok) and Metricool (Facebook).
- Cost: about 220 credits a week (the list about 134, six 3D voices about 84). The main seven then have about 860 a week, about 123 each.
- Risks we accepted: 14 videos a week to check and approve, twice the drawing time, and sameness (YouTube's "repetitive content" rule): that is why a second question
  must have a new story, opening and camera, and why a slot may stay empty.
- WHY LISTS (24 Dec). First plane list, YouTube, 14 hours: 21,600 views (usual 1,250), 30 subscribers by then (18 the day before), 77.4% stayed to watch, 31 of 35 seconds watched on average, 95% from the
  Shorts feed. "Stayed to watch" of the others: chair 71, padlock 71, Converse 70, 3 tiny details 68, keys F and J 63, cabin lights 59, screws 59, windscreen 58, towel 57, car features 55, round windows 54, plane
  hole 46, fuel arrow 43, toothpaste 43, pen cap 41, jeans pocket 40. Lists against a usual single fact: YouTube 6,531 / 1,118 / 21,600 against 1,250; Instagram 1,128 / 1,732 / 2,113 against 184; Facebook 318 / 5,441 / 961
  against 330; TikTok 204 / 240 / 645 against 630, so TikTok doesn't care yet. The one four-item list was the weakest: three items. Holiday travel helped too (the FAA expected 23 Dec to be the busiest day of the season).
- SECOND PLANE LIST for Sunday 3 January and BABY GEAR LIST for the week 12–18 January: his yes of 24 Dec; scripts in ideas_backlog.md, dates and steps in weekly_batch_prompt.md V18.
- CHECK in the 31 Jan run: total weekly views and the median per video, per platform and per slot, against 29 Dec to 11 Jan, plus followers. Suggest going back to one a day
  on a platform when its total views are not at least 40% higher or the main slot's median fell by more than 30%. Report it; Aakarsh decides.

## vidIQ's free daily credits (27 Dec 2026, asked for by Aakarsh)
- A scheduled task ("Claim daily vidIQ credits", every day 06:37 London) claims them with vidiq_daily_credits_claim: free, once per UTC day. Aakarsh says it is 100 a day; the add-on balance was 300 on 27 Dec. vidIQ can change or end it.
- They go into the add-on balance: not reset on the 11th, and used only after the plan's own credits (support.vidiq.com/en/articles/13928456). So plan a month with 6,000 plus what vidiq_balance shows as addOnCredits, and never count on days that haven't come yet.

## v20 — real sounds, links in Facebook's first comment, Facebook's AI label (24 Dec 2026, approved by Aakarsh)
- REAL SOUNDS. Until 24 Dec every object sound was made by the engine (the toilet video had no flush you could recognise). engine/sounds now holds 88 cuts (99 since 26 Dec) from real recordings and
  find.py, which searches 20,740 more: Freesound clips marked CC0 (public domain) in the FSD50K and ESC-50 collections. No credit is needed; library.json still names title, author and page of each.
  `-add` checks the clip's own page and refuses it when it doesn't say CC0 or is gone (two were gone). Choosing: a sound recogniser (YAMNet) names what it hears; take the clip where it names the
  object with the highest score, that starts at once and has a quiet floor. The recogniser doesn't know every object ("seat belt", "tape measure"): then trust title, start and floor.
- HOW THEY SOUND IN THE MIX: rec() in engine.py makes all recordings about equally loud (the loudest 60 ms sit at one level, single hard peaks are rounded off) and plays every use up to 3% faster
  or slower, so repeats don't sound copied. Checked on toilet, zipper and seat belt: voice 10–11 dB above the effects, 14–15 dB above the music; speech understood 96%, 100%, 100%. Since the street and buttons lists (27 Dec) the aim is 12 dB or more: Aakarsh judges a video by the voice.
  Two lessons: a flush that starts on the word "flush" makes it "flesh" for the recogniser, so start it 0.2–0.3 s later; a creak over a short word ("and") swallows it.
- NO LINK IN FACEBOOK CAPTIONS. Facebook itself tells Page managers to put links in the first comment instead of the caption, and since September 2026 it limits more unpaid Pages to two link posts
  a month; links in comments don't count (socialmediatoday.com/news/facebook-advice-suggests-adding-links-in-comments-not-post-caption/750754/ and
  .../facebook-pages-get-charged-for-link-posts/830743/). Our Reels: 12–20 Dec without a link 83 to 16,000 plays (7 of 11 above 1,600), 21–23 Dec with the link 303, 205 and 1,084: newer and
  only three, so a hint, not proof. The 12 Reels of 24 Dec to 4 Jan were changed on 24 Dec before they went out (Metricool, `firstCommentText`). It works: the coin Reel went out on 24 Dec at 12:06
  and Metricool posted the link line as our own first comment within a minute, with a tappable link and a preview card (seen on the Reel's page).
- FACEBOOK'S AI LABEL. There is no "always on" setting (Reels, Posts and Page settings read on 24 Dec) and Metricool can't set it. The label can be switched on by hand after posting (edit the Reel,
  "Add AI label", Save); the Reels up to 24 December have it. TEST on 25 Dec: the side mirror Reel (videos3/b3_06_side_mirror_l2_ai.mp4) carries a marker inside the file (engine/ai_mark.py:
  IPTC "trainedAlgorithmicMedia" plus a signed C2PA manifest). RESULT: YES, IT WORKS. The Reel (facebook.com/reel/1668483157824116, out on 25 Dec at 12:05) shows "AI content", and
  nobody switched it on: its pop-up says the label is based on signals from the tool that changed the file. On the coin Reel, labelled by hand, the same pop-up says "Never Noticed added
  an AI label to this content". The first comment with the link was there too.
  * So every Facebook file (main videos, lists, 3D, second slot, long compilation) gets the marker with `python3 engine/ai_mark.py <video> <video>_ai.mp4` before it goes to Metricool.
    It must print "Valid" and "True". Nobody has to label anything, and the report no longer asks for it.
  * The ten Reels of 26 Dec to 4 Jan were swapped for marked copies on 25 Dec, same text, first comment and time; Metricool's own copies are byte for byte the marked files.
  * HOSTING THE MARKED COPIES: commit them to branch media in the run's own folder, next to the originals (<name>_ai.mp4), give Metricool the raw links, then check that `media` in
    getScheduledPosts points to static.metricool.com and that this copy has the same md5. Don't use a throwaway branch: a session may not delete branches (403 on 25 Dec), so fb-ai-tmp
    with the ten copies of 25 Dec is still there. It does no harm; Aakarsh can delete it on GitHub, never build on it.
  * STORAGE: branch media held 3.9 GB on 25 Dec; GitHub recommends at most 10 GB per repository and allows 100 MB per file and 2 GB per push
    (https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits). When it passes 8 GB, say so in the report and propose what to remove; delete nothing without his yes.
  * If a Reel ever goes out without the label: edit the Reel as the Page, "Add AI label", Save, in chat with Aakarsh's computer on.

## v21 — learning from other people's videos, every day (asked for by Aakarsh, 26 Dec 2026: "do deep analysis everytime and learn from these videos … and apply the improvements to our videos")
HINDI INSTAGRAM FIRST (his words, 1 Jan 2027, 23:15: "make a habit of Hindi channels … Hindi channels are priority", "this chanel is the top priority as of now"): lessons and changes to coming films come from nevernoticed.world on Instagram (account 29770850235874649), its numbers and its viewers. The other Hindi accounts come next. English numbers are only a side note: never change a film because of them alone.
HOW IT WORKS
- The daily outreach run (21:31) already finds about 200 fresh videos in our niche. It now also studies the best and the weakest of them (`engine/study.py`: pictures, movement, speech, likes, shares and
  saves per 1,000 views) and writes what it saw into engine/learnings.md. The list "FOR THE NEXT BATCH" at the top of that file has at most three points.
- THE WEEKLY BATCH AND THE THURSDAY SCOUT: read that list and the rules below before writing scripts and pictures, apply them to every new picture video they fit, and say in the approval message which ones
  each video uses (note column of tracker.csv: "v21 A B"). In the 11 Jan and 17 Jan runs compare Instagram's three-second loss and comments per 1,000 views with the videos before; few videos, so report, don't decide.
- ORDER WHEN THINGS CLASH: what Aakarsh decided, then our own numbers, then this section. It never changes voice, speed, length, the number of 3D videos, posting, or a video that is already made or scheduled.
  V17's "one change a week" stays: A and B are the 27 Dec run's change (the opening), F is for the 3 Jan run.
- A new rule needs the same thing on three different nights, or our own numbers behind it. A rule that our numbers contradict is taken out, and learnings.md says why.
- Learn how it is built, never take it: no sentences, stories, shots, characters or sounds from anybody. Their files never go into the repo.

RULES FROM THE FIRST NIGHT (26 Dec; 39 narrated TikToks read, 10 Reels measured, the best and weakest looked at picture by picture. One night: likely, not proven)
A. THE THING FILLS THE FIRST FRAME. The odd detail is the biggest and clearest thing on screen for the first two seconds. Nev takes at most about a quarter of the picture there and never covers it.
   Why: in the first two seconds of our milk jug video Nev's head is the biggest thing and the dent sits at the edge; in the first plane list the button is hidden under his hand. The two strongest Reels
   (296,000 views in 7.5 hours and 126,000 in 8) show only the thing, already happening. Our 3D zipper gets it right. Check: the first three seconds as six small pictures, sound off. Can a stranger point at the detail?
B. SAY WHAT GOES WRONG WITHOUT IT, within ten seconds. "And when it's gone, your tank is next." comes at 8.5 seconds in the Reel with 56 likes per 1,000 views (ours on Instagram: about 8). Our milk jug says what the dent does,
   never what happens without it. Only a true, everyday consequence (it leaks, it sticks, you pay more); no injuries, no "terrifying".
C. EVERY LINE CAUSES THE NEXT. Between two lines you must be able to think "but" or "so". Where only "and also" fits, cut or move the line. The 14 bigger videos (over 10,000 views) turn about 8 times, the 25 smaller ones 3 times.
   Don't sprinkle the words in: fix the order. Lists do this inside each item.
D. ONE COMPARISON FROM THE HOUSE per video: "That makes a battery." "It pushes it down like a piston." The viewer should already own the thing we compare with.
E. A SECOND QUESTION ABOUT A THIRD OF THE WAY IN, for videos over 25 seconds: "So why isn't your tank full of holes?" It opens a new gap just when the first one closes.
F. TEST, one video in the 3 Jan run: "DID YOU NOTICE?" One small thing in the picture changes or disappears halfway (a lace, a mug, the colour of a button). Nobody mentions it in the video; the caption and first comment ask:
   "Something disappeared halfway. Did you notice? 👇" It is our channel's name turned into a game, and a reason to watch twice. Hint, not proof: overgineer posted one tunnel video with two endings; the one asking "Did you see where it went?"
   had 2,817 views and 3 comments after 4 hours, the other 1,003 and none after 35. The last spoken line stays finished ("v19").
G. LEAVE THE WORN-OUT TEMPLATE. "Congratulations, you just built …" ended 8 of the 39, and twice that night two accounts posted the same script nearly word for word (airport waterfall, water curtain for trucks). YouTube limits repetitive content.
   Keep the chain of problems and fixes, end it in our own dry words.
NOT A DIFFERENCE: speed (198 against 190 words a minute) and length (71 against 67 seconds) were the same in bigger and smaller videos. So Liam's calmer pace and our 20 to 37 seconds stay.

## v22 — four to five "3 hidden things" lists a week in realistic 3D, and one video over a minute (asked for by Aakarsh, 26 Dec 2026, late evening)
HE ASKED: "As per the data and analytics, “3 things” , 3 hidden secrets type videos got maximum response yet so put 4 or 5 videos like that only in the week with the best 3D explanation, graphics, animations,
easy explanation & compelling story and compelling hooks". Half an hour earlier he had said yes to the realistic look for our 3D kit and to one 3D video of just over a minute. The rules for the week, for a list and
for the 3D are in weekly_batch_prompt.md, section V22 (A the week, B a list, C the 3D, D the report); this section holds the numbers and the reasons.

THE NUMBERS (26 Dec 2026, 23:55, our own; only THREE lists published so far, so it is a strong hint, not proof)
- Median views, lists against videos about one object: YouTube 6,541 against 1,250 · Instagram 1,747 against 322 · Facebook 1,100 against 354 · TikTok 242 against 578.
- YouTube one by one: 3 hidden things on every plane 30,489 · 3 tiny details 6,541 · the best single object, the plastic chair, 3,856 · 4 car features 1,126.
- TikTok is the exception in views, but the plane list has the longest average watch time of all our 21 TikToks there (13.0 seconds, 24% watched to the end).
- WHY THE PLANE LIST BEAT THE CAR LIST: three things with about 11 seconds each (the car list: four in 21 seconds); a place almost everybody knows and is curious about; the best thing teased as number 1; every single
  thing can be checked on the next trip. So: exactly three, time for each, a place, line 1 gives away the best one.
- Check in every run (V22 D). If the lists' median falls below the others' on YouTube and Instagram for two weeks, recommend fewer: a format wears out, and YouTube limits repetitive content.

THE REALISTIC LOOK (how to: engine/kit3d/README.md, "The realistic look")
- Aakarsh found @underground.engineer on TikTok (26 Dec): real things and places in 3D, one problem after the other, 69 videos, a median of about 62,000 views, six above a million. What we take from it is how such
  videos are built, never his cars, scenes, scripts or speed.
- Ours: scanned surfaces, ready-made models and photographed 360-degree places from Poly Haven (all CC0, public domain: https://polyhaven.com/license), our own cut-open parts, Nev in the same light, real sounds.
- What works: the thing fills the frame, a new angle about every 3 seconds, every step seen, "but" and "so" between the steps, the hidden part opened or cut, a small person (Nev) to show how big it is.
- Zipper, seat belt and toilet keep the toy-like look of the 3D TEST, so the comparison in the 11 and 17 Jan runs has three groups: realistic 3D, toy-like 3D, pictures.

ONE VIDEO OF 61 TO 75 SECONDS A WEEK (approved 26 Dec)
- TikTok's Creator Rewards programme only counts original videos of more than a minute, from accounts with 10,000 followers and 100,000 views in the last 30 days (https://support.tiktok.com/en/business-and-creator/creator-rewards-program/creator-rewards-program).
  We are not there yet; this tests whether our viewers stay that long before it matters.
- One object, one chain: a problem, a fix, the next problem that the fix causes, five or six times, and a second question a third of the way in. 150 to 180 words, about 24 pictures. Worked example: scenes/manhole.

LIST IDEAS (check every fact first, two sources each): an escalator (side brushes, yellow lines, grooves) · a backpack (whistle in the chest buckle, diamond patch, top loop) · a hotel room · a supermarket · a car key ·
your phone · a school bus or train · a shirt (script ready) · baby gear (script ready). Taken: planes (see "v24"), tiny details, car features, kitchen, soda bottles, your street (6 January), buttons that do nothing (9 January).

## v24 — one plane list every Sunday in January (approved by Aakarsh, 28 Dec 2026)
- Why: "3 hidden things on every plane" (23 Dec) has 30,589 YouTube views after five days against a usual 1,250, 78% stayed to watch, 2,220 on Instagram (our second best there). Aakarsh asked for more like it. Lists beat single things on YouTube (6,542 against 1,250, medians),
  Instagram (1,747 against 197) and Facebook (1,100 against 305), not on TikTok (242 against 630).
- What: V24 of weekly_batch_prompt.md has the dates; the scripts are in ideas_backlog.md, "THE PLANE SERIES". On screen the plane lists end on "Follow for more plane secrets" (`K.follow` in the scene): on YouTube we win about 0.6 followers per 1,000 views, others about 1.9
  (https://www.overseeros.com/blog/youtube-subscriber-conversion-rate), and a promise about the topic they just watched may do better than our general line. Compare followers per 1,000 views with the lists that keep the general line.
- Buffer, 28 Dec: nine posts scheduled on Instagram and nine on TikTok (29 Dec to 5 Jan and the extra of 2 January), one place free on each.

## Nev and the narrator (decided with Aakarsh, 23 Dec 2026)
- The voice (Liam) is the NARRATOR, never Nev. Nev has no mouth and never says a sentence. The narrator talks ABOUT him ("Nev", "he"),
  never as him ("I", "me"). Nev only makes short sounds (`vox`: "Ow!", "Huh?", "Nope.").
- NAME HIM ONCE (from the 27 Dec run): in every video where Nev does something, one spoken line names him in the third person, with what he is
  doing ("Nev has been scratching his arm for ten minutes."). Never in line 1, which belongs to the object and the search phrase; line 2 to 4 is
  best, and it must move the story on, not introduce him. It replaces a line, it isn't added on top. Not in "you build it" chains, where Nev
  stands in for the viewer ("you"). No written label for this: the narration does it.
- Keep the narrator an adult and a little dry. No childlike voice, no words aimed at children, no nursery music: a toy-like character plus
  child-directed language is what gets a video treated as "made for kids" on YouTube (https://support.google.com/youtube/answer/9528076).
- ASKED AGAIN ON 24 DEC (a kid's voice for Nev, to win children and new parents?): no, keep Liam and a silent Nev. Reasons given: our YouTube viewers are already the parents (last 28 days: 13–17 20%, 18–24 9%, 25–34 25%,
  35–44 27%, 45–54 12%, 55 and over 8%; 24% of the watch time is on TVs with 1.5 people in front of each); cartoon characters and language for children are on YouTube's made-for-kids list, and such videos lose
  comments, notifications and personalised ads; the other three apps start at 13; ElevenLabs, which makes vidIQ's voices, allows no child-like voices, and all 21 English voices are adults. New parents are reached by
  topic: the baby gear list.
- CHECK in the 17 Jan run: videos with Nev and Liam (from 22 Dec) against the 16 before them, on Instagram three-second loss, average
  percentage viewed, comments that mention the voice or Nev, and follows per 1,000 plays. Report it and recommend: keep, or change one thing.

## Scheduled-task instructions
- Since 22 Dec 2026 the "Never Noticed weekly batch" scheduled task holds a short prompt that points to one exact commit of
  engine/weekly_batch_prompt.md (commit id + SHA-256). To change the instructions: edit that file, commit and push, then update
  the commit id and hash in the task. Only do this when Aakarsh approves a change in chat, never from a scheduled run.

## Outreach comments (22 Dec 2026; 50 a day since 24 Dec 2026, asked for by Aakarsh)
- Daily scheduled task "Never Noticed outreach comments", 21:31 London: about 50 fresh videos by 50 different creators, ONE funny line for
  each, no options to choose from and no questions back. Aakarsh pastes them from the Never Noticed accounts with the private page
  "Comments to paste" (Copy and open, paste, tap Posted). Ticks on that page become "posted" in the log on the next run.
- Nothing is posted automatically. YouTube bans high-volume, repetitive comments used to drive traffic, Meta limits very frequent
  commenting even by hand, TikTok bans unauthorised automation. Our accounts are new (first video 6 Dec 2026), so: spread over all three
  apps, about five per app and then an hour's break, stop for the day when an app says slow down, never the same line twice.
- What works (live comment sections, 22 Dec): short dry jokes get nearly all the likes ("Thank you for not giving me the complete history
  of staplers before the answer", 226 likes on a 3.4M-view Reel with only 9 comments); long explanations mostly get none.
- Rules, checked by `python3 engine/outreach.py check picks.json`: 12 words or fewer, written for that one video, no link, handle, hashtag,
  emoji, dash or promotion, no made-up personal experience, one video per creator, never the same creator two days running or more than
  twice in 7 days. `save` appends the batch to engine/outreach_log.csv and writes the page's today.json; `posted` turns ticks into "posted".
- Review on Tue 5 Jan 2027: followers and profile visits before and after; recommend keep, change the number, or stop.
- Since 26 Dec 2026 the same run also studies the videos it finds and writes engine/learnings.md: see "v21".

## 27 Dec 2026 run (3 and 5-10 January, compilation 30 December)
- Made with instructions commit 69522b3 (the version the task points to), so the plane and buttons lists are picture videos, not the realistic 3D of "v22".
- VO_TEMPO 1.0 for Liam in this batch. Pace: planes 151, breath 152, floor story 157, buttons 141 words a minute (pauses).
- STORY PILOT cost 356 credits: voice 14, reference picture of Bo 12 (img/bo_ref.jpg), clips 330. The start frame was built from our own pictures (prep6*.py).
- New files: specs6.py, prep6.py, prep6b.py, prep6c.py, captions_2027_01_03.py. The GitHub push was refused in this run; the files went to Aakarsh as a zip.
- Tracker reading of 27 Dec: Facebook figures of older rows are left as they were, because today's report counts plays differently (lower).
- 27 Dec, after Aakarsh's yes: everything scheduled. YouTube: compilation oCTnAMksF60 (30 Dec 17:00), planes I4XQujkH8Ig (3 Jan, 3D), zipper FgPFACbpRb0 (5), street VAiVwdHpK2g (6, 3D), floor AHVoyT_ej3Q (7), toilet tCVsb1eQNkI (8), buttons OD08v4nKLzc (9, 3D), seat belt WCB4uWgM44Q (10); traffic lights XQbruANVEEs moved to 11 Jan. Files went straight to vidIQ (localFile) and Buffer (upload_asset file); Metricool took Buffer's asset link.
- Buffer queue: planes and zipper are scheduled on both channels. Waiting as dated drafts for the QUEUE MOVER: street 6 Jan, floor 7, toilet 8, buttons 9, seat belt 10, traffic lights 11 (Instagram and TikTok each).
- Link page: replaced on 31 Dec 2026, see "Link page" above.
- SWAPPED on all four platforms on 27 Dec, 13:50, after his yes: the plane list (3 January) and the buttons list (9 January) in realistic 3D instead of the picture versions, and the street list in realistic 3D on 6 January instead of the breath
  video. The ids above are the new ones; everything else is in ideas_backlog.md, "SWAPS DONE". Old private YouTube copies, never publish: K3LfbDCjcJg (planes), gSkk9P4uJlo (buttons).
- The breath video has a new file since 30 Dec: videos_3d/breath.mp4 for Wed 13 January ("v27", end). The picture version Dw3wG3totHc and the files in videos_2027-01-12 are never published.

## v25: follow line, covers, TikTok test, Facebook through vidIQ, dubbing (28 Dec 2026, asked for by Aakarsh in the evening)
- WHY. 23 videos, 150,008 views, 83 followers: about 0.6 followers per 1,000 views, against 1.9 that a benchmark of small channels gives. The plane list alone had 34,600 of the views. So: say what the next video brings, make
  the profile look like one series, and don't spend time where nothing grows.
- FOLLOW LINE. 3D: `K.follow='FOLLOW FOR MORE PLANE SECRETS'`. Pictures: `follow="FOLLOW FOR MORE HIDDEN THINGS"` in the spec; build_q.py puts it on the value card, engine.py makes lines over 850 px a little smaller.
- COVERS ON YOUTUBE. Since August 2026 YouTube takes own covers for Shorts on the desktop (9:16, up to 2160 x 3840). Tested on 28 Dec with an old private copy: Windsor's youtube_update_video_thumbnail (free, 50 of the daily
  10,000 quota units each) sets it, also on a private or scheduled Short, and the channel's list shows it after a few seconds. Before that the list showed whatever frame YouTube had picked. The pictures live in covers/yt/.
  Set on 28 Dec: 4J5MQO1SrQ4, 6r3mPRvng14, Q-TgR4PFrYc, 8MpQHNePA1Q (the four lists that are out). A cover does nothing in the Shorts feed; it counts on the channel page, in search and in suggestions.
- COVERS ELSEWHERE. Instagram and TikTok take a frame of the video (thumbnailOffset, milliseconds), Metricool videoCoverMilliseconds or videoThumbnailUrl. A Reel sent through vidIQ gets the frame Facebook picks.
- LISTS IN 3D had no title and so no cover. planes, noises, street and buttons got title and follow line afterwards with engine/kit3d/cover.py (28 Dec; whether they replace the scheduled files stands in ideas_backlog.md, "SWAPS").
- PINS. Instagram and TikTok can only be pinned in the phone apps; Facebook's Reels tab has the three best pinned; YouTube has no pins for Shorts.
- LONG VIDEO. The first compilation (30 Dec) was scheduled with a random frame as its picture; engine/thumb_long.py makes a real one ("WHY THE HOLE?": chair, padlock, sneaker).
- TIKTOK. 23 videos, 10,650 views, best 814 (tape measure), median about 580; 82% of the viewers are in the UK, 85% women. The account is from June 2025; 15 old football and anime clips are on "Only me".
- FACEBOOK. Metricool's free plan publishes 20 posts a calendar month; drafts and waiting posts don't count, but number 21 doesn't go out (https://help.metricool.com/main-differences-between-free-and-paid-plans-bl0v9).
  vidIQ has no monthly limit that we could find; Facebook itself allows 30 Reels a day through apps. His Page (689235077607582) is connected to vidIQ since 28 Dec.
- DUBBING. "Automatic dubbing" is on. Uploads since 24 Dec have English plus 20 languages, with translated titles and descriptions; the ones before have only English, because the switch came later. The side mirror Short got about
  4% of its views from dubs (Russian 26, Polish 15, Hindi, Italian and Japanese 5 each). The video language of all 61 Shorts and the compilation is set to English (United States) since 28 Dec. Never re-upload a video for this.

## v26: Liam's last recordings, and the voice after him (approved by Aakarsh, 29 Dec 2026)
- WHY. ElevenLabs says all its default voices expire on 31 December 2026 and suggests a "similar" one for each (for Liam: Lawrence, ktkP7Nsj67dw2zcplQYt; similar, not the same):
  https://elevenlabs.io/docs/help-center/product/voices/my-voices/what-are-default-voices . 12 of vidIQ's 13 English male voices are such default voices. What vidIQ does on that day it hasn't said. So everything that was ready was
  recorded on 29 December, two days before.
- RECORDED (168 vidIQ credits: 12 calls of 14). vidIQ charges 14 credits for every started 1,000 characters of ONE call, tags included, so the empty rest of each call was filled: three more lists, four British lines, 17 linking lines.
  | name | lines | seconds | words a minute | for |
  |---|---|---|---|---|
  | phone (new list) | 9 | 44 | 163 | Tue 12 Jan |
  | baby_gear, and baby_gear_uk for TikTok | 9 | 40 | 145 | Thu 14 Jan |
  | shirt | 10 | 43 | 148 | Sat 16 Jan |
  | outside_plane | 11 | 54 | 138 | Sun 17 Jan |
  | prices99 | 9 | 35 | 133 (a price counts as one word; shorten two pauses if a check says LOOK) | Mon 18 Jan |
  | car_key (new list) | 9 | 46 | 150 | Tue 19 Jan |
  | toothpaste | 9 | 37 | 143 | Wed 20 Jan |
  | escalator (new list) | 8 | 42 | 143 | Thu 21 Jan |
  | can_tab | 11 | 38 | 146 | Fri 22 Jan |
  | snack | 10 | 50 | 139 | Sun 24 Jan |
  | keys | 9 | 35 | 142 | Mon 25 Jan |
  | backpack | 8 | 34 | 152 | second slot |
  | uk_plug | 9 | 39 | 153 | second slot, TikTok |
  | scary_plane | 10 | 53 | 135 | Sun 31 Jan |
  | airport | 10 | 53 | 143 | February, if he says so |
  Checked: every sentence understood by the speech recognition (94 to 100% of the words; the rest are numbers written another way), 8 to 23 pauses, 14 to 21% silence, the voice moves over 15 to 18 semitones, and the same speaker as in the
  finished videos. All facts were read again in their sources first; where a script said more than its source, the words are now more careful.
- IS IT STILL HIM? `engine/same_voice.py` compares a recording with the seat, noises, planes and street videos. Measured on 29 December: his 24 folders .971 to .993, Liam straight from ElevenLabs .972, eight other vidIQ voices .62 to .75,
  the old Kokoro voice .69 to .75. .93 and more = the same voice. A sample of two seconds is too short (.83).
- CANDIDATE SINCE 29 DECEMBER, 19:15 (Aakarsh asked which voice will be the most popular after the 31st): "Mark - Natural Conversations", ElevenLabs voice UgBBYS2sOqTuMpoF3BR0, a library voice, not one of the retired ones, not in vidIQ's list. Of
  ElevenLabs' English male library voices he is the one added most often and the second most used of the last year. He read four lines of the phone list next to Liam (Eleven v4, same tags): median pitch 146 against 145 Hz, voice moves 18.5 against 18.1
  semitones, 177 against 165 words a minute, same_voice.py .919 (the closest of all voices tried; Adam .832). Adam is the most famous one left (ElevenLabs names Brian, Liam, Adam, Jessica, Matilda and Sarah as its most popular voices online; all but Adam
  retire), but deep and serious, and viewers know him from countless AI videos. Aakarsh has the three readings; NOTHING IS CHOSEN UNTIL HE SAYS YES. Using Mark needs his ElevenLabs Starter plan (free audio has no commercial licence).
- OUR OWN VOICE: NOT CHOSEN YET. Told Aakarsh on 29 December: ElevenLabs Starter ($1 for the first month until 12 January, then $6 a month, commercial use allowed) is enough for one video a day; Creator ($22) from February for two. Then three
  voices are designed for this channel only (never a copy of a real or library voice), read the same script, and he picks one by ear. Write here: its name, its id, the folder of its first recording, how to call it, and the date of his yes.
- SCHEDULED ON 29 DECEMBER, 17:47 to 18:01, after his yes. New files with title, follow line and cover on all four platforms (Instagram and TikTok keep their old post ids, only the file inside is new; Metricool keeps the uuid, the number changes):
  | video | date | YouTube (vidIQ post) | Instagram / TikTok in Buffer | cover at ms | Facebook |
  |---|---|---|---|---|---|
  | fingers | 2 Jan 15:00 | r_rdE0vx41Q (d9dc935c-d353-4be3-b712-1dca940c49e3) | 6b2845afe5e3a1422b297655 / 6b2845b0e5e3a1422b29765f, 18:00 | 1600 | Metricool 3800697801388016644, 12:00 |
  | noises | 2 Jan 20:00 | _D2bD7Diujw (4899c7b6-a600-407b-9b70-61927a9674e7) | 6b32a7b6308dc3a0c6376d5f / 6b32a7b69efd29bb472c230d, 12:00 | 4300 | Metricool 5887539120969433471, 18:00 |
  | planes | 3 Jan 15:00 | N_iXHoS1tFI (25b42ea2-8089-46e1-b216-9ec2dcfac030) | 6b30f7917b4f623d9264d184 / 6b30f791cd21efd262869853, 18:00 | 1600 | Metricool -1632609605196624287, 12:00 |
  | street | 6 Jan 15:00 | EFflc1p0Otk (d5a5e7a6-ef76-428f-aad6-b115fadcf6b7) | 6b30f814e1a66c0620b96606 / 6b30f815099bea9d03fc10dd, dated drafts | 2300 | Metricool -3196596683063408748, 12:00 |
  | buttons | 9 Jan 15:00 | Z8OySdYHxMo (52f0ca42-0da9-4328-9757-a811dd3497dc) | 6b30f8187ef1858d8510bb1e / 6b30f818099bea9d03fc18eb, dated drafts | 1200 | Metricool 8761866910309895348, 12:00 |
  | seat (new) | 10 Jan 20:00 | e_FTvJQiQHw (6d8be4b8-c012-4a03-8fa1-f53acec362a8) | 6b33f4a62a68e87cc67232e2 / 6b33f4a6ee76f8b08e1156e7, 12:00 | 5300 | vidIQ d1002b39-d2dd-4026-aec8-7144679208d3, 18:00 |
  Other dated drafts for the QUEUE MOVER (Instagram / TikTok): 7 Jan floor 6b30f816d0309689437a3f4e / 6b30f816e1a66c0620b96609; 8 Jan toilet 6b30f8167b4f623d9264fabf / 6b30f817bdeb193644ac8985; 10 Jan seat belt 6b30f819e1a66c0620b9666b /
  6b30f819e1a66c0620b9666c; 11 Jan traffic lights 6b2845b0f2c012c1b780e4ea / 6b2845b0f2c012c1b780e4ec.
- 31 DECEMBER, FACEBOOK 12:00: the ball drop Reel goes through vidIQ (post c4c919fa-6648-4456-ada4-43c0d03d49ef), the first one of ours; its Metricool post is a draft (uuid 6234888352116983325), keep it as a draft. That makes 20 posts in
  Metricool in December. After it is out: is it a Reel, on time, with sound, and does the AI label show? Write the answer here.
  ANSWER (31 Dec, looked at 14:06): the ball drop was taken off that night, so the first Reel of ours through vidIQ is the suitcase film (post b5af16d8-41ac-4da8-b91a-296fb4d357de): a real Reel, on time at 12:00, text right, with Facebook's "AI content" label. The sound was not checked by ear.
- COVERS. 14 older Shorts have one now (windscreen, cabin lights, chair, Converse, towel, screws, padlock, rivets, plane window, F and J keys, coin, side mirror, pencil, tape measure), and the long video of 30 December on YouTube and Facebook. Looked at
  as a visitor on 29 December: the Shorts page shows our covers for all 18 public Shorts that have one. The page takes them from i.ytimg.com/vi/<id>/sardefault.jpg; oar1, oar2 and oardefault still hold the frame YouTube picked, so don't judge by those.
  Not covered yet, suggest it once: goosebumps E6lCvuCWX7M, the five flat ones of 6 to 10 December, and the scheduled singles (milk jug, ball drop, sink, zipper, floor, toilet, seat belt, traffic lights).
- WINDSOR'S FREE PLAN ALLOWS TEN YOUTUBE CHANGES A DAY (covers, playlists and comment replies together, counted from midnight in California = 08:00 London); the eleventh is refused. A cover given with the vidIQ draft (vidiq_upload_image is free, then
  thumbnailImageId) doesn't count, but on 31 December YouTube had not taken it over (see "COVERS ON YOUTUBE" in decisions.md): look, and set it again. vidiq_update_video_thumbnail costs 5 credits.
- PLAYLISTS, still open on 29 December (ten changes were used up): V26 I in weekly_batch_prompt.md has the list. The complete list since 30 December, with the traffic lights and the breath video, is at the end of "v27": use that one. The copies replaced on 24 and 27 December are already out.
- CREDITS on 29 December in the evening: 252, plus the 100 a day; no voice to pay in the 3 Jan run.

## Old YouTube copies (private, replaced by a better file: never publish, never count)
- Up to 24 Dec: the list in weekly_batch_prompt.md, step 1. 27 Dec: K3LfbDCjcJg (plane list as a picture video), gSkk9P4uJlo (buttons list as a picture video).
- 29 Dec, replaced by files with a title and a cover: H33gYx0OPCQ (fingers), zEV3FFp9UIQ (noises), I4XQujkH8Ig (planes), VAiVwdHpK2g (street), OD08v4nKLzc (buttons).
- 30 Dec, picture versions replaced by 3D remakes: XQbruANVEEs (traffic lights, its publish time is off), Dw3wG3totHc (breath, never had one again).

## v27: more movement, fewer steady pictures (asked for by Aakarsh on 29 Dec 2026, 22:45, "starting from 11 january when the limit refills")
STATUS: approved on 29 Dec, 23:09 ("Yes" to the three rules, the two remakes and the swap of the traffic lights video on all four platforms). The rules are weekly_batch_prompt.md V27.
- Measured with `python3 engine/motion.py <video>` (own movement: at least 4% of the picture moves by itself once the camera move is taken out):
  picture videos 20 to 54% of the time (goosebumps 23, milk jug 34, ball drop 27, soda list 24, fingers 20, traffic lights 33, sink 23, breath 54), longest still stretch up to 7.8 s;
  our 3D 87 to 99%, longest still stretch 0.2 to 1.2 s; the floor story, made only of AI video, 46% and 3.4 s, because there one figure moves in a room that stands still.
- What each is good at: 3D shows how a thing works and moves in every frame, no credits. AI video looks better for figures, rooms, weather, animals and crowds, but guesses at mechanisms (in the picture version of the plane list the engine's spiral wandered about instead of turning on its centre).
- Cost of AI video: MiniMax H3 768p 30 credits for 5 s, 24 for 4 s (2k: 110 for 5 s). A 45-second reel made only of it: 9 clips, 270 credits before retakes. All 13 reels a week: about 3,500 a week or 15,000 a month; we get 6,000 on the 11th plus about 3,000 in daily gifts.
- PLAN: (1) nothing with a posting date from 11 January on uses a still picture with a moving camera; lists and explanations are 3D. (2) Two AI video clips in every reel for what 3D does badly, the opening first. (3) One reel a week made only of AI video, the Saturday story of 61 to 75 seconds, about 14 clips. (4) At most about 1,700 credits a week: story 420, clips 720, retakes 285, voice up to 250, reading 95; if the daily gifts stop, the clips in the lists go first. (5) Every finished video passes motion.py.
- The only two picture videos with a date from 11 January on, traffic lights and breath, are made again in 3D (30 Dec, both finished, no credits): the state stands at the end of this section.
- RECOVERED on 29 Dec: Liam's lines of the seven videos whose sources were lost (goosebumps, milk jug, ball drop, soda list, fingers, traffic lights, sink) were still in vidIQ's job list (vidiq_jobs_list, free). They are in engine/vo/ep24_goosebumps to ep30_sink_overflow, with lines.txt. same_voice.py: his voice.
- NEW IN THE KIT (30 Dec): AI video clips as shots between the 3D (kit3d/README.md, "AI video between the 3D shots"), `make3d.py frame` for a clip's start picture, labels at a place in the picture.
- AI VIDEO AND 3D IN ONE FILM (Aakarsh, 29 Dec, 23:41: "you are going to integrate AI video and 3D both in compelling way, right?" Answer: yes). AI video = the moment one would film in real life (opening, weather, crowd, animal); 3D = why it works. They must look like one world: same Nev and clothes, same light, same
  colours, same weather, the movement goes on over the cut, and the cut itself is hidden in something that passes the camera. How: kit3d/README.md, "ONE WORLD, NOT TWO" and "HIDE THE CUT"; model: scenes/breath.js, 0 to 3 s.
- TRAFFIC LIGHTS, Mon 11 January, DONE and SWAPPED on all four platforms (30 Dec, 00:48): videos_3d/traffic_lights.mp4, 47.9 s, 147 words a minute, 20 shots, moves 99% (picture version 33%), longest still 0.2 s, all 3D. Cover covers/yt/traffic_lights.jpg (Instagram and TikTok: second 2.7).
  YouTube 2YRmJNqQzRo (15:00, vidIQ post b1846ca2-ecb4-47d1-ad92-94f80bc8d01a) · Facebook Metricool uuid -8379647358995906449 (12:00, copy with the AI mark, cover picture) · Instagram 6b2845b0f2c012c1b780e4ea and TikTok 6b2845b0f2c012c1b780e4ec (18:00, dated drafts for the QUEUE MOVER, same ids as before). Texts unchanged.
  Playlist: XQbruANVEEs is still in Made That Way (PLJdGLH70XmUg); it has to come out and 2YRmJNqQzRo go in (Windsor, ten YouTube changes a day; see "Playlists to sort" below).
- BREATH, Wed 13 January, FILE DONE, to be uploaded and scheduled by the 3 Jan run after his yes: videos_3d/breath.mp4, 36.6 s, 148 words a minute, 12 shots, moves 100%, opens with 2.5 s of AI video (engine/clips/br_cloud.mp4, already paid) that turns into the 3D inside a cloud. One file for all four platforms (Facebook gets its
  ai_mark.py copy). Cover covers/yt/breath.jpg (Instagram and TikTok: second 1.3). Title, texts and tags: captions_2027_01_03.py, "ep32_breath"; only the "Tomorrow" line changes: "Tomorrow: 3 hidden things on baby gear" if the list of 14 January is ready. Playlist Made That Way.
- Playlists to sort (30 Dec; fourteen changes, at most ten a day; this list replaces the one in "v26"): INTO Made That Way PLJdGLH70XmUg: r_rdE0vx41Q, 2YRmJNqQzRo. INTO Hidden In… PLYgh5gsVve74: _D2bD7Diujw, N_iXHoS1tFI, EFflc1p0Otk, e_FTvJQiQHw. INTO Tricked by Design PLPjA40DZ3Vm4: Z8OySdYHxMo. OUT OF Made That Way: H33gYx0OPCQ, XQbruANVEEs, Dw3wG3totHc.
  OUT OF Hidden In…: zEV3FFp9UIQ, I4XQujkH8Ig, VAiVwdHpK2g. OUT OF Tricked by Design: OD08v4nKLzc. (The private old copies don't show to viewers, so the seven INTO come first.) Read the playlists first: what is already right is skipped.

## v28 (30 Dec 2026): JOURNEY REELS, in Hindi, without Nev (sample: kit3d/scenes/suitcase_hi.js)
- What Aakarsh asked (30 Dec, 19:24 to 19:35): reels "all end to end" like the Instagram channel kkexplains2026, because they are "informative, well explained, insightful, decent story, adding value"; in Hindi; a similar voice and similar effects; "Forget Nev character as of now". This is a FORMAT to learn from: never their figures, films, scripts or
  voice. The weekly batch, its lists and everything already scheduled stay as they are (with Nev) until he says otherwise. Nothing in this format is posted before his yes; which page the Hindi reels go to is his choice (our viewers are mostly in the US and UK).
- What makes that format work (three of their reels watched on 30 Dec, notes only): 65 to 126 s. One ordinary person with an ordinary thing, then ONE thing is followed on its whole hidden way, every step has a name and a place; the camera flies through walls, floors and machines; no list, no countdown. A counter in a corner (km/h, number of people), small dark
  labels with a thin line, see-through cases, glowing lines. The last picture is the first again. Voice: a calm Hindi man, short plain sentences with the everyday English words left in, hardly a pause. Captions: English, small, low, the spoken word orange.
- OUR RECIPE: (1) 12 to 14 lines, about 200 Hindi words, 165 to 175 a minute, one step of the way per line; the question in the first four seconds; the last line is something the viewer can do. (2) Facts first, each with a source in the .json; what is only true at some places is said so ("at some airports"). (3) One place of its own per line, never the same room twice in a
  row; the thing we follow has ONE strong colour nobody else has (yellow case). (4) One surprise that ties the person to the hidden world (he queues for coffee, his case races along under his feet). (5) One number that is SHOWN (1,000 cases, five turn red). (6) The follow box comes by itself over the last line, the narrator doesn't say it.
- Work and cost of the sample: 75 s, 13 lines, 19 shots, 10 places. vidIQ credits: 28 (two recordings, the second because "late or lost" was not exact: the 4.9 per 1,000 of SITA also counts damaged bags). Read the source's definition BEFORE recording.
- Narrator: Raju in vidIQ (zT03pEAEi0VHKciJODfn, native Hindi, may be used in posted videos), then a touch deeper with Praat (155 to 139 Hz; the pauses inside a line at most .27 s). A deeper one like in those reels (about 105 Hz) exists only in ElevenLabs' library and needs a paid plan for posted videos.
- THE SAMPLE IS FINISHED (30 Dec, 21:54) and was sent to Aakarsh; NOT posted, not scheduled: videos_3d/suitcase_hi.mp4 (75.0 s, 166 Hindi words a minute, 20 pauses, 19 shots, moves 98% of the time, 94% of the speech understood with music and effects on, voice 14 dB over the effects), cover covers/yt/suitcase_hi.jpg (second 21.72). The name in the picture is
  @nevernoticed.daily; if these reels get a page of their own, set K.handle and render again. (Since 1 January 2027: English @thereitgoes.daily, Hindi @nevernoticed.world, see decisions.md, USER NAMES.) AI label and `containsSyntheticMedia` as for every other film.
- Playlists (30 Dec, 20:51): the seven INTO of the list in "v27" are done. Still to do, with ten YouTube changes a day: the seven OUT OF.
- DECIDED (Aakarsh, 30 Dec, 22:41): "Perfect, we'll continue with these kind of videos from now on", for viewers in India first and Indians abroad second. STILL OPEN until he says yes: a page of its own, and a changed weekly batch. Until then the batch instructions and everything scheduled stay as they are.
- What was found out for that decision (30 Dec, 23:00):
  - Page: recommended is a new one on Instagram, YouTube and Facebook; not TikTok, which can't be opened in India. Never Noticed stays English: its YouTube viewers are 49% US and 10% India, and a thousand Shorts views pay about $0.33 in the US and $0.008 in India (AIR Media-Tech, Nov 2026). Name idea: "Never Noticed Hindi"; the handle nevernoticed.hindi looked free on Instagram and YouTube.
  - kkexplains2026 posted its first film of this kind on 28 Dec; seven in three days (four, two, one), 22 million plays, 86,000 followers. Everyday things every Indian uses did far better (video call 19M, the stop chain of a train 1.1M, water in trains 0.8M in half a day) than building sites (71K to 84K, one tunnel 0.8M). Choose OUR OWN everyday things, never the same subjects.
  - Work per film: the sample took about 200 steps, a good third of it one-time (people, plane, Hindi voice and captions). Expect about 120 for the next one, plus an hour of rendering. Narration: 14 credits per 1,000 characters, so keep the script under 1,000.
  - Posting to a second page: the vidIQ plan with one channel takes ONE account per platform. A second, free vidIQ account can post to one YouTube channel (3 videos a day), one Instagram and one Facebook Page for 0 credits. Buffer's free plan has three places (all taken; its YouTube place is no longer used) and can't post Shorts by itself.
  - If all new videos are films like this one, no AI video clips are needed and the 6,000 credits of vidIQ Max are far too many: say so in the report of 3 January (renewal 11 January).
- WINDSOR, tell Aakarsh in the report of 3 January: his account is on the free start period. After its first 30 days (about mid-January) the free plan keeps ONE account only. Then the comment replies on the other platforms, and covers and playlists on YouTube, stop unless another way is ready.

## v29 (31 Dec 2026): JOURNEY FILMS replace everything else; two languages; how not to look mass-produced
What Aakarsh decided and what is still open stands in engine/decisions.md (only his main chat changes it). How a day runs: engine/journey_daily_prompt.md (one film a day since 31 Dec; first run 1 Jan). How films are built: v28 above and kit3d/README.md.
- WHY (his words, 31 Dec, 00:39): "I'm not planning to continue never noticed current videos as we haven;t got good response from them yet so planning to replace them with these current kind of videos." The numbers agree: about 30 videos brought 64,451 views on YouTube (47% of them from ONE plane list), 81,510 plays on
  Facebook, 20,553 views on Instagram and 11,860 on TikTok, but only about 93 followers in all. Planes and travel were the exception.
- WHAT THE PLATFORMS SAY (read 31 Dec 2026)
  - YouTube, spam (https://support.google.com/youtube/answer/2801973?hl=en): AI used to turn out many similar videos is spam; its example is a channel with the same background music and similar AI pictures in many videos, each reading out an AI script. Monetisation (https://support.google.com/youtube/answer/1311392?hl=en): a similar pattern
    is allowed, but the CONTENT of every video must really differ; not allowed: interchangeable videos, the same storyline again and again, AI videos from a generic template without a view of their own. Reviewers may look at the main theme, the most viewed and the newest videos. A closed channel may cost him all his others (https://support.google.com/youtube/answer/2802168?hl=en).
  - Posting every day is no problem and no bonus: YouTube found no link between the gap between uploads and the growth of views (https://support.google.com/youtube/answer/141805?hl=en). vidIQ's study: channels with 12 or more uploads a month grew fastest, no drop for frequent ones (https://vidiq.com/blog/post/How-Often-Post-on-Youtube/).
  - The same film in two languages: fine on Facebook (own Pages), on YouTube a new voice and translated titles make it a new video (https://air.io/en/channel-protection/dubbed-and-translated-channels-when-youtube-calls-them-reused-content; a few creators had to appeal). Instagram recommends only the original of identical Reels
    (https://creators.instagram.com/blog/recommendations-and-originality): compare the two accounts after the first week. Every channel needs its own followers and views to earn; one AdSense account can serve both channels.
  - TikTok pays for views in the UK, not in India, and can't be opened there: English only. AdSense can't change its country: set it up after his move to India in February.
- SO NO FILM IS LIKE ONE OF THE FIVE BEFORE IT in: story form, person, colours and light, music, first picture and sentence, last line (journey_daily_prompt.md, 2). What stays: the 3D look, the narrator, small captions with the orange word, dark labels, the follow box: that is our face, not a template story.
  A change of the look itself (captions, opening, camera style, colours) is for the viewers, not a protection: suggest one only when the average share watched falls three weeks in a row, and make it only after his yes (decisions.md, TEMPLATE; no fixed rhythm of 25 films any more).
- MUSIC: engine/scores.py has seven styles of our own (tabla, mallets, strings, keys, ticks, bounce, pulse), all calculated, with key, tempo and seed. Before 31 Dec every video had the same drums and arpeggio: exactly what YouTube names.
- THIS WEEK (one change a week, from the numbers of the Monday run): nothing yet; the first numbers come on Monday 4 January.
- TWO LANGUAGES: kit3d/README.md, "Two languages over one picture". New films draw the picture once (about an hour) and each language's words on top (5 minutes). Tested on 31 Dec.
- THE ENGLISH SUITCASE FILM (suitcase_en) is read by Liam, recorded on 31 Dec at 00:49, his last day; engine/same_voice.py said 0.956, the same voice. From the next film on another narrator is needed (decisions.md).
- SIZE: a film in two languages adds about 120 MB to the repository (4 GB on 31 Dec). Tell him at 8 GB; then finished films could go into GitHub releases instead.

### Before YouTube looks at us (31 Dec 2026, 03:00; Aakarsh asked how to make sure that the channel is never punished)
There is no guarantee: in November 2026 many AI and faceless channels reported that they had lost their income, some of them with scripts of their own (https://www.revid.ai/youtube-ai-monetization-policy, https://thehansindia.com/tech/youtube-demonetises-ai-content-creators-raise-concerns-over-new-rules-1155721). These eight points lower the risk; they hold for every film.
1. COMPARE WITH THE LAST 30 FILMS, not only with the week. YouTube judges the channel, above all the most viewed and the newest videos (https://support.google.com/youtube/answer/1311392?hl=en). Among the last 30 lines of "Films made": a story form at most 5 times, a music style at most 5 times and never with the same tempo and key again, a figure at most twice,
   the same main place (station, kitchen, street …) at most 4 times, airport and plane at most 12 times (decisions.md, AIRPORT AND FLIGHT). A question as the first sentence is the rule since 1 January 2027 (decisions.md, FIRST THREE SECONDS): among the 30 never more than 8 with the same question word. THE SWAP TEST: could five films in a row swap their titles and nobody would notice? Then change one of them before it is made.
2. TITLES, COVERS AND DESCRIPTIONS ARE READ TOO. No title pattern twice in a row ("Where does your … go?" at most 3 times in 30). The lettering of the covers stays, the picture and its colours are different every time.
3. SAY WHO MADE IT AND FROM WHAT. The YouTube description gets, after the question, two short lines: "Sources: <two to four names>" and "Written and built in 3D for There It Goes. The narrator is an AI voice." (the English channel's name since 1 January 2027; on the Hindi accounts the same two lines, in English too, with "Never Noticed": ALL written text is English since 31 Dec, 03:41; only the narrator speaks Hindi). Only what is true. Model: "posts" in suitcase_en.json.
4. A THOUGHT OF ITS OWN IN EVERY FILM: YouTube refuses AI videos without the creator's own insight or view. Best is his own sentence (decisions.md, HIS OWN PART); at least one line must say something the sources don't: a comparison, a judgement, what it means for the viewer. Since 31 Dec, 15:37 the films go out without his yes to each one: so the subjects he picks, his sentences and his look at the films he is sent are the places where his own hand shows. Never drop them.
5. NOTHING THAT BRINGS A STRIKE: only our own pictures, sounds and music, licensed voices, no clips of others, the AI label always on (it costs neither reach nor money), no bought or swapped followers, no AI "expert" for health, money, law or politics. Many similar comments to pull viewers over are spam as well (https://support.google.com/youtube/answer/2801973?hl=en):
   for the review of the outreach list on 5 January: at most about five of them a day on YouTube.
6. KEEP THE PROOF. Scripts, sources, scenes, voices and their dates are in this repository: never delete them. They are what an appeal has to show: a new unlisted video under 5 minutes, the channel's address in the first 30 seconds, how the films are made (https://support.google.com/youtube/answer/9564590?hl=en). When ten films are out, suggest one film "how we make these films": good for viewers and ready for an appeal.
7. BEFORE HE APPLIES (only with his yes): look at the channel like a reviewer: theme, the ten most viewed, the newest 30, titles, covers, descriptions, About. Take weak old look-alike object videos private in good time, a few a day; never while a review is running. Apply when the newest 30 are journey films. Refused: if YouTube is right, repair it and apply again after 30 days; if it is wrong,
   appeal within 21 days and delete nothing before; after a lost appeal 90 days. THE BAR from 1 February 2027 for new channels: 20 million Shorts views in 90 days or 8,000 watch hours in a year (views in the Shorts feed don't count for the hours); a share of the Shorts ads needs 10 million in 90 days (revid.ai page above; https://air.io/en/youtube-hacks/reused-content-monetization-rejected). So there is time.
8. TWO CHANNELS OF ONE OWNER HANG TOGETHER (https://air.io/en/channel-protection/suspended-due-to-a-related-channel-why-one-youtube-suspension-takes-down-your-other-channels, https://support.google.com/youtube/answer/1727191?hl=en): strikes or a suspension of one can cost the other its money. So the same care for both; never apply with one while the other is suspended; apply with one first and learn from it.
   The Hindi film is a new video for YouTube (own voice, title, description) and Instagram doesn't treat a new voice-over as a copy (https://creators.instagram.com/blog/recommendations-and-originality), but some one-person channels had to appeal: the Hindi channel's description names the English one.

### Films made (every run adds a line and looks here before it chooses the next film)
"Goes out" = the day, the same for both languages; empty = finished but not scheduled yet; "waits for his answer" = section 5 of the daily instructions wasn't fulfilled.
IS IT PUBLIC ON YOUTUBE? Free ways, found on 2 Jan 2027 (vidIQ's post list shows only the upload, not whether YouTube's own timer fired): ENGLISH channel: Windsor get_data, connector youtube, account 214543, fields video_title, videourl, privacy_status, published_at (one call lists every video). HINDI channel: WebFetch of https://www.youtube.com/oembed?url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3D<id>&format=json answers with the title only when the video is public (the watch page itself is refused to the fetch tool). vidiq_user_videos and vidiq_get_videos_by_ids cost 5 credits each: not for this. Both fog films were public on 1 January, seen this way.
| Made | Goes out | Film | Story form | Person | Look | Music | First line | Last line |
|---|---|---|---|---|---|---|---|---|
| 30 Dec 2026 (en: 31 Dec) | 31 Dec 2026, in both languages (English YouTube XqNYR9JsqGI 15:00; Hindi YouTube VbMtkRVibvE 13:30) | suitcase_hi, suitcase_en | a thing on its way | Rahul, young man, dark jacket over a red shirt | airport, cool blue and steel, yellow case | pulse, 92 | a question: where does your suitcase really go? | peel off the old tags |
| 31 Dec 2026 | Fri 1 Jan 2027, in both languages (his yes of 31 Dec, 15:37; English YouTube gAfFhfuxcdE 15:00; Hindi YouTube HFTJPk53B3A 13:30) | fog_hi, fog_en | a countdown to a moment | Priya, woman, dark blazer, at the window; two pilots from behind | landing in fog: pearl grey, amber cockpit, white plane with a red-orange tail, orange and blue beams, yellow line | ticks, 104, key 3 | a statement with a clock: thirty seconds to landing, and this is all your pilots can see | relax, your plane can see just fine |
| 1 Jan 2027 | Sat 2 Jan 2027, in both languages (English YouTube JzyD9s_U38g 15:00; Hindi YouTube Z35m1224k2A 08:00; THIRD version of 1 Jan, 20:10 to 20:25, with the question opening and the fall down the shaft; the copies before it, r9f5-3LGNzE and XFyM5-7S0u4, are private and are never published again) | lift_hi, lift_en | what if it goes wrong | Vikram, man around 40, white shirt, hand on the rail; an inventor in a top hat from behind | lift shaft cut open: dark brick, copper lamp light, wooden car; lime green wheel and rope; one chalk drawing, a balance, a hall of iron and glass in 1854 | strings, 84, key 5 | a question (since the third version): if a lift's cable snaps, will the lift drop straight down? / You're ten floors up. The elevator cable snaps. Do you fall? | stuck? leave the doors alone, press the alarm, stay inside |
| 2 Jan 2027 | Sun 3 Jan 2027, in both languages (English YouTube dbF1-lEwBhY 15:00; Hindi YouTube 9txp_ggccKM 08:00; made in his main chat, 00:30 to 04:00; SECOND draw of 03:43: after the first one the view from above and the red signal stood still for 3.2 and 1.6 s, so the view from above now swoops down to the fork with both routes pulsing and the signal cuts in on "no green light") | train_hi, train_en | inside one machine | Kavita, woman, driver, grey cardigan, in the cab reaching for a steering wheel that is not there; an operator in a red jacket from behind; a man in the coach | railway yard by day: bright grass, brown ballast, red loco with teal coaches, yellow point blades, the PINK wheel rim and pink route (in about half the pictures, not in three of four: the stretch from the tip to the green signal has none), green straight route; dark blue control room; golden evening in the coach | bounce, 112, key -2 | a statement, then the question: a train has no steering wheel at all! So how does it change tracks? / A train has no steering wheel. So how does it change tracks? | when it clatters before a station, look outside: you may be changing tracks right now |
| 2 Jan 2027 (made again) | NOT SCHEDULED: he sets the schedule himself (2 Jan, 07:45); the first version above is still on the accounts for 3 Jan until he answers | train_hi, train_en (redrawn, finished 07:46 and 08:08), trainc_hi (same picture, calm Hindi narration, 08:44), fog2_hi (remake of the fog film in Hindi, 08:33, posted nowhere) | as above | as above; the train engine carries the Indian flag on its nose and left side; the fog remake has a real V-shaped cockpit windscreen | THE FILM LOOK (kit3d/README.md): dusk yard with a sunset pull-back over a river for the train; pearl fog, wet runway and plane lights for the fog remake | as above | the train: unchanged; fog remake: his own question, "why does a plane not crash in fog this thick?" | as above |
