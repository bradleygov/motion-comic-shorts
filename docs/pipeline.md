# Pipeline, end to end

Reference run: Idiom Skits episode 0001 (21 Dec 2026), 17 shots, 35.4 s.

## 1. Script
- One row per episode in the master list (`ID | Region | Term | Hook | Literal vs Real | Beat Sheet | Punchline`).
- Per episode, write a 65-115 word voiceover: hook first, the term once, "Literally: ...", "But/It means ...", a short scenario, deadpan punchline as its own short lines.
- ElevenLabs v4 tags work sparingly: `[pause]`, `[beat]`, `[deadpan]` (they don't show in captions; render uses its own bursts).

## 2. Audio (ElevenLabs connector)
1. `creative_create_flow` once per episode; reuse its `flow_id`.
2. `creative_generate_speech` (voice `4oKyx8FUaNzrMOtlPnMz` James for idioms, model `eleven_v4`, `generations_count 1`). The status call returns `media[].words` with start/end per word. If missing, run `creative_transcribe_audio` (`eleven_scribe_v1`, free).
3. `creative_generate_in_flow` music node, `eleven_music_v2_5`, `{instrumental:true, lyrics_type:"instrumental", duration_seconds: VO+6}`.
4. Never call a generation twice to retry: it charges again.

## 3. Spec (`spec_v2.json`)
- 14-18 shots, each starting at the first word of its phrase (`starts.json` = those times).
- Character & setting bible first: fixed parenthesised descriptors pasted verbatim into every prompt, plus one shared STYLE string. See `projects/idiom-skits/scripts/make_spec_ID0001.py`.
- `dir`: `motion [z0,z1,dx0,dx1,dy0,dy1,rot0,rot1]`, `fx`, `sfx`, optional `split` (shots > 3 s), `title {text,cx,cy,w,rot,color,appear,font}` in 768x1376 source pixels. Font can be an absolute path (CJK: `/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc`).
- Ask Flow for "the upper third left empty for a title" or "a plain cream area at the top left empty for a label", then place stamps after looking at the image.

## 4. Images (Google Flow in Chrome)
See `flow-lessons.md`. New project → Image, 9:16, Nano Banana 2.1, x1, 0 credits → fill + submit each prompt → collect `/asb/` URLs → fetch `=s0` → stored zip (`bridge/flow_collect_zip.js`).

## 5. Bridge to the cloud workspace
The cloud shell can't reach flow.google.com, elevenlabsusercontent.com or storage.googleapis.com. Files go Browser → Google Drive folder → PC (Drive sync) → `device_stage_files` → cloud. Scripts in `bridge/`.

## 6. Render
`make_masks.py` (rembg) then `render_v2.py`. ~6-8 min for 35 s on 2 cores. Checks: length = VO + 0.7 s, 1080x1920, stills with titles inside the frame, -14 to -17 LUFS.

## 7. Deliver
- Full file → `SendUserFile` → `device_commit_files` by fileUuid to `<Drive>\<Series>\videos\`.
- 720x1280 preview (crf 26, maxrate 2000k, +faststart) → `upload_asset` on the studio artifact → db `eps/<ID>` {status "Ready for Upload", videoUrl "/_blob/<id>", ytTitle, ytDesc, ytTags}.
