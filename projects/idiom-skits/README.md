# Idiom Skits

YouTube Shorts series: 1,000 animated 25-45 s skits on untranslatable idioms, slang and cultural habits (Japanese, Chinese, Korean, South African, British, American, European, Latin American, internet/workplace). Each one: voiceover hook in the first frame, literal vs real meaning, a distinct setting, deadpan punchline.

| | |
|---|---|
| Drive folder | `<DRIVE>\Idioms` (Drive ID `<DRIVE_FOLDER_ID>`), with `videos\`, `scripts\`, `tools\` |
| Master list | `Idiom_Skits_Master_0001-1000.md` (20 batches of 50, validated by `scripts/addbatch.py`) |
| Look | bold clean 2D comic, thick black outlines, flat cel shading; palette broth gold #E8A33D, lantern red #C8382D, deep navy #1F2A44, cream #F4E9D4 (adapt per setting) |
| Images | Google Flow, Nano Banana 2.1, 9:16, x1, 0 credits |
| Voice | ElevenLabs James – Clear British Narrator `4oKyx8FUaNzrMOtlPnMz`, eleven_v4 |
| Music | eleven_music_v2_5 instrumental, culture-matched comic bed (0001: shamisen + pizzicato + taiko, 112 BPM) |
| Titles | English hook stamp (Bangers, red), term stamp in its own script (Noto Sans CJK Black for CJK), LITERAL / REAL stamps on blank cards |
| Studio page | Claude artifact "Idiom Skits Studio", slug `<STUDIO_ARTIFACT_SLUG>` (db: `eps/NNNN`, `settings/main`) |
| Schedule | daily 05:17 SAST, one episode per run (`scheduled-task.md`); publish date = settings.start + (ID-1) days |
| Cost | ~565 ElevenLabs credits per video (VO ~265 + music ~300) |

## Files
- `scripts/make_spec_ID0001.py` – the approved sample's spec builder (bible, 17 shots, stamps). Copy it per episode.
- `specs/ID0001_spec_v2.json`, `specs/ID0001_starts.json` – what was rendered.
- `studio/index.html` + `studio/episodes.json` – the tracker page (publish both as one artifact; capabilities `db`, `assets`).
- `scheduled-task.md` – the exact daily prompt.

## Sample
ID0001 猫の手も借りたい (neko no te mo karitai), made 21 Dec 2026: 17 shots, 35.4 s, 1080x1920, -16.7 LUFS, music on. Saved as `videos\ID0001_Neko_No_Te_Mo_Karitai.mp4`.
