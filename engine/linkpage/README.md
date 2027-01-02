# Link pages
One page per language since 31 December 2026, 19:40 (his words in chat, 19:23: Hindi accounts point only to Hindi, English only to English). Neither page names the other.

| | English | Hindi |
|---|---|---|
| Address | https://thereitgoes.netlify.app (since 1 January 2027) | https://nevernoticedworld.netlify.app (since 1 January 2027) |
| Source | `site/` | `site_hi/` |
| Netlify project | thereitgoes, 0e2a2997-3528-47bb-b840-d4770d9dcc63 | nevernoticedworld, 4acd3996-6692-494d-917c-b713f69c0f35 |
| Old address | https://nevernoticed.netlify.app, project dfecd469-fb64-48f3-b816-db58c10875f5, source `site_en_old/`: it only forwards to the new one. Never delete it: older descriptions and first comments carry it, and it is the address in the Amazon Associates list | https://nevernoticedhindi.netlify.app, project 63c71462-ae35-40dc-ba16-f70c106a8a70, source `site_hi_old/`: it only forwards to the new one. Never delete it: the Instagram profile still links it |
| On the page | English films, the four English accounts, questions and answers from the films, the 13 answers of the first videos with Amazon links | Hindi films, the four Hindi accounts, questions and answers from the films |

## What keeps itself up to date
- `/api/films` (netlify/functions/films.mjs) reads the public feed of that page's YouTube channel. Only Shorts published since 31 December 2026 count. Netlify keeps the answer for ten minutes (not longer: on a page with few visitors an older answer would hide the new film); if the feed fails, the page shows the film that is written into index.html.
- index.html shows the newest film at the top and up to twelve others under "More films".
- QUESTIONS AND ANSWERS (since 1 January 2027, 19:10; his words of 18:55 and 18:58): every film brings its own the moment it is public on YouTube, newest film first. Nine are shown, the rest after a tap on "Show all questions".
  - The films planned up to 9 January have three written ones each: `site/netlify/answers.mjs` and `site_hi/netlify/answers.mjs` (same text, but the Hindi page says "lift" for "elevator"). An entry is used when its word is in the film's title and the film came out within ten days of its planned day. Facts only from the film's checked script.
  - Every other film gets one by itself: the title before the first " | " is the question, the FIRST PARAGRAPH of the YouTube description (without "Told in Hindi, …") the answer. It is left out when it is shorter than 30 or longer than 500 characters or has a link in it.
  - The suitcase film's three also stand in index.html, for the case that the list can't be read.
  - `node test_answers.mjs` checks all planned titles of both channels. Writing three for new films is welcome when new scripts are planned in his main chat (then put both pages online once), but never needed.
- YouTube's feed holds the 15 newest videos: older films leave the page. From the 14th film on a link "See every film on YouTube" stands under "More films".
- So nobody adds anything for a new film. Title (up to the first " | ") and picture come from YouTube: a wrong title or cover is corrected there.

## What is written by hand
On the Hindi page Facebook is linked by the Page's number (facebook.com/1479338158605598), which survives every new name; YouTube, Instagram and TikTok by user name: after a new name change them here (TikTok is still nevernoticedhindi, from 30 January it can change). On the English page YouTube is linked by the channel's number; Instagram and Facebook thereitgoes.daily, TikTok still nevernoticed.daily (from 5 January it can change: then change it here).
The addresses of the four accounts and the lines about AI and sources; on the English page also the 13 answers of the first videos with their Amazon links (tag nevernotice03-21, every such line begins with "Ad", no prices) and the Associates sentence. The new films get no product links. A change in the look goes into both pages.

## Changing them
1. Edit the files in `site/` or `site_hi/`.
2. `node serve.mjs 8123` (English) or `node serve.mjs 8123 hi`, then look at http://localhost:8123 at 390 and at 1280 pixels.
3. Put it online only from his main chat and with his yes: the connector "Netlify" (deploy services, operation deploy-site, the project's id above) returns a one-time command; run it inside a copy of the folder. Never print or commit the address in that command, nor a folder `.netlify`.
4. Check: `/api/films` answers 200, the "Watch" button, the picture, all links, and that the other language appears nowhere.

A NEW Netlify project of his is closed to visitors at first ("team login for all"): set the visitor access to "non-production-projects", as on both pages.

Going back: Netlify keeps every deploy. English page: the one with both languages was deploy 6b36674145d96ca6032e6b9a, the one before that 6b30fe6b4651dc18ace94e86. Now online: English 6b37f913fc6d34e4cea4b189 (before it 6b37c8d337a70d3863823b34, without the questions from the films), its forwarding page 6b37c930a0b2f1c877dbfd41 (before it, in that project, the English page itself: 6b36ac72591e31b39ea3794e), Hindi 6b38b5e4819e8b5dcbfbc647 (2 January 2027, 08:31: the enquiries address in the footer, his yes of 08:26; before it 6b37f903ab37c9213be13b61, and before that 6b37b3243d9a2b0dbd3acaf1, without questions), the forwarding page 6b37b35c3316ba4fbefbc7c6 (before it, in that project, the Hindi page itself: 6b36ac9508a63c0b151f01d6).

## The badge
Netlify's free plan draws "Powered by Netlify" at the bottom right for teams created since 30 October 2026 (his is from 9 December); only a paid plan can turn it off. Don't hide it with CSS. Nothing that has to be tapped may stand at the very end of the page.
