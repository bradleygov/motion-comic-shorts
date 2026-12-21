# motion-comic-shorts

Make a whole series of vertical **motion-comic** Shorts with AI: comic panels from Google Flow, a narrated voiceover and music bed from ElevenLabs, and a Python renderer that adds 2.5D parallax, camera moves, comic impact effects, stamped titles and word-timed kinetic captions. Built to be driven by Claude (Claude in Chrome + a scheduled task), one episode a day.

https://github.com/bradleygov/motion-comic-shorts/raw/main/projects/idiom-skits/sample/ID0001_preview_720p.mp4

| Sample: Idiom Skits 0001, 猫の手も借りたい | |
|---|---|
| ![frames](projects/idiom-skits/sample/contact_sheet.jpg) | 17 Flow panels → 35 s Short. [Watch the 720p preview](projects/idiom-skits/sample/ID0001_preview_720p.mp4) · [all frames](projects/idiom-skits/sample/frames) · [style guide](docs/style-guide.md) |

Reusable for any series (YouTube Shorts, TikTok, Reels).
Each series lives in `projects/<series>/`; everything shared lives in `tools/`, `bridge/`, `docs/` and `template/`.

| Stage | Tool | Cost |
|---|---|---|
| Script list | Claude (one row per episode, validated by `addbatch.py`) | – |
| Images | Google Flow, Nano Banana 2.1, 9:16, x1 (driven in Chrome by Claude in Chrome) | 0 credits |
| Voiceover | ElevenLabs `eleven_v4` (word timings come back with the audio) | ~265 credits / 35 s |
| Music bed | ElevenLabs `eleven_music_v2_5`, instrumental | ~300 credits / 40 s |
| Render | `tools/render_v2.py` (parallax, captions, title stamps, SFX, music ducking) | cloud CPU |
| Tracker | Claude artifact "studio" page with a db (status, preview video, YouTube metadata) | – |
| Schedule | Claude scheduled task on the PC (needs Chrome + the Drive folder) | – |

## Layout

```
tools/        render_v2.py, make_masks.py, vo_tighten.py, fonts/ (OFL fonts)
bridge/       browser JS that moves files from Flow / ElevenLabs into Google Drive (and so onto the PC)
docs/         style-guide.md (the look), pipeline.md (end to end), flow-lessons.md (gotchas), new-series-checklist.md
template/     copy this folder to start a new series
projects/
  idiom-skits/   first series: 1,000 idiom skits (master list, spec builder, studio page, scheduled-task prompt, sample/)
```

## Start a new series

1. `cp -r template projects/<new-series>` and follow `docs/new-series-checklist.md`.
2. Write the master list, then make **one sample** by hand and get it approved before scheduling.
3. Fill `scheduled-task.md` from the template and create the scheduled task from it.

## Render quick start

```bash
pip install --break-system-packages rembg onnxruntime opencv-python-headless scipy pillow
python3 tools/make_masks.py img masks
python3 tools/render_v2.py spec_v2.json img masks vo.mp3 starts.json out.mp4 music.mp3
```

`img/` holds `s01.jpg..sNN.jpg` (768x1376 from Flow); `starts.json` is one start time (s) per shot, taken from the voiceover's word timings.

## Requirements

- Python 3.10+, ffmpeg, and `pip install rembg onnxruntime opencv-python-headless scipy pillow`
- A Google account with Google Flow (images at 0 credits on Nano Banana 2.1 at the time of writing)
- An ElevenLabs account (voice ~265 and music ~300 credits per 35 s episode)
- Optional: Claude with Claude in Chrome and scheduled tasks, to run it daily. IDs in angle brackets (`<DRIVE_FOLDER_ID>`, `<STUDIO_ARTIFACT_SLUG>` ...) are yours to fill in.

## License

Code (`tools/`, `bridge/`, `template/`, scripts): MIT. Episode scripts, frames and sample video: CC BY 4.0. Fonts: SIL OFL 1.1 (see `tools/fonts/FONTS.md`).
