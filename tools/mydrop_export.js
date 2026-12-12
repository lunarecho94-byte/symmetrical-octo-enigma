/* URBAN — вивантаження товарів з кабінету дропшипера MyDrop.
   Запускати в браузері, де виконано вхід у MyDrop, на сторінці з адресою https://backend.mydrop.com.ua/...
   (наприклад, відкрити будь-яке фото товару MyDrop) — тоді запити йдуть з того самого сайту і не блокуються.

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

  window.URBAN_PHOTOS = async function (ids, { perProduct = 6, exportData = null } = {}) {
    const crcT = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
    const crc = (u) => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = crcT[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
    const cv = new OffscreenCanvas(1000, 1000), ctx = cv.getContext('2d'), files = [];
    for (const id of ids) {
      let imgs = exportData?.products?.find(p => p.id === id)?.images;
      if (!imgs) {
        const s = (await j(`/dropshipper/all_products?page=1&perPage=5&searchQuery=${id}`)).results.find(x => x.id === id);
        if (!s) { console.warn('[URBAN] не знайдено', id); continue; }
        const d = await j(`/dropshipper/vendors/${s.vendor.id}/products/${id}`);
        imgs = d.images.filter(x => !x.deleted).sort((a, b) => (a.sortIndex || 0) - (b.sortIndex || 0)).map(x => x.filename);
      }
      let n = 0;
      for (const f of imgs.slice(0, perProduct)) {
        try {
          const bm = await createImageBitmap(await (await fetch('/vendor/products/uploads/' + f)).blob());
          const W = bm.width, H = bm.height;
          ctx.filter = 'none'; ctx.fillStyle = '#f4f4f5'; ctx.fillRect(0, 0, 1000, 1000);
          const sc = Math.max(1000 / W, 1000 / H); ctx.filter = 'blur(40px) brightness(1.05)'; ctx.drawImage(bm, (1000 - W * sc) / 2, (1000 - H * sc) / 2, W * sc, H * sc);
          ctx.filter = 'none'; ctx.fillStyle = 'rgba(255,255,255,0.35)'; ctx.fillRect(0, 0, 1000, 1000);
          const s2 = Math.min(1000 / W, 1000 / H); ctx.drawImage(bm, (1000 - W * s2) / 2, (1000 - H * s2) / 2, W * s2, H * s2);
          const blob = await cv.convertToBlob({ type: 'image/webp', quality: 0.82 });
          files.push({ name: `${id}-${++n}.webp`, data: new Uint8Array(await blob.arrayBuffer()) });
        } catch (e) { console.warn('[URBAN] фото', id, f, e.message); }
      }
    }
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
    save(new Blob([...parts, ...cd, new Uint8Array(end.buffer)], { type: 'application/zip' }), 'urban-photos.zip');
    return `Фото: ${files.length} шт. для ${ids.length} товарів`;
  };
  console.log('[URBAN] Готово: URBAN_EXPORT({...}) і URBAN_PHOTOS([...]) доступні.');
})();
