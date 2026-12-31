// Test server for the link pages: node serve.mjs [port] [hi]
// Static files, the real feed reader and a stand-in for Netlify's picture service.
import http from 'node:http'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const site = process.argv[3] === 'hi' ? 'site_hi' : 'site';
const { default: films } = await import(`./${site}/netlify/functions/films.mjs`);
const root = fileURLToPath(new URL(`./${site}/public`, import.meta.url));
const types = { '.html': 'text/html; charset=utf-8', '.webp': 'image/webp', '.png': 'image/png', '.jpg': 'image/jpeg', '.woff2': 'font/woff2', '.txt': 'text/plain' };
http.createServer(async (q, r) => {
  const u = new URL(q.url, 'http://x');
  if (u.pathname === '/api/films') { const a = await films(); r.writeHead(a.status, Object.fromEntries(a.headers)); return r.end(await a.text()); }
  if (u.pathname === '/.netlify/images') { const p = await fetch(u.searchParams.get('url')); r.setHeader('content-type', 'image/jpeg'); return r.end(Buffer.from(await p.arrayBuffer())); }
  const f = path.join(root, u.pathname === '/' ? 'index.html' : u.pathname);
  if (!f.startsWith(root) || !fs.existsSync(f)) { r.writeHead(404); return r.end(); }
  r.setHeader('content-type', types[path.extname(f)] || 'application/octet-stream'); r.end(fs.readFileSync(f));
}).listen(Number(process.argv[2]) || 8123, '127.0.0.1', function () { console.log('http://localhost:' + this.address().port); });
