/* jpgconverter.app - in-browser image converter. Files never leave the visitor's device. */
(() => {
  'use strict';
  const root = document.getElementById('tool');
  if (!root) return;

  const MAX_FILES = 30;
  // Page text in the visitor's language (set by the page as window.JC_T); English is the fallback.
  const TT = window.JC_T || {};
  const t = (k, d, v) => String(TT[k] || d).replace(/\{(\w+)\}/g, (m, n) => (v && n in v) ? v[n] : m);
  const ERR = { 'This file could not be read as an image.': 'eRead', 'Could not save the image.': 'eSave',
    'This browser cannot read AVIF. Try Chrome, Edge, Firefox or Safari 16+.': 'eAvif' };
  const trErr = (m) => (ERR[m] && TT[ERR[m]]) || (/^This browser cannot save (\w+) files/.test(m) && TT.eFormat ? t('eFormat', '', { f: RegExp.$1 }) : m);
  const $ = (sel) => root.querySelector(sel);
  const drop = $('#drop'), input = $('#file'), list = $('#list'), results = $('#results');
  const summary = $('#summary'), dlAll = $('#dlall'), clearBtn = $('#clear'), notice = $('#notice');
  const qSel = $('#q'), sizeSel = $('#size'), upsell = document.getElementById('upsell');
  const segBtns = Array.from(root.querySelectorAll('.seg button'));

  let outType = root.dataset.out || 'image/jpeg';
  const EXT = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp', 'application/pdf': 'pdf' };
  const IMG_RE = /\.(heic|heif|hif|avif|webp|png|jpe?g|jfif|gif|bmp|ico)$/i;

  let items = [];          // {id, file, li, blob, url, w, h, error, done}
  let nextId = 1, convertedSinceReport = 0;

  /* ---------- workers (fallback: main thread) ---------- */
  const workerOK = typeof Worker !== 'undefined' && typeof OffscreenCanvas !== 'undefined' &&
    'convertToBlob' in OffscreenCanvas.prototype;
  const pool = [];
  const pending = new Map();
  let useMain = !workerOK;

  function makeWorker() {
    const w = new Worker('/assets/worker.js', { type: 'module' });
    w.busy = false;
    w.onmessage = (e) => {
      w.busy = false;
      const p = pending.get(e.data.id);
      if (p) { pending.delete(e.data.id); e.data.ok ? p.resolve(e.data) : p.reject(new Error(e.data.error)); }
      pump();
    };
    w.onerror = (e) => {
      // Module workers unsupported, or the worker crashed: switch to main thread and retry what was in flight.
      e.preventDefault && e.preventDefault();
      useMain = true;
      w.terminate();
      const idx = pool.indexOf(w); if (idx >= 0) pool.splice(idx, 1);
      for (const [id, p] of pending) if (p.worker === w) { pending.delete(id); runMain(p.job).then(p.resolve, p.reject); }
      pump();
    };
    return w;
  }
  const queue = [];
  function pump() {
    while (queue.length) {
      if (useMain) { const j = queue.shift(); runMain(j.job).then(j.resolve, j.reject); continue; }
      if (!pool.length) {
        const n = Math.min(2, Math.max(1, (navigator.hardwareConcurrency || 2) >> 1));
        try { for (let i = 0; i < n; i++) pool.push(makeWorker()); } catch (e) { useMain = true; continue; }
      }
      const w = pool.find(x => !x.busy);
      if (!w) return;
      const j = queue.shift();
      w.busy = true;
      pending.set(j.job.id, { resolve: j.resolve, reject: j.reject, worker: w, job: j.job });
      w.postMessage(j.job);
    }
  }
  function convert(job) {
    return new Promise((resolve, reject) => { queue.push({ job, resolve, reject }); pump(); });
  }

  // Main-thread path for older browsers.
  let mainHeic = null, mainChain = Promise.resolve();
  function runMain(job) {
    const p = mainChain.then(() => convertMain(job));
    mainChain = p.catch(() => {});
    return p;
  }
  async function isHeicFile(file) {
    const b = new Uint8Array(await file.slice(4, 12).arrayBuffer());
    const s = String.fromCharCode(...b);
    return s.startsWith('ftyp') && /^ftyp(hei[cxms]|hev[cxms]|mif1|msf1)/.test(s);
  }
  async function convertMain({ id, file, type, quality, maxSize }) {
    let src;
    if (await isHeicFile(file)) {
      if (!mainHeic) mainHeic = await import('/assets/heic-to-main.js');
      src = await mainHeic.heicTo({ blob: file, type: 'bitmap' });
    } else {
      src = await new Promise((res, rej) => {
        const img = new Image(); const u = URL.createObjectURL(file);
        img.onload = () => { URL.revokeObjectURL(u); res(img); };
        img.onerror = () => { URL.revokeObjectURL(u); rej(new Error('This file could not be read as an image.')); };
        img.src = u;
      });
    }
    let w = src.naturalWidth || src.width, h = src.naturalHeight || src.height;
    if (maxSize && Math.max(w, h) > maxSize) { const k = maxSize / Math.max(w, h); w = Math.round(w * k); h = Math.round(h * k); }
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const ctx = c.getContext('2d');
    if (type === 'image/jpeg') { ctx.fillStyle = '#fff'; ctx.fillRect(0, 0, w, h); }
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(src, 0, 0, w, h);
    const blob = await new Promise((res, rej) => c.toBlob(b => b ? res(b) : rej(new Error('Could not save the image.')), type, quality));
    c.width = c.height = 1;
    return { id, ok: true, blob, w, h };
  }

  /* ---------- helpers ---------- */
  const U = (TT.units || 'B|KB|MB').split('|');
  const fmt = (n) => n < 1024 ? n + ' ' + U[0] : n < 1048576 ? (n / 1024).toFixed(0) + ' ' + U[1] : (n / 1048576).toFixed(1).replace('.', TT.dec || '.') + ' ' + U[2];
  const esc = (s) => s.replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  function outName(file, used) {
    const base = file.name.replace(/\.[^.]+$/, '') || 'image';
    const ext = outType === 'application/pdf' ? 'jpg' : EXT[outType];
    let name = `${base}.${ext}`, n = 2;
    while (used.has(name.toLowerCase())) name = `${base} (${n++}).${ext}`;
    used.add(name.toLowerCase());
    return name;
  }

  /* ---------- file intake ---------- */
  async function filesFromDrop(dt) {
    const out = [];
    const entries = dt.items ? Array.from(dt.items).map(i => i.webkitGetAsEntry && i.webkitGetAsEntry()).filter(Boolean) : [];
    if (!entries.length) return Array.from(dt.files || []);
    async function walk(entry) {
      if (out.length >= 500) return;
      if (entry.isFile) {
        const f = await new Promise((res) => entry.file(res, () => res(null)));
        if (f && IMG_RE.test(f.name)) out.push(f);
      } else if (entry.isDirectory) {
        const reader = entry.createReader();
        let batch;
        do {
          batch = await new Promise((res) => reader.readEntries(res, () => res([])));
          for (const e of batch) await walk(e);
        } while (batch.length);
      }
    }
    for (const e of entries) await walk(e);
    return out;
  }

  function addFiles(files) {
    files = Array.from(files).filter(f => IMG_RE.test(f.name) || /^image\//.test(f.type));
    if (!files.length) { showNotice(t('notImages', 'Those files don\'t look like images. Try HEIC, PNG, WebP, AVIF or JPG.')); return; }
    const room = MAX_FILES - items.length;
    if (files.length > room) {
      showNotice(t('tooMany', 'The free online converter does up to {max} images at a time, so {n} were left out. Convert them in the next batch, or use <a href="#windows-app">the Windows app</a> for whole folders.',
        { max: MAX_FILES, n: files.length - Math.max(room, 0) }), true);
      files = files.slice(0, Math.max(room, 0));
    } else hideNotice();
    if (!files.length) return;
    const fresh = [];
    for (const file of files) {
      const it = { id: nextId++, file };
      it.li = document.createElement('li');
      list.appendChild(it.li);
      items.push(it); fresh.push(it);
      render(it);
    }
    results.hidden = false;
    run(fresh.length === items.length ? null : fresh);
  }

  /* ---------- conversion ---------- */
  let gen = 0, jobSeq = 1;
  async function run(only) {
    if (!only) {
      gen++;
      queue.splice(0).forEach(j => j.reject(new Error('stale')));
      for (const it of items) resetItem(it);
    }
    const g = gen;
    const todo = only || items.slice();
    const quality = parseFloat(qSel.value);
    const maxSize = parseInt(sizeSel.value, 10) || 0;
    const type = outType === 'application/pdf' ? 'image/jpeg' : outType;
    updateSummary();
    await Promise.all(todo.map(async (it) => {
      it.busy = true; render(it);
      try {
        const r = await convert({ id: jobSeq++, file: it.file, type, quality, maxSize });
        if (g !== gen) return;
        it.blob = r.blob; it.w = r.w; it.h = r.h; it.error = null; convertedSinceReport++;
      } catch (err) {
        if (g !== gen) return;
        it.error = trErr(err.message) || t('eConvert', 'Could not convert this file.');
      }
      it.done = true; it.busy = false; render(it); updateSummary();
    }));
    if (g === gen && items.length && !items.some(i => !i.done)) finish();
  }

  function resetItem(it) {
    if (it.url) URL.revokeObjectURL(it.url);
    it.url = null; it.blob = null; it.done = false; it.error = null; it.outName = null;
  }

  function render(it) {
    const name = esc(it.file.name);
    if (it.error) {
      it.li.className = 'item err';
      it.li.innerHTML = `<div class="thumb x">!</div><div class="meta"><b>${name}</b><small>${esc(it.error)}</small></div>`;
      return;
    }
    if (!it.done) {
      it.li.className = 'item busy';
      it.li.innerHTML = `<div class="thumb"><span class="spin"></span></div><div class="meta"><b>${name}</b><small>${fmt(it.file.size)} · ${t('converting', 'converting…')}</small></div>`;
      return;
    }
    if (!it.url) it.url = URL.createObjectURL(it.blob);
    it.li.className = 'item ok';
    const dl = outType === 'application/pdf' ? '' : `<a class="btn small" href="${it.url}" download="${esc(it.outName || '')}">${t('download', 'Download')}</a>`;
    it.li.innerHTML = `<img class="thumb" src="${it.url}" alt="" loading="lazy"><div class="meta"><b>${esc(it.outName || name)}</b>` +
      `<small>${fmt(it.file.size)} → ${fmt(it.blob.size)} · ${it.w}×${it.h}</small></div>${dl}`;
  }

  function updateSummary() {
    const done = items.filter(i => i.done && !i.error).length;
    const failed = items.filter(i => i.error).length;
    const total = items.length;
    const busy = items.some(i => !i.done);
    summary.textContent = busy ? t('busy', 'Converting {i} of {n}…', { i: done + failed + 1, n: total }) :
      t('sum', '{d} of {n} converted', { d: done, n: total }) + (failed ? ' · ' + t('failed', '{f} failed', { f: failed }) : '');
    dlAll.disabled = busy || !done;
    if (outType === 'application/pdf') dlAll.textContent = t('dlPdf', 'Download PDF');
    else dlAll.textContent = done === 1 ? t('dlOne', 'Download {f}', { f: EXT[outType].toUpperCase() }) : t('dlAll', 'Download all (ZIP)');
  }

  function finish() {
    if (convertedSinceReport && window.jcTrack) { window.jcTrack('convert', convertedSinceReport); }
    let sess = convertedSinceReport;
    try { sess += +sessionStorage.getItem('jc_n') || 0; sessionStorage.setItem('jc_n', String(sess)); } catch (e) { }
    convertedSinceReport = 0;
    const used = new Set();
    for (const it of items) if (it.blob) { it.outName = outName(it.file, used); render(it); }
    updateSummary();
    if (items.some(i => i.blob) && upsell) {
      upsell.hidden = false;
      const n = items.filter(i => i.blob).length;
      const h = upsell.querySelector('[data-done]');
      const heavy = sess > MAX_FILES;
      if (h) h.textContent = heavy ? t('heavy', 'You\'ve converted {n} images here so far.', { n: sess }) :
        (n === 1 ? t('doneOne', 'Done: 1 image converted on your device.') : t('doneN', 'Done: {n} images converted on your device.', { n }));
      const pitch = upsell.querySelector('[data-pitch]');
      if (pitch && heavy) pitch.innerHTML = t('heavyPitch', 'Doing it 30 at a time? <b>Offline Photo Converter</b> for Windows converts the whole folder in one go, right from File Explorer, and keeps the date taken that the online converter removes. Your first 20 photos are free.');
    }
  }

  /* ---------- downloads ---------- */
  function save(blob, name) {
    const a = document.createElement('a');
    const u = URL.createObjectURL(blob);
    a.href = u; a.download = name; document.body.appendChild(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(u), 60000);
  }

  dlAll.addEventListener('click', async () => {
    const ok = items.filter(i => i.blob);
    if (!ok.length) return;
    dlAll.disabled = true;
    try {
      if (outType === 'application/pdf') {
        const base = ok.length === 1 ? ok[0].file.name.replace(/\.[^.]+$/, '') : 'converted-images';
        save(await makePdf(ok), base + '.pdf');
      } else if (ok.length === 1) {
        save(ok[0].blob, ok[0].outName);
      } else {
        save(await makeZip(ok.map(i => ({ name: i.outName, blob: i.blob }))), `converted-${EXT[outType]}.zip`);
      }
    } finally { dlAll.disabled = false; }
  });

  clearBtn.addEventListener('click', () => {
    gen++;
    queue.splice(0).forEach(j => j.reject(new Error('stale')));
    for (const it of items) if (it.url) URL.revokeObjectURL(it.url);
    items = []; list.innerHTML = ''; results.hidden = true; hideNotice();
    if (upsell) upsell.hidden = true;
    input.value = '';
  });

  /* ---------- ZIP (stored, no compression: images are already compressed) ---------- */
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  function crc32(d) { let c = 0xFFFFFFFF; for (let i = 0; i < d.length; i++) c = CRC[(c ^ d[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; }
  async function makeZip(files) {
    const enc = new TextEncoder(), parts = [], central = [];
    const now = new Date();
    const time = (now.getHours() << 11) | (now.getMinutes() << 5) | (now.getSeconds() >> 1);
    const date = ((now.getFullYear() - 1980) << 9) | ((now.getMonth() + 1) << 5) | now.getDate();
    let offset = 0, cdSize = 0;
    for (const f of files) {
      const data = new Uint8Array(await f.blob.arrayBuffer()), name = enc.encode(f.name), crc = crc32(data);
      const lh = new DataView(new ArrayBuffer(30));
      lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true);
      lh.setUint16(8, 0, true); lh.setUint16(10, time, true); lh.setUint16(12, date, true);
      lh.setUint32(14, crc, true); lh.setUint32(18, data.length, true); lh.setUint32(22, data.length, true);
      lh.setUint16(26, name.length, true); lh.setUint16(28, 0, true);
      parts.push(lh.buffer, name, data);
      const ch = new DataView(new ArrayBuffer(46));
      ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint16(8, 0x0800, true);
      ch.setUint16(10, 0, true); ch.setUint16(12, time, true); ch.setUint16(14, date, true); ch.setUint32(16, crc, true);
      ch.setUint32(20, data.length, true); ch.setUint32(24, data.length, true); ch.setUint16(28, name.length, true);
      ch.setUint32(42, offset, true);
      central.push(ch.buffer, name);
      offset += 30 + name.length + data.length; cdSize += 46 + name.length;
    }
    const end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true);
    end.setUint32(12, cdSize, true); end.setUint32(16, offset, true);
    return new Blob([...parts, ...central, end.buffer], { type: 'application/zip' });
  }

  /* ---------- PDF (one image per A4 page, fitted, orientation follows the photo) ---------- */
  async function makePdf(list) {
    const enc = new TextEncoder(), chunks = [], offs = [];
    let pos = 0;
    const push = (x) => { const b = typeof x === 'string' ? enc.encode(x) : x; chunks.push(b); pos += b.length; };
    const n = list.length, total = 3 + n * 3;
    push('%PDF-1.4\n');
    offs[1] = pos; push('1 0 obj\n<</Type/Catalog/Pages 2 0 R>>\nendobj\n');
    const kids = list.map((_, i) => `${3 + i * 3} 0 R`).join(' ');
    offs[2] = pos; push(`2 0 obj\n<</Type/Pages/Count ${n}/Kids[${kids}]>>\nendobj\n`);
    for (let i = 0; i < n; i++) {
      const it = list[i], p = 3 + i * 3, im = p + 1, ct = p + 2;
      const land = it.w > it.h;
      const PW = land ? 841.89 : 595.28, PH = land ? 595.28 : 841.89, M = 24;
      const s = Math.min((PW - 2 * M) / it.w, (PH - 2 * M) / it.h);
      const dw = it.w * s, dh = it.h * s, x = (PW - dw) / 2, y = (PH - dh) / 2;
      offs[p] = pos;
      push(`${p} 0 obj\n<</Type/Page/Parent 2 0 R/MediaBox[0 0 ${PW} ${PH}]/Resources<</XObject<</Im0 ${im} 0 R>>>>/Contents ${ct} 0 R>>\nendobj\n`);
      const data = new Uint8Array(await it.blob.arrayBuffer());
      offs[im] = pos;
      push(`${im} 0 obj\n<</Type/XObject/Subtype/Image/Width ${it.w}/Height ${it.h}/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length ${data.length}>>\nstream\n`);
      push(data); push('\nendstream\nendobj\n');
      const c = `q ${dw.toFixed(2)} 0 0 ${dh.toFixed(2)} ${x.toFixed(2)} ${y.toFixed(2)} cm /Im0 Do Q`;
      offs[ct] = pos; push(`${ct} 0 obj\n<</Length ${c.length}>>\nstream\n${c}\nendstream\nendobj\n`);
    }
    const xref = pos;
    let x = `xref\n0 ${total}\n0000000000 65535 f \n`;
    for (let i = 1; i < total; i++) x += String(offs[i]).padStart(10, '0') + ' 00000 n \n';
    push(x + `trailer\n<</Size ${total}/Root 1 0 R>>\nstartxref\n${xref}\n%%EOF\n`);
    return new Blob(chunks, { type: 'application/pdf' });
  }

  /* ---------- notices ---------- */
  function showNotice(html, isHtml) { notice.hidden = false; if (isHtml) notice.innerHTML = html; else notice.textContent = html; }
  function hideNotice() { notice.hidden = true; }

  /* ---------- wiring ---------- */
  function setType(t) {
    outType = t;
    segBtns.forEach(b => b.setAttribute('aria-checked', String(b.dataset.type === t)));
    qSel.disabled = t === 'image/png';
    if (items.length) run(null);
  }
  segBtns.forEach(b => b.addEventListener('click', () => setType(b.dataset.type)));
  setType(outType);
  qSel.addEventListener('change', () => items.length && run(null));
  sizeSel.addEventListener('change', () => items.length && run(null));

  input.addEventListener('change', () => { if (input.files.length) addFiles(input.files); input.value = ''; });
  drop.addEventListener('click', (e) => { if (e.target.closest('a')) return; input.click(); });
  drop.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
  ['dragenter', 'dragover'].forEach(ev => drop.addEventListener(ev, (e) => { e.preventDefault(); drop.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(ev => drop.addEventListener(ev, () => drop.classList.remove('over')));
  drop.addEventListener('drop', async (e) => { e.preventDefault(); addFiles(await filesFromDrop(e.dataTransfer)); });
  // Dropping anywhere on the page works too.
  window.addEventListener('dragover', (e) => e.preventDefault());
  window.addEventListener('drop', async (e) => { if (!drop.contains(e.target)) { e.preventDefault(); addFiles(await filesFromDrop(e.dataTransfer)); } });
  document.addEventListener('paste', (e) => {
    const files = Array.from(e.clipboardData && e.clipboardData.files || []);
    if (files.length) addFiles(files);
  });

  const sample = document.getElementById('sample');
  if (sample) sample.addEventListener('click', async (e) => {
    e.preventDefault();
    if (window.jcTrack) window.jcTrack('sample');
    sample.textContent = t('sampleLoading', 'Loading sample photo…');
    try {
      const r = await fetch('/img/sample-beach.heic');
      const b = await r.blob();
      addFiles([new File([b], 'IMG_5730.HEIC', { type: 'image/heic' })]);
      sample.textContent = t('sampleAdded', 'Sample added: IMG_5730.HEIC (a real HEIC photo)');
    } catch (err) { sample.textContent = t('sampleErr', 'Could not load the sample. Try your own photos.'); }
  });

  // Windows visitors see the desktop app pitch first; everyone else sees it labelled "for Windows".
  if (!/Windows/i.test(navigator.userAgent)) document.documentElement.classList.add('not-win');
})();
