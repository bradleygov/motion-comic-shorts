// Run in the Flow tab, then REAL-click the button (find it on a screenshot).
const b = document.createElement('button'); b.textContent = 'RELAY';
b.style.cssText = 'position:fixed;left:10px;top:120px;z-index:999999;padding:14px 22px;background:#e8a33d;color:#000;font-size:18px';
b.onclick = () => { window.__q = window.open('https://flow-content.google/image/x') };
document.body.appendChild(b);
