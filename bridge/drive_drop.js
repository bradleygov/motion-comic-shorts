// Run in the Google Drive folder tab.
window.__log = [];
window.__drop = (name, blob) => {
  const f = new File([blob], name, { type: blob.type || 'application/octet-stream' });
  const dt = new DataTransfer(); dt.items.add(f);
  const el = document.elementFromPoint(550, 600);
  for (const t of ['dragenter', 'dragover', 'drop'])
    el.dispatchEvent(new DragEvent(t, { bubbles: true, cancelable: true, dataTransfer: dt }));
  __log.push(name + ' ' + blob.size);
};
window.addEventListener('message', e => {
  if (e.data && e.data.rhname) { try { __drop(e.data.rhname, e.data.blob) } catch (x) { __log.push('ERR ' + x) } }
});
