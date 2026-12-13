/* jpgconverter.app - anonymous page counter. No cookies, no personal data: just which page, which button,
   and which kind of site the visit started from (Google, Bing, an AI chat, another website). */
(() => {
  try {
    const src = (() => {
      try { const s = sessionStorage.getItem('jc_src'); if (s !== null) return s; } catch (e) { }
      let r = '';
      try {
        const u = new URLSearchParams(location.search).get('utm_source');
        if (u) r = u.toLowerCase().replace(/^https?:\/\//, '').split('/')[0];
        else if (document.referrer) { const h = new URL(document.referrer).hostname; if (h !== location.hostname) r = h; }
      } catch (e) { }
      try { sessionStorage.setItem('jc_src', r); } catch (e) { }
      return r;
    })();
    const send = (t, n) => {
      const d = JSON.stringify({ t, n: n || 1, s: 'jpg', p: location.pathname, r: src });
      if (navigator.sendBeacon) navigator.sendBeacon('/api/e', new Blob([d], { type: 'text/plain' }));
      else fetch('/api/e', { method: 'POST', body: d, keepalive: true });
    };
    window.jcTrack = send;
    let first = false;
    try { if (!sessionStorage.getItem('jc_v')) { sessionStorage.setItem('jc_v', '1'); first = true; } } catch (e) { }
    if (first) send('visit');
    send('view');
    document.addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      const h = a.href;
      if (/OfflinePhotoConverter-Setup/i.test(h)) send('dl');
      else if (/apps\.microsoft\.com/i.test(h)) send('store');
      else if (/gumroad\.com/i.test(h)) send('buy');
    }, true);
  } catch (e) { }
})();
