// Gumroad "Ping" receiver. Each ping is checked against Gumroad's public license API before it is counted,
// so fake requests are ignored. Only the sale id, product, price and country are stored (no names or emails).
import { ensure, today } from '../../lib/stats-db.js';

const PRODUCTS = { 'xaF1ls1QkMM7Myx9CavCWQ==': 'Offline Photo Converter' };

export async function onRequestPost({ request, env }) {
  try {
    if (!env.DB) return new Response('ok');
    const f = await request.formData();
    const productId = String(f.get('product_id') || '');
    const key = String(f.get('license_key') || '');
    const saleId = String(f.get('sale_id') || '');
    if (!PRODUCTS[productId] || !key || !saleId) return new Response('ok');
    const v = await fetch('https://api.gumroad.com/v2/licenses/verify', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams({ product_id: productId, license_key: key, increment_uses_count: 'false' }),
    }).then(r => r.json()).catch(() => null);
    if (!v || !v.success || !v.purchase || v.purchase.sale_id !== saleId) return new Response('ok');
    const p = v.purchase;
    await ensure(env.DB);
    await env.DB.prepare(
      `INSERT INTO sales (id, day, product, price_cents, country, refunded, test) VALUES (?, ?, ?, ?, ?, ?, ?)
       ON CONFLICT (id) DO UPDATE SET refunded = excluded.refunded`
    ).bind(saleId, (p.sale_timestamp || '').slice(0, 10) || today(), PRODUCTS[productId], parseInt(p.price, 10) || 0,
      String(f.get('ip_country') || ''), p.refunded ? 1 : 0, p.test ? 1 : 0).run();
  } catch (e) { }
  return new Response('ok');
}
