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
    // The app is Windows-only: on phones, tablets and Macs, offer to email the link instead of a download that can't install.
    const ua = navigator.userAgent;
    if (!/Windows NT/.test(ua)) {
      const mac = /Macintosh/.test(ua) && !(navigator.maxTouchPoints > 1);
      const body = 'Offline Photo Converter for Windows (first 20 photos free): https://jpgconverter.app/windows-app';
      const mail = 'mailto:?subject=' + encodeURIComponent('Photo converter for my Windows PC') + '&body=' + encodeURIComponent(body);
      document.querySelectorAll('[data-app]').forEach((el) => {
        el.innerHTML = '<a class="btn primary" href="' + mail + '">Email me the link for my PC</a>' +
          (location.pathname === '/windows-app' ? '' : '<a class="btn white" href="/windows-app">See the app</a>');
        const note = document.createElement('p');
        note.className = 'cta-note';
        note.textContent = mac ? 'The app is for Windows PCs. On this Mac, Finder can convert a folder for free: select the photos, right-click, Quick Actions, Convert Image.'
          : 'The app is for Windows 10 and 11 PCs, so it won\u2019t install on this device. Email yourself the link to get it on your computer.';
        el.insertAdjacentElement('afterend', note);
      });
    }
    document.addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      const h = a.href;
      if (/OfflinePhotoConverter-Setup/i.test(h)) send('dl');
      else if (/apps\.microsoft\.com/i.test(h)) send('store');
      else if (/gumroad\.com/i.test(h)) send('buy');
      else if (/^mailto:\?subject=Photo/i.test(h)) send('mail');
    }, true);
  } catch (e) { }
})();
