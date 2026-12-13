/* URBAN — вивантаження товарів з кабінету дропшипера MyDrop.
   Запускати в браузері, де виконано вхід у MyDrop, на сторінці з адресою https://backend.mydrop.com.ua/...
   (наприклад, відкрити будь-яке фото товару MyDrop) — тоді запити йдуть з того самого сайту і не блокуються.

   ОСНОВНИЙ ЦИКЛ (з 13.12.2026, див. tools/urban.py):
   А. URBAN_BASE()  → mydrop-base.json: УСІ товари всіх постачальників у наявності (≈16 тис.), для брендових — усі фото.
      Далі: python3 tools/urban.py base mydrop-base.json  і  python3 tools/urban.py batch --limit 150
   Б. URBAN_PHOTOS(<вміст tools/data/photo_batch.json>, { name: 'urban-photos-N.zip' })
      → zip з фото 1000×1000 WebP і details.json (опис, категорія, розміри кожного товару).
      Далі: python3 tools/urban.py publish urban-photos-N.zip  і  python3 tools/build.py hn20261017-vXX

   Старий ручний варіант:
   Крок 1. URBAN_EXPORT({ queries: ['пуховик', 'nike'], maxPerQuery: 300 })
           → завантажує файл mydrop-export.json (дані товарів у наявності, без фото).
   Крок 2. python3 tools/import_mydrop.py mydrop-export.json
           → розкладає товари й пише tools/data/need_photos.json (список id, для яких потрібні фото).
   Крок 3. URBAN_PHOTOS([id, id, ...])  (масив з need_photos.json)
           → завантажує urban-photos.zip: до 6 фото на товар, 1000×1000 WebP.
   Крок 4. python3 tools/import_mydrop.py mydrop-export.json --photos urban-photos.zip
           → товари з фото потрапляють у tools/data/imported.json; далі python3 tools/build.py hn20261017-vXX
*/
(function () {
  const sleep = (ms) => new Promise(r => setTimeout(r, ms));
  const save = (blob, name) => { const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name; document.body.appendChild(a); a.click(); };
  async function j(url) { const r = await fetch(url, { credentials: 'include' }); if (!r.ok) throw new Error(r.status + ' ' + url); return r.json(); }

  window.URBAN_EXPORT = async function ({ queries = [], maxPerQuery = 300, onlyInStock = true } = {}) {
    const found = new Map();
    for (const q of queries) {
      let n = 0;
      for (let page = 1; page <= 50 && n < maxPerQuery; page++) {
        const d = await j(`/dropshipper/all_products?page=${page}&perPage=100&searchQuery=${encodeURIComponent(q)}`);
        for (const x of d.results) {
          const inStock = x.alwaysInStock || x.sizes.some(s => s.realCountDropshipper > 0);
          if ((!onlyInStock || inStock) && !found.has(x.id)) { found.set(x.id, { id: x.id, vendorId: x.vendor.id, vendor: x.vendor.name, query: q }); n++; }
        }
        if (page >= d.meta.totalPages) break;
      }
      console.log(`[URBAN] «${q}»: ${n}`);
    }
    const out = [];
    const list = [...found.values()];
    for (let i = 0; i < list.length; i += 8) {
      await Promise.all(list.slice(i, i + 8).map(async (it) => {
        try {
          const d = await j(`/dropshipper/vendors/${it.vendorId}/products/${it.id}`);
          const cat = []; let c = d.category; while (c) { cat.unshift(c.title); c = c.parent; }
          out.push({ id: d.id, vendorId: it.vendorId, vendor: it.vendor, query: it.query, title: (d.title || '').trim(), sku: (d.sku || '').trim(),
            dropPrice: d.dropPrice, rrp: d.price, description: d.description || '', category: cat,
            params: (d.params || []).map(p => [p.name || p.title || '', p.value || '']),
            sizes: d.sizes.map(s => ({ title: (s.title || '').trim(), count: s.realCountDropshipper })), alwaysInStock: d.alwaysInStock,
            images: d.images.filter(x => !x.deleted).sort((a, b) => (a.sortIndex || 0) - (b.sortIndex || 0)).map(x => x.filename) });
        } catch (e) { console.warn('[URBAN] пропущено', it.id, e.message); }
      }));
      await sleep(150);
    }
    save(new Blob([JSON.stringify({ exportedAt: new Date().toISOString(), queries, products: out }, null, 1)], { type: 'application/json' }), 'mydrop-export.json');
    return `Вивантажено ${out.length} товарів`;
  };


  // Повна база: усі товари MyDrop у наявності; для брендових (14 брендів) — фото й категорія з картки товару.
  window.URBAN_BASE = async function ({ perPage = 100, workers = 6 } = {}) {
    const BR = { 'nike': /\bnike\b|найк/i, 'adidas': /\badidas\b|адідас|адидас/i, 'puma': /\bpuma\b|пума/i, 'new-balance': /new\s*balance|\bnb\s?\d{3}\b/i,
      'the-north-face': /north\s*face|\btnf\b/i, 'columbia': /columbia|columbua|коламбія/i, 'tommy-hilfiger': /tommy|hilfiger/i, 'calvin-klein': /calvin|\bck\b/i,
      'lacoste': /lacoste|лакост/i, 'hugo-boss': /\bhugo\b|\bboss\b|\bhug\b/i, 'jordan': /\bjordan\b|джордан/i, 'reebok': /reebok|рібок/i, 'champion': /champion/i,
      'ea7': /\bea7\b|emporio\s*armani\s*ea7/i };
    const det = t => { for (const k in BR) if (BR[k].test(t)) return k; return null; };
    const first = await j(`/dropshipper/all_products?page=1&perPage=${perPage}&searchQuery=`);
    const pages = [...Array(first.meta.meta ? first.meta.meta.totalPages : first.meta.totalPages).keys()].map(i => i + 1);
    const all = [];
    const run = async (q, fn) => { const qq = q.slice(); await Promise.all([...Array(workers)].map(async () => { while (qq.length) { const x = qq.shift(); for (let t = 0; t < 3; t++) { try { await fn(x); break; } catch (e) { await sleep(500); } } } })); };
    await run(pages, async (p) => {
      const d = await j(`/dropshipper/all_products?page=${p}&perPage=${perPage}&searchQuery=`);
      d.results.forEach(x => all.push({ id: x.id, vid: x.vendor.id, v: x.vendor.name, t: x.title, sku: x.sku, dp: x.dropPrice, rrp: x.price, aw: x.alwaysInStock,
        img: x.titleImage && x.titleImage.filename, s: x.sizes.map(s => [s.title, s.realCountDropshipper]) }));
    });
    const items = all.filter(x => x.aw || x.s.some(s => s[1] > 0)).map(x => ({ ...x, s: x.s.filter(s => s[1] > 0 || x.aw), b: det(x.t) }));
    await run(items.filter(x => x.b), async (x) => {
      const d = await j(`/dropshipper/vendors/${x.vid}/products/${x.id}`);
      x.imgs = (d.images || []).filter(i => !i.deleted).map(i => i.filename);
      const cat = []; let c = d.category; while (c) { cat.unshift(c.title); c = c.parent; } x.cat = cat;
    });
    save(new Blob([JSON.stringify({ date: new Date().toISOString(), total: all.length, items })], { type: 'application/json' }), 'mydrop-base.json');
    return `База: ${items.length} товарів у наявності з ${all.length}, брендових ${items.filter(x => x.b).length}`;
  };

  // Фото 1000×1000 WebP + details.json для списку [[id, vendorId], ...] (паралельно, workers потоків).

  // Залишки й ціни товарів сайту: URBAN_STOCK([[id, vendorId], ...]) → текст «id:A?:дроп:розміри в наявності» (для tools/stock_sync.py apply).
  window.URBAN_STOCK = async function (pairs, { workers = 8 } = {}) {
    const out = {}, q = pairs.slice();
    await Promise.all([...Array(workers)].map(async () => {
      while (q.length) {
        const [id, vid] = q.shift();
        for (let t = 0; t < 3; t++) {
          try {
            const r = await fetch(`/dropshipper/vendors/${vid}/products/${id}`, { credentials: 'include' });
            if (r.status === 404) { out[id] = `${id}::GONE:GONE`; break; }
            if (!r.ok) throw new Error(r.status);
            const d = await r.json(), aw = d.alwaysInStock ? 'A' : '';
            const s = (d.sizes || []).filter(x => aw || x.realCountDropshipper > 0).map(x => (x.title || '').trim().replace(/[,:]/g, ' ')).join(',');
            out[id] = `${id}:${aw}:${d.dropPrice}:${s}`; break;
          } catch (e) { await sleep(500); }
        }
      }
    }));
    return Object.values(out).join('\n');
  };

  window.URBAN_PHOTOS = async function (ids, { perProduct = 4, name = 'urban-photos.zip', workers = 6, download = true } = {}) {
    const crcT = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
    const crc = (u) => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = crcT[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
    const queue = ids.map(e => Array.isArray(e) ? e : [e, null]), files = [], details = [];
    window.URBAN_PROGRESS = { done: 0, total: queue.length };
    async function one([id, vid], ctx, cv) {
      if (!vid) { const s = (await j(`/dropshipper/all_products?page=1&perPage=5&searchQuery=${id}`)).results.find(x => x.id === id); if (!s) return; vid = s.vendor.id; }
      const d = await j(`/dropshipper/vendors/${vid}/products/${id}`);
      const imgs = d.images.filter(x => !x.deleted).sort((a, b) => (a.sortIndex || 0) - (b.sortIndex || 0)).map(x => x.filename);
      const cat = []; let c = d.category; while (c) { cat.unshift(c.title); c = c.parent; }
      details.push({ id: d.id, vendorId: vid, vendor: (d.vendor && d.vendor.name) || '', title: (d.title || '').trim(), sku: (d.sku || '').trim(),
        dropPrice: d.dropPrice, rrp: d.price, description: d.description || '', category: cat,
        sizes: (d.sizes || []).map(s => ({ title: (s.title || '').trim(), count: s.realCountDropshipper })), alwaysInStock: d.alwaysInStock, images: imgs });
      let n = 0;
      for (const f of imgs.slice(0, perProduct)) {
        try {
          const bm = await createImageBitmap(await (await fetch('/vendor/products/uploads/' + f)).blob());
          const W = bm.width, H = bm.height;
          ctx.filter = 'none'; ctx.fillStyle = '#f4f4f5'; ctx.fillRect(0, 0, 1000, 1000);
          const sc = Math.max(1000 / W, 1000 / H); ctx.filter = 'blur(40px) brightness(1.05)'; ctx.drawImage(bm, (1000 - W * sc) / 2, (1000 - H * sc) / 2, W * sc, H * sc);
          ctx.filter = 'none'; ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(0, 0, 1000, 1000);
          const s2 = Math.min(1000 / W, 1000 / H); ctx.drawImage(bm, (1000 - W * s2) / 2, (1000 - H * s2) / 2, W * s2, H * s2);
          const blob = await cv.convertToBlob({ type: 'image/webp', quality: 0.8 });
          files.push({ name: `${id}-${++n}.webp`, data: new Uint8Array(await blob.arrayBuffer()) });
        } catch (e) { console.warn('[URBAN] фото', id, f, e.message); }
      }
    }
    await Promise.all([...Array(workers)].map(async () => {
      const cv = new OffscreenCanvas(1000, 1000), ctx = cv.getContext('2d');
      while (queue.length) { const e = queue.shift(); try { await one(e, ctx, cv); } catch (err) { console.warn('[URBAN] пропущено', e[0], err.message); } window.URBAN_PROGRESS.done++; }
    }));
    files.push({ name: 'details.json', data: new TextEncoder().encode(JSON.stringify(details)) });
    const enc = new TextEncoder(), parts = [], cd = []; let off = 0;
    for (const f of files) {
      const nm = enc.encode(f.name), c = crc(f.data);
      const lh = new DataView(new ArrayBuffer(30)); lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint32(14, c, true); lh.setUint32(18, f.data.length, true); lh.setUint32(22, f.data.length, true); lh.setUint16(26, nm.length, true);
      parts.push(new Uint8Array(lh.buffer), nm, f.data);
      const ch = new DataView(new ArrayBuffer(46)); ch.setUint32(0, 0x02014b50, true); ch.setUint16(4, 20, true); ch.setUint16(6, 20, true); ch.setUint32(16, c, true); ch.setUint32(20, f.data.length, true); ch.setUint32(24, f.data.length, true); ch.setUint16(28, nm.length, true); ch.setUint32(42, off, true);
      cd.push(new Uint8Array(ch.buffer), nm); off += 30 + nm.length + f.data.length;
    }
    const cdSize = cd.reduce((a, b) => a + b.length, 0), end = new DataView(new ArrayBuffer(22));
    end.setUint32(0, 0x06054b50, true); end.setUint16(8, files.length, true); end.setUint16(10, files.length, true); end.setUint32(12, cdSize, true); end.setUint32(16, off, true);
    window.URBAN_ZIP = new Blob([...parts, ...cd, new Uint8Array(end.buffer)], { type: 'application/zip' });
    if (download) save(window.URBAN_ZIP, name);
    return `Фото: ${files.length - 1} шт. для ${details.length} товарів, ${(window.URBAN_ZIP.size / 1e6).toFixed(1)} МБ`;
  };
  console.log('[URBAN] Готово: URBAN_BASE(), URBAN_PHOTOS([...]), URBAN_EXPORT({...}) доступні.');
})();
