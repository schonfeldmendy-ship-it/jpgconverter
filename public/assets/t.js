/* jpgconverter.app - anonymous page counter. No cookies, no personal data: just which page, and which button. */
(() => {
  try {
    const ref = (() => { try { return document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) { return ''; } })();
    const send = (t, n) => {
      const d = JSON.stringify({ t, n: n || 1, s: 'jpg', p: location.pathname, r: ref });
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
