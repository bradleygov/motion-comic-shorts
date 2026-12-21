# New series checklist

1. **Copy the template:** `cp -r template projects/<series>`; rename files and fill `README.md`.
2. **Drive folder:** make `My Drive\Claude Projects\<Series>` (with `videos\`, `scripts\`, `tools\`), connect it to the Claude desktop app, and note its Drive folder ID (for the bridge).
3. **Master list:** one row per episode in a fixed pipe format; generate in batches and validate each batch (IDs contiguous, no duplicate terms) with a copy of `projects/idiom-skits/scripts/addbatch.py`.
4. **Look and voice:** pick the STYLE string, palette, the voice ID (from `creative_list_voices`) and a music prompt pattern. Write them in the series README.
5. **Sample:** build `make_spec_<ID>.py` from `template/make_spec_template.py`, make one video by hand (pipeline.md), check stills, then get it approved.
6. **Studio page:** copy `projects/idiom-skits/studio/`, regenerate `episodes.json` with `tools/master_to_json.py`, publish as a Claude artifact with capabilities `{db:{}, assets:{}}`, and set `settings/main {start, time}`.
7. **Schedule:** fill `template/scheduled-task.md` (slug, folder, Drive folder ID, voice, style) and create the scheduled task. Turn on "Require this computer" and attach the Drive folder in the Claude desktop app.
8. **Avoid clashes:** keep each series' run time apart from the others that use Flow on the same PC.
9. **Commit** the series folder here (master list, spec builder, sample spec, scheduled-task prompt, studio page).
