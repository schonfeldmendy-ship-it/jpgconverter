// Shared helpers for the anonymous stats counter (Cloudflare Pages Functions + D1 binding "DB").
let ready = false;
export async function ensure(db) {
  if (ready) return;
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS ev (
      day TEXT NOT NULL, site TEXT NOT NULL, type TEXT NOT NULL, path TEXT NOT NULL,
      country TEXT NOT NULL, ref TEXT NOT NULL, os TEXT NOT NULL, n INTEGER NOT NULL,
      PRIMARY KEY (day, site, type, path, country, ref, os))`),
    db.prepare(`CREATE TABLE IF NOT EXISTS sales (
      id TEXT PRIMARY KEY, day TEXT NOT NULL, product TEXT NOT NULL, price_cents INTEGER NOT NULL,
      country TEXT NOT NULL, refunded INTEGER NOT NULL DEFAULT 0, test INTEGER NOT NULL DEFAULT 0)`),
    db.prepare(`CREATE TABLE IF NOT EXISTS bots (
      day TEXT NOT NULL, bot TEXT NOT NULL, kind TEXT NOT NULL, path TEXT NOT NULL, n INTEGER NOT NULL,
      PRIMARY KEY (day, bot, path))`),
  ]);
  ready = true;
}
export const cors = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
};
export function json(obj, status = 200) {
  return new Response(JSON.stringify(obj), { status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store', ...cors } });
}
export async function sha256(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
export const today = () => new Date().toISOString().slice(0, 10);
