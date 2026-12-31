# Link pages
One page per language since 31 December 2026, 19:40 (his words in chat, 19:23: Hindi accounts point only to Hindi, English only to English). Neither page names the other.

| | English | Hindi |
|---|---|---|
| Address | https://nevernoticed.netlify.app | https://nevernoticedhindi.netlify.app |
| Source | `site/` | `site_hi/` |
| Netlify project | nevernoticed, dfecd469-fb64-48f3-b816-db58c10875f5 | nevernoticedhindi, 63c71462-ae35-40dc-ba16-f70c106a8a70 |
| On the page | English films, the four English accounts, the 13 answers with Amazon links | Hindi films, the four Hindi accounts |

## What keeps itself up to date
- `/api/films` (netlify/functions/films.mjs) reads the public feed of that page's YouTube channel. Only Shorts published since 31 December 2026 count. Netlify keeps the answer for ten minutes (not longer: on a page with few visitors an older answer would hide the new film); if the feed fails, the page shows the film that is written into index.html.
- index.html shows the newest film at the top and up to twelve others under "More films".
- So nobody adds anything for a new film. Title (up to the first " | ") and picture come from YouTube: a wrong title or cover is corrected there.

## What is written by hand
The addresses of the four accounts and the lines about AI and sources; on the English page also the 13 answers of the first videos with their Amazon links (tag nevernotice03-21, every such line begins with "Ad", no prices) and the Associates sentence. The new films get no product links. A change in the look goes into both pages.

## Changing them
1. Edit the files in `site/` or `site_hi/`.
2. `node serve.mjs 8123` (English) or `node serve.mjs 8123 hi`, then look at http://localhost:8123 at 390 and at 1280 pixels.
3. Put it online only from his main chat and with his yes: the connector "Netlify" (deploy services, operation deploy-site, the project's id above) returns a one-time command; run it inside a copy of the folder. Never print or commit the address in that command, nor a folder `.netlify`.
4. Check: `/api/films` answers 200, the "Watch" button, the picture, all links, and that the other language appears nowhere.

A NEW Netlify project of his is closed to visitors at first ("team login for all"): set the visitor access to "non-production-projects", as on both pages.

Going back: Netlify keeps every deploy. English page: the one with both languages was deploy 6b36674145d96ca6032e6b9a, the one before that 6b30fe6b4651dc18ace94e86. Now online: English 6b36ac72591e31b39ea3794e, Hindi 6b36ac9508a63c0b151f01d6.

## The badge
Netlify's free plan draws "Powered by Netlify" at the bottom right for teams created since 30 October 2026 (his is from 9 December); only a paid plan can turn it off. Don't hide it with CSS. Nothing that has to be tapped may stand at the very end of the page.
