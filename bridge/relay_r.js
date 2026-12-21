// Run in relay R (flow-content.google, opened from the Drive tab).
window.__bc = new BroadcastChannel('rh_bridge');
__bc.onmessage = e => { window.opener.postMessage(e.data, '*') };
