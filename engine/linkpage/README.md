# Link page
https://nevernoticed.netlify.app is the one link in the profiles and the video descriptions. Netlify project "nevernoticed", site id dfecd469-fb64-48f3-b816-db58c10875f5. New since 31 December 2026 (his yes in chat, 05:42).

## What keeps itself up to date
- `/api/films` (site/netlify/functions/films.mjs) reads the public feeds of both YouTube channels. Only Shorts published since 31 December 2026 count. Netlify keeps the answer for ten minutes (not longer: on a page with few visitors an older answer would hide the new film); if a feed fails, the page shows the film that is written into index.html.
- index.html puts the English and the Hindi film of the same London day together, shows the newest film that is out in both languages at the top and the others under "More films".
- So nobody adds anything for a new film. Title and picture come from YouTube: a wrong title or cover is corrected there.

## What is written by hand
The addresses of the eight accounts, the 13 answers of the first videos with their Amazon links (tag nevernotice03-21, every such line begins with "Ad", no prices), the Associates sentence and the lines about AI and sources. The new films get no product links.

## Changing it
1. Edit the files in `site/`.
2. `node serve.mjs`, then look at http://localhost:8123 at 390 and at 1280 pixels.
3. Put it online only from his main chat and with his yes: the connector "Netlify" (deploy services, operation deploy-site, the site id above) returns a one-time command; run it inside `site/`. Never print or commit the address in that command, nor the folder `site/.netlify`.
4. Check: `/api/films` answers 200, both "Watch" buttons, the picture, all links.

Going back: Netlify keeps every deploy; the page before this one is deploy 6b30fe6b4651dc18ace94e86.

## The badge
Netlify's free plan draws "Powered by Netlify" at the bottom right for teams created since 30 October 2026 (his is from 9 December); only a paid plan can turn it off. Don't hide it with CSS. Nothing that has to be tapped may stand at the very end of the page.
