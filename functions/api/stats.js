// Private stats for the owner. Access needs the secret key from the dashboard link; only its SHA-256 hash is stored here.
import { ensure, json, sha256 } from '../../lib/stats-db.js';

const KEY_HASH = '741b932cf1e5cc479099c7cc60d779441860b60eecf9dd10b12289271dc3881f';

export async function onRequestGet({ request, env }) {
  const url = new URL(request.url);
  if ((await sha256(url.searchParams.get('k') || '')) !== KEY_HASH) return json({ error: 'not allowed' }, 403);
  if (!env.DB) return json({ error: 'database not connected' }, 500);
  await ensure(env.DB);
  const days = Math.min(Math.max(parseInt(url.searchParams.get('days'), 10) || 30, 1), 365);
  const since = new Date(Date.now() - (days - 1) * 86400000).toISOString().slice(0, 10);
  const q = (sql, ...a) => env.DB.prepare(sql).bind(...a).all().then(r => r.results);
  const [daily, totals, pages, countries, refs, oses, sales, salesDaily, srcs, bots, botPages, botDaily] = await Promise.all([
    q(`SELECT day, type, SUM(n) n FROM ev WHERE day >= ? GROUP BY day, type ORDER BY day`, since),
    q(`SELECT site, type, SUM(n) n FROM ev WHERE day >= ? GROUP BY site, type`, since),
    q(`SELECT path, SUM(n) n FROM ev WHERE day >= ? AND type = 'view' AND site = 'jpg' GROUP BY path ORDER BY n DESC LIMIT 15`, since),
    q(`SELECT country, SUM(n) n FROM ev WHERE day >= ? AND type = 'visit' GROUP BY country ORDER BY n DESC LIMIT 12`, since),
    q(`SELECT ref, SUM(n) n FROM ev WHERE day >= ? AND type = 'visit' AND ref != '' GROUP BY ref ORDER BY n DESC LIMIT 12`, since),
    q(`SELECT os, SUM(n) n FROM ev WHERE day >= ? AND type = 'visit' GROUP BY os ORDER BY n DESC`, since),
    q(`SELECT product, COUNT(*) c, SUM(price_cents) cents FROM sales WHERE day >= ? AND refunded = 0 AND test = 0 GROUP BY product`, since),
    q(`SELECT day, COUNT(*) c FROM sales WHERE day >= ? AND refunded = 0 AND test = 0 GROUP BY day`, since),
    q(`SELECT ref, type, SUM(n) n FROM ev WHERE day >= ? AND site = 'jpg' AND type IN ('visit', 'dl', 'store', 'buy', 'convert') GROUP BY ref, type`, since),
    q(`SELECT bot, kind, SUM(n) n FROM bots WHERE day >= ? GROUP BY bot, kind ORDER BY n DESC`, since),
    q(`SELECT path, SUM(n) n, SUM(CASE WHEN kind = 'ask' THEN n ELSE 0 END) ask FROM bots WHERE day >= ? AND kind != 'search' AND path != '~cloudflare' GROUP BY path ORDER BY ask DESC, n DESC LIMIT 12`, since),
    q(`SELECT day, kind, SUM(n) n FROM bots WHERE day >= ? GROUP BY day, kind`, since),
  ]);
  return json({ days, since, daily, totals, pages, countries, refs, oses, sales, salesDaily, srcs, bots, botPages, botDaily });
}
