// jpgconverter.app - conversion worker. Runs entirely in the visitor's browser.
// Decodes HEIC/HEIF with libheif (heic-to, LGPL-3.0), everything else with the browser's own decoders,
// then re-encodes with OffscreenCanvas. Nothing is uploaded.
let heicLib = null;
async function heic() {
  if (!heicLib) heicLib = await import('./heic-to.js');
  return heicLib;
}

const HEIC_BRANDS = ['heic', 'heix', 'hevc', 'hevx', 'heim', 'heis', 'hevm', 'hevs'];

async function sniff(file) {
  const head = new Uint8Array(await file.slice(0, 64).arrayBuffer());
  const s = (a, b) => String.fromCharCode(...head.slice(a, b));
  if (s(4, 8) !== 'ftyp') return null;
  const major = s(8, 12);
  if (HEIC_BRANDS.includes(major)) return 'heic';
  if (major === 'avif' || major === 'avis') return 'avif';
  const boxLen = (head[0] << 24) | (head[1] << 16) | (head[2] << 8) | head[3];
  const brands = [];
  for (let i = 16; i + 4 <= Math.min(boxLen, head.length); i += 4) brands.push(s(i, i + 4));
  if (brands.some(b => b === 'avif' || b === 'avis')) return 'avif';
  if (brands.some(b => HEIC_BRANDS.includes(b)) || major === 'mif1' || major === 'msf1') return 'heic';
  return null;
}

async function decode(file) {
  const kind = await sniff(file);
  if (kind === 'heic') {
    const { heicTo } = await heic();
    return await heicTo({ blob: file, type: 'bitmap' });
  }
  try {
    return await createImageBitmap(file, { imageOrientation: 'from-image' });
  } catch (e) {
    if (kind === 'avif') throw new Error('This browser cannot read AVIF. Try Chrome, Edge, Firefox or Safari 16+.');
    throw new Error('This file could not be read as an image.');
  }
}

self.onmessage = async (e) => {
  const { id, file, type, quality, maxSize } = e.data;
  try {
    const bmp = await decode(file);
    let w = bmp.width, h = bmp.height;
    if (maxSize && Math.max(w, h) > maxSize) {
      const k = maxSize / Math.max(w, h);
      w = Math.max(1, Math.round(w * k)); h = Math.max(1, Math.round(h * k));
    }
    const canvas = new OffscreenCanvas(w, h);
    const ctx = canvas.getContext('2d');
    if (type === 'image/jpeg') { ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, w, h); }
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(bmp, 0, 0, w, h);
    bmp.close && bmp.close();
    const blob = await canvas.convertToBlob({ type, quality });
    if (type !== 'image/png' && blob.type !== type) throw new Error('This browser cannot save ' + type.split('/')[1].toUpperCase() + ' files. Try JPG or PNG.');
    self.postMessage({ id, ok: true, blob, w, h });
  } catch (err) {
    self.postMessage({ id, ok: false, error: (err && err.message) || String(err) });
  }
};
