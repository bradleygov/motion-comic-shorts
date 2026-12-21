#!/usr/bin/env python3
"""Spec builder template for render_v2.py. Copy per episode: make_spec_<ID>.py.
Fill the bible (STYLE + character/setting descriptors) once per series or episode,
then one tuple per shot. Start times come from the voiceover's word timings."""
import json

STYLE = ("Style: <medium and linework>, <shading>, <palette with 3-4 hex colours>, full-bleed vertical 9:16 composition, "
         "the same character designs in every shot, no text, no letters, no signs with writing, no speech bubbles, no panel borders. "
         "Avoid: <what must never appear>, readable words, extra limbs, extra fingers, duplicate characters.")
CHAR_A = "(NAME, <fixed visual descriptor pasted into every prompt>)"
CHAR_B = "(NAME, <fixed visual descriptor>)"
SET = "(<location>: INDOOR|OUTDOOR, <fixed descriptor, light>)"

TITLE = lambda text, cx=384, cy=230, w=600, font="Bangers-Regular.ttf", color=(200, 56, 45), rot=-3: \
    {"title": {"text": text, "cx": cx, "cy": cy, "w": w, "rot": rot, "color": list(color), "appear": 0.1, "font": font}}

S = [  # (start_s, vo_line, bursts with one **POWER** word, image body "Shot NN. ...", motion, fx, sfx, extra)
    (0.00, "Hook line.", ["hook", "**POWER**"],
     f"Shot 01. close-up of {CHAR_A} ..., the upper third of the frame left completely empty for a title, {SET}.",
     [1.0, 1.08, 0, 0, 0, -20, 0, 0], ["blur_in"], ["whoosh"], TITLE("3-5 WORD HOOK")),
    # ... one tuple per phrase; a shot longer than 3 s gets extra {"split": {"at":0.55,"zoom":1.25,"cx":0.5,"cy":0.5}}
    # last shot: fx ["fade_out"]
]

shots = []
for i, (t, vo, b, body, m, fx, sfx, extra) in enumerate(S, 1):
    d = {"motion": m, "fx": fx, "sfx": sfx}; d.update(extra)
    shots.append({"n": i, "vo": vo, "bursts": b, "img": body + " " + STYLE, "cam": "", "sfx": " + ".join(sfx), "dir": d, "t": t})
spec = {"id": "SERIES_ID", "title": "Episode title", "music_prompt": "<genre, instruments, mood, BPM>", "music_gain_db": 0, "shots": shots}
json.dump(spec, open("spec_v2.json", "w"), ensure_ascii=False, indent=1)
json.dump([s["t"] for s in shots], open("starts.json", "w"))
print(len(shots), "shots")
