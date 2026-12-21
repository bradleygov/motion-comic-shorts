# Google Flow and browser lessons

- **Browser:** if several Chrome browsers are connected, pick one (`<CHROME_DEVICE_ID>`) and stick to it; don't ask each run.
- **Settings chip** (prompt bar, bottom right): Image / aspect (pick 9:16 "Stories") / Nano Banana 2.1 / x1. It must say "Generating will use 0 credits". Check the bar shows the portrait icon.
- **Submitting:** `button.click()` does nothing; real-click the round send arrow (≈ x965 y741 on a 1568x778 screenshot frame). **Wait 2 s after filling the box before clicking**, or the prompt is silently dropped. Confirm the textbox length is back to 1.
- **Concurrency:** Flow runs ~7 images at once. When a click doesn't take, wait ~10 s and click again.
- **Collecting:** images are `<img src=".../asb/...=s512-rw">`; walk up ~8 parents to the card whose text contains `Shot NN.`. The list is virtualised: scroll `.cdk-virtual-scrollable` in 300 px steps and collect as you go.
- **Full size:** replace `=s512-rw` with `=s0` → 768x1376 JPEG (same-origin fetch works).
- **Long JS:** a single javascript call times out ~45 s; start loops without awaiting and poll a `window.__F` status object.
- **COOP:** Flow pages have no `window.opener` link to Drive; relay through two `flow-content.google` tabs and a `BroadcastChannel` (see `bridge/`).
- **Navigation wipes state:** after any reload of the Flow tab, re-inject helpers and the relay button.
- **Clean up:** close every tab you opened.
