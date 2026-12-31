// The newest films of both YouTube channels, read from YouTube's public feeds.
// The page asks for this once per visit; Netlify keeps the answer for ten minutes.
const CHANNELS = { en: 'UCspzabld17LOIcg6qcHZ9SQ', hi: 'UCWmdeBdLGLjiB7mrOm0_N9g' };
const FIRST_DAY = Date.parse('2026-12-31T00:00:00Z'); // the first film of the new kind

const plain = (s) => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&amp;/g, '&');
const field = (xml, tag) => (xml.match(new RegExp(`<${tag}[^>]*>([\\s\\S]*?)</${tag}>`)) || [])[1] || '';

async function films(channel) {
  const res = await fetch(`https://www.youtube.com/feeds/videos.xml?channel_id=${channel}`, { signal: AbortSignal.timeout(6000) });
  if (!res.ok) throw new Error(`feed answered ${res.status}`);
  const xml = await res.text();
  return [...xml.matchAll(/<entry>([\s\S]*?)<\/entry>/g)]
    .map(([, e]) => ({ id: field(e, 'yt:videoId'), title: plain(field(e, 'title')), published: field(e, 'published'), short: e.includes('/shorts/') }))
    .filter((v) => /^[\w-]{11}$/.test(v.id) && v.short && Date.parse(v.published) >= FIRST_DAY)
    .map(({ id, title, published }) => ({ id, title, published }));
}

export default async () => {
  try {
    const [en, hi] = await Promise.all([films(CHANNELS.en), films(CHANNELS.hi)]);
    return Response.json({ en, hi }, {
      headers: {
        'Cache-Control': 'public, max-age=120',
        'Netlify-CDN-Cache-Control': 'public, durable, max-age=600, stale-while-revalidate=86400',
      },
    });
  } catch (err) {
    console.error(err);
    return Response.json({ error: 'feed unavailable' }, { status: 502, headers: { 'Cache-Control': 'no-store' } });
  }
};

export const config = { path: '/api/films' };
