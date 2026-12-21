// Run in relay Q (flow-content.google, opened from the Flow tab by the RELAY button).
window.addEventListener('message', e => { new BroadcastChannel('rh_bridge').postMessage(e.data) });
