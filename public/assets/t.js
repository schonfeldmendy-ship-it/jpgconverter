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
    // Page text in the page's language (window.JC_T, set by translated pages). English is the fallback.
    const TT = window.JC_T || {};
    const tx = (k, d) => TT[k] || d;
    // The app is Windows-only: on phones, tablets and Macs, offer to email the link instead of a download that can't install.
    const ua = navigator.userAgent;
    if (!/Windows NT/.test(ua)) {
      const mac = /Macintosh/.test(ua) && !(navigator.maxTouchPoints > 1);
      const appPath = tx('appPath', '/windows-app');
      const body = tx('mailBody', 'Offline Photo Converter for Windows (first 20 photos free):') + ' https://jpgconverter.app' + appPath;
      const mail = 'mailto:?subject=' + encodeURIComponent(tx('mailSubject', 'Photo converter for my Windows PC')) + '&body=' + encodeURIComponent(body);
      document.querySelectorAll('[data-app]').forEach((el) => {
        el.innerHTML = '<a class="btn primary" data-mail href="' + mail + '">' + tx('mailBtn', 'Email me the link for my PC') + '</a>' +
          (location.pathname === appPath ? '' : '<a class="btn white" href="' + appPath + '">' + tx('seeApp', 'See the app') + '</a>');
        const note = document.createElement('p');
        note.className = 'cta-note';
        note.textContent = mac ? tx('noteMac', 'The app is for Windows PCs. On this Mac, Finder can convert a folder for free: select the photos, right-click, Quick Actions, Convert Image.')
          : tx('noteOther', 'The app is for Windows 10 and 11 PCs, so it won’t install on this device. Email yourself the link to get it on your computer.');
        el.insertAdjacentElement('afterend', note);
      });
    }
    // Offer the visitor's own language when this page exists in it (never redirect: Google and visitors keep their choice).
    try {
      const pageLang = (document.documentElement.lang || 'en').toLowerCase();
      const alts = {};
      document.querySelectorAll('link[rel="alternate"][hreflang]').forEach((l) => { alts[l.hreflang.toLowerCase()] = l.href; });
      const pick = (tag) => {
        tag = (tag || '').toLowerCase();
        if (/^zh-(hant|tw|hk|mo)/.test(tag)) return 'zh-hant';
        if (/^zh/.test(tag)) return 'zh-hans';
        if (/^pt/.test(tag)) return 'pt-br';
        return tag.split('-')[0];
      };
      const want = pick((navigator.languages && navigator.languages[0]) || navigator.language);
      const MSG = {
        en: ['This page is also available in English.', 'Read in English'], ja: ['このページは日本語でもご覧いただけます。', '日本語で見る'],
        es: ['Esta página también está en español.', 'Ver en español'], de: ['Diese Seite gibt es auch auf Deutsch.', 'Auf Deutsch lesen'],
        fr: ['Cette page existe aussi en français.', 'Lire en français'], 'zh-hans': ['此页面也有简体中文版。', '查看中文版'],
        'zh-hant': ['此頁面也有繁體中文版。', '查看中文版'], 'pt-br': ['Esta página também está em português.', 'Ver em português'],
        it: ['Questa pagina è disponibile anche in italiano.', 'Leggi in italiano'], ko: ['이 페이지는 한국어로도 볼 수 있습니다.', '한국어로 보기'],
        nl: ['Deze pagina is ook in het Nederlands beschikbaar.', 'Lees in het Nederlands'], pl: ['Ta strona jest też dostępna po polsku.', 'Czytaj po polsku'],
        tr: ['Bu sayfa Türkçe olarak da mevcut.', 'Türkçe oku'],
      };
      let dismissed = false;
      try { dismissed = localStorage.getItem('jc_langbar') === want; } catch (e) { }
      if (want && want !== pick(pageLang) && alts[want] && MSG[want] && !dismissed) {
        const bar = document.createElement('div');
        bar.className = 'langbar';
        bar.setAttribute('lang', want);
        bar.innerHTML = '<span></span><a></a><button type="button" aria-label="Close">×</button>';
        bar.querySelector('span').textContent = MSG[want][0];
        const a = bar.querySelector('a'); a.href = alts[want]; a.textContent = MSG[want][1];
        bar.querySelector('button').onclick = () => { bar.remove(); try { localStorage.setItem('jc_langbar', want); } catch (e) { } };
        document.body.insertBefore(bar, document.body.firstChild);
      }
    } catch (e) { }
    document.addEventListener('click', (e) => {
      const a = e.target.closest && e.target.closest('a[href]');
      if (!a) return;
      const h = a.href;
      if (/OfflinePhotoConverter-Setup/i.test(h)) send('dl');
      else if (/apps\.microsoft\.com/i.test(h)) send('store');
      else if (/gumroad\.com/i.test(h)) send('buy');
      else if (a.hasAttribute('data-mail')) send('mail');
    }, true);
  } catch (e) { }
})();
