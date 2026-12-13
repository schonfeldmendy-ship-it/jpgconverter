// Anonymous event counter. Stores only counts per day, page, country, operating system and referring site.
// No cookies, no IP addresses, nothing that identifies a person.
import { ensure, cors, today } from '../../lib/stats-db.js';

const BOT = /bot|crawl|spider|slurp|preview|monitor|headless|lighthouse|python|curl|wget|httpclient|scrap|fetch|sitewatch/i;
const TYPES = new Set(['visit', 'view', 'convert', 'dl', 'store', 'buy', 'sample', 'mail']);
const SITES = new Set(['jpg', 'sw']);

export async function onRequest({ request, env }) {
  if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  const done = () => new Response(null, { status: 204, headers: cors });
  try {
    if (!env.DB || request.method !== 'POST') return done();
    const ua = request.headers.get('user-agent') || '';
    if (!ua || BOT.test(ua)) return done();
    let b = {};
    try { b = JSON.parse((await request.text()).slice(0, 2000) || '{}'); } catch { return done(); }
    const type = String(b.t || '');
    if (!TYPES.has(type)) return done();
    const site = SITES.has(b.s) ? b.s : 'jpg';
    const n = type === 'convert' ? Math.min(Math.max(parseInt(b.n, 10) || 1, 1), 100) : 1;
    const path = String(b.p || '/').toLowerCase().replace(/[^a-z0-9\-\/\.]/g, '').slice(0, 80) || '/';
    let ref = String(b.r || '').toLowerCase().replace(/^www\./, '').replace(/[^a-z0-9.\-]/g, '').slice(0, 60);
    if (ref === (site === 'sw' ? 'software.alchemforge.com' : 'jpgconverter.app')) ref = '';
    const country = String((request.cf && request.cf.country) || '').slice(0, 2);
    const os = /iPhone|iPad/.test(ua) ? 'iPhone/iPad' : /Android/.test(ua) ? 'Android' : /Windows/.test(ua) ? 'Windows'
      : /Mac OS X/.test(ua) ? 'Mac' : /CrOS/.test(ua) ? 'Chromebook' : /Linux/.test(ua) ? 'Linux' : 'Other';
    await ensure(env.DB);
    await env.DB.prepare(
      `INSERT INTO ev (day, site, type, path, country, ref, os, n) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT (day, site, type, path, country, ref, os) DO UPDATE SET n = n + excluded.n`
    ).bind(today(), site, type, path, country, ref, os, n).run();
  } catch (e) { /* never break the page */ }
  return done();
}
