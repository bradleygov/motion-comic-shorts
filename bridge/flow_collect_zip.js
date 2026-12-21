// Run in the Flow tab after all images finished. Then poll: [__F.done, __F.err, __F.size].
window.__U = window.__U || {};
window.__collect = () => {
  [...document.querySelectorAll('img')].filter(i => i.src.includes('/asb/')).forEach(i => {
    let e = i;
    for (let k = 0; k < 9; k++) { e = e.parentElement; if (!e) break;
      const m = e.innerText && e.innerText.match(/Shot (\d\d)\./); if (m) { __U[m[1]] = i.src; break } }
  });
};
window.__crcT = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0 } return t })();
window.__crc = u => { let c = 0xFFFFFFFF; for (let i = 0; i < u.length; i++) c = __crcT[(c ^ u[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0 };
window.__zip = files => { // stored (no compression) zip
  const parts = [], cen = []; let off = 0; const enc = new TextEncoder();
  for (const [name, u] of files) {
    const nb = enc.encode(name), crc = __crc(u);
    const h = new DataView(new ArrayBuffer(30)); h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true);
    h.setUint32(14, crc, true); h.setUint32(18, u.length, true); h.setUint32(22, u.length, true); h.setUint16(26, nb.length, true);
    parts.push(h.buffer, nb, u);
    const c = new DataView(new ArrayBuffer(46)); c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true);
    c.setUint32(16, crc, true); c.setUint32(20, u.length, true); c.setUint32(24, u.length, true); c.setUint16(28, nb.length, true); c.setUint32(42, off, true);
    cen.push(c.buffer, nb); off += 30 + nb.length + u.length;
  }
  let cs = 0; cen.forEach(x => cs += x.byteLength);
  const e = new DataView(new ArrayBuffer(22)); e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true);
  e.setUint16(10, files.length, true); e.setUint32(12, cs, true); e.setUint32(16, off, true);
  return new Blob([...parts, ...cen, e.buffer], { type: 'application/zip' });
};
window.__F = { done: 0, err: [], files: [] };
(async () => {
  const sc = document.querySelector('.cdk-virtual-scrollable');
  for (let y = 0; y <= sc.scrollHeight + 300; y += 300) { sc.scrollTop = y; await new Promise(r => setTimeout(r, 450)); __collect() }
  for (const k of Object.keys(__U).sort()) {
    try { const u = new Uint8Array(await (await fetch(__U[k].replace(/=s\d+-rw$/, '=s0'))).arrayBuffer()); __F.files.push(['s' + k + '.jpg', u]); __F.done++ }
    catch (x) { __F.err.push(k + ' ' + x) }
  }
  __F.zip = __zip(__F.files); __F.size = __F.zip.size;
})();
