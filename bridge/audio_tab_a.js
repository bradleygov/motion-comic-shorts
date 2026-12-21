// Run in tab A (opened from the Drive tab on an elevenlabsusercontent.com media URL).
const b = await fetch(location.href).then(r => r.blob());
window.opener.postMessage({ rhname: '_id0001_vo_raw.mp3', blob: b }, '*');
// More files from the same host: fetch(<other url>) here and post with another name.
[b.size, b.type]
