// Counts visits from AI and search-engine robots (they don't run the page script, so the normal counter can't see them).
// Stores only: day, which robot, which page, count. Static files (/assets, /img) are excluded in public/_routes.json.
import { ensure, today } from '../lib/stats-db.js';

// [key, kind, user-agent pattern]
// kind: ask = an AI opened the page live to answer someone's question; aisearch = AI answer/search index;
//       train = AI model training; search = classic search engine (Google's and Bing's also feed Gemini and Copilot/ChatGPT search)
const BOTS = [
  ['chatgpt-user', 'ask', /ChatGPT-User/i],
  ['perplexity-user', 'ask', /Perplexity-User/i],
  ['claude-user', 'ask', /Claude-User/i],
  ['mistral-user', 'ask', /MistralAI-User/i],
  ['meta-fetcher', 'ask', /meta-externalfetcher/i],
  ['oai-searchbot', 'aisearch', /OAI-SearchBot/i],
  ['perplexitybot', 'aisearch', /PerplexityBot/i],
  ['claude-searchbot', 'aisearch', /Claude-SearchBot/i],
  ['duckassistbot', 'aisearch', /DuckAssistBot/i],
  ['applebot', 'aisearch', /Applebot/i],
  ['youbot', 'aisearch', /YouBot/i],
  ['gptbot', 'train', /GPTBot/i],
  ['claudebot', 'train', /ClaudeBot|anthropic-ai/i],
  ['meta-agent', 'train', /meta-externalagent/i],
  ['ccbot', 'train', /CCBot/i],
  ['bytespider', 'train', /Bytespider/i],
  ['amazonbot', 'train', /Amazonbot/i],
  ['googlebot', 'search', /Googlebot/i],
  ['bingbot', 'search', /bingbot/i],
  ['duckduckbot', 'search', /DuckDuckBot/i],
  ['yandexbot', 'search', /YandexBot/i],
];

export async function onRequest(context) {
  const res = await context.next();
  try {
    const { request, env } = context;
    if (!env.DB || (request.method !== 'GET' && request.method !== 'HEAD')) return res;
    // Count only pages that exist: scanners fake AI user agents while probing for /.env and similar files.
    if (res.status >= 400) return res;
    const ua = request.headers.get('user-agent') || '';
    const b = ua && BOTS.find(x => x[2].test(ua));
    if (!b) return res;
    const p = new URL(request.url).pathname;
    if (p.startsWith('/api/') || p === '/stats' || p === '/stats.html') return res;
    const path = p.toLowerCase().replace(/[^a-z0-9\-\/\.]/g, '').slice(0, 80) || '/';
    context.waitUntil((async () => {
      try {
        await ensure(env.DB);
        await env.DB.prepare(
          `INSERT INTO bots (day, bot, kind, path, n) VALUES (?, ?, ?, ?, 1)
           ON CONFLICT (day, bot, path) DO UPDATE SET n = n + 1`
        ).bind(today(), b[0], b[1], path).run();
      } catch (e) { }
    })());
  } catch (e) { /* never break the page */ }
  return res;
}
