# Bridge: browser → Google Drive → PC → cloud

Run order (each snippet goes into the named tab with Claude in Chrome's javascript tool):

1. **Drive tab** (the series' Drive folder): `drive_drop.js`. Installs `window.__drop(name, blob)` and a `message` listener; anything posted as `{rhname, blob}` is dropped into the folder. Drive for Desktop syncs it to the PC in ~30-60 s.
2. **Audio (ElevenLabs):** from the Drive tab, `window.__A = window.open('<media url without response-content-disposition>')`. In that tab run `audio_tab_a.js` (edit the name). Further files on the same host can be fetched from tab A without navigating.
3. **Flow images:**
   - From the Drive tab: `window.__R = window.open('https://flow-content.google/image/x')`; in R run `relay_r.js`.
   - In Flow run `flow_collect_zip.js` (collect → fetch `=s0` → zip → `__F.zip`), then `flow_relay_button.js`, then real-click the RELAY button → tab Q; in Q run `relay_q.js`.
   - Back in Flow: `__q.postMessage({rhname:'_<id>_images.zip', blob: __F.zip}, '*')`.
4. `device_list_dir` the folder until the files appear, then `device_stage_files`.

Bridge files are prefixed `_` and can be deleted once staged.
