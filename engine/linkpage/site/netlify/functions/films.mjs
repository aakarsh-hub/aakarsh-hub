// The newest films of the English YouTube channel, read from YouTube's public feed.
// The page asks for this once per visit; Netlify keeps the answer for ten minutes.
// Each film brings its questions and answers along (../answers.mjs).
import { answersFor } from '../answers.mjs';

const CHANNEL = 'UCspzabld17LOIcg6qcHZ9SQ';
const FIRST_DAY = Date.parse('2026-12-31T00:00:00Z'); // the first film of the new kind

const plain = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const field = (xml, tag) => (xml.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`)) || [])[1] || '';

async function films(channel) {
  const res = await fetch(`https://www.youtube.com/feeds/videos.xml?channel_id=${channel}`, { signal: AbortSignal.timeout(6000) });
  if (!res.ok) throw new Error(`feed answered ${res.status}`);
  const xml = await res.text();
  return [...xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)]
    .map(([, e]) => ({ id: field(e, 'yt:videoId'), title: plain(field(e, 'title')), published: field(e, 'published'), text: plain(field(e, 'media:description')), short: e.includes('/shorts/') }))
    .filter((v) => /^[\w-]{11}$/.test(v.id) && v.short && Date.parse(v.published) >= FIRST_DAY)
    .map(({ id, title, published, text }) => ({ id, title, published, answers: answersFor(title, published, text) }));
}

export default async () => {
  try {
    return Response.json({ films: await films(CHANNEL) }, {
      headers: {
        'Cache-Control': 'public, max-age=120',
        'Netlify-CDN-Cache-Control': 'public, durable, max-age=600, stale-while-revalidate=60',
      },
    });
  } catch (err) {
    console.error(err);
    return Response.json({ error: 'feed unavailable' }, { status: 502, headers: { 'Cache-Control': 'no-store' } });
  }
};

export const config = { path: '/api/films' };
