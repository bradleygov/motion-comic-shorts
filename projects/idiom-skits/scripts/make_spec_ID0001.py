#!/usr/bin/env python3
"""Builds the render_v2 spec for Idiom Skits 0001 (neko no te mo karitai)."""
import json

STYLE = ("Style: bold clean 2D comic illustration, thick black ink outlines, flat cel shading with soft gradients, "
         "expressive cartoon faces and poses, Sunday-comic energy, warm palette: broth gold (#E8A33D), lantern red (#C8382D), "
         "deep navy (#1F2A44), cream (#F4E9D4), full-bleed vertical 9:16 composition, the same character designs in every shot, "
         "no text, no letters, no signs with writing, no speech bubbles, no panel borders. "
         "Avoid: photorealism, 3D render, gritty or dark style, readable words, extra limbs, extra fingers, extra tails, duplicate characters.")
CHEF = ("(CHEF KENJI, a Japanese ramen chef in his thirties with a round friendly face, short black hair under a white twisted hachimaki "
        "headband, thick black eyebrows, white chef jacket with rolled sleeves, navy apron, small white towel over one shoulder)")
CAT = ("(MOCHI, a chubby orange tabby cat with a white chest and white paws, green eyes, half-lidded deadpan expression, "
       "wearing a tiny navy apron tied at the back)")
SHOP = ("(ramen shop: INDOOR, small cosy ramen counter shop, warm wooden counter, steaming stock pots, red paper lanterns, "
        "a navy noren curtain at the door, warm evening light)")

S = [  # (start, vo, bursts, body, motion, fx, sfx, extra)
 (0.00, "In Japan, when you're slammed at work,", ["in Japan", "when you're **SLAMMED**"],
  f"Shot 01. extreme close-up of {CHEF} sweating and wide-eyed in panic, steam everywhere, order tickets flying past his face, the upper third of the frame is a plain cream steam cloud left completely empty for a title, {SHOP}.",
  [1.0, 1.08, 0, 0, 0, -20, 0, 0], ["blur_in", "shake_light"], ["whoosh", "heartbeat"],
  {"title": {"text": "BORROW A CAT'S HANDS", "cx": 384, "cy": 230, "w": 600, "rot": -3, "color": [200, 56, 45], "appear": 0.1, "font": "Bangers-Regular.ttf"}}),
 (2.48, "you ask to borrow a cat's hands.", ["you ask to", "borrow a cat's **HANDS**"],
  f"Shot 02. close-up two-shot: {CHEF} bowing politely and holding out both hands toward {CAT}, who sits on the counter and offers one white paw like a handshake, {SHOP}.",
  [1.06, 1.0, -20, 20, 0, 0, 0, 0], ["dust_soft"], ["thwip"], {}),
 (4.80, "Neko no te mo karitai.", ["neko no te", "mo **KARITAI**"],
  f"Shot 03. centred portrait of {CAT} sitting upright and proud on the wooden counter under a glowing red paper lantern, plain cream wall behind, the upper third of the frame left completely empty for a title, {SHOP}.",
  [1.0, 1.1, 0, 0, 0, 0, 0, 0], ["warm"], ["bell"],
  {"title": {"text": "猫の手も借りたい", "cx": 384, "cy": 230, "w": 620, "rot": 0, "color": [31, 42, 68], "appear": 0.05, "font": "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"}}),
 (6.56, "Literally: I'd even borrow a cat's paws.", ["**LITERALLY**", "I'd even borrow", "a cat's **PAWS**"],
  f"Shot 04. LITERAL meaning: overhead shot of two fluffy white cat paws from {CAT} pressing ramen dough on the wooden counter next to a rolling pin, flour puffs, a plain cream area at the top left empty for a label, {SHOP}.",
  [1.0, 1.06, 0, 0, 0, 0, 0, 0], ["dust"], ["thud"],
  {"title": {"text": "LITERAL", "cx": 212, "cy": 155, "w": 290, "rot": -6, "color": [200, 56, 45], "appear": 0.0, "font": "Bangers-Regular.ttf"},
   "split": {"at": 0.62, "zoom": 1.25, "cx": 0.5, "cy": 0.6}}),
 (10.24, "But nobody actually wants a cat in the kitchen.", ["but **NOBODY**", "wants a cat", "in the kitchen"],
  f"Shot 05. medium shot: {CHEF} holding {CAT} at arm's length under the front legs with a doubtful grimace, the cat dangling limp and unbothered, {SHOP}.",
  [1.04, 1.0, 0, 0, 10, -10, 0, 0], ["dust_soft"], ["creak"], {"split": {"at": 0.55, "zoom": 1.3, "cx": 0.5, "cy": 0.45}}),
 (13.04, "It means you're so swamped,", ["it means", "you're so **SWAMPED**"],
  f"Shot 06. REAL meaning: {CHEF} buried up to his chin in a mountain of paper order tickets and empty ramen bowls, only his face and one hand sticking out, a plain cream area at the top right empty for a label, {SHOP}.",
  [1.0, 1.08, 0, 0, -15, 15, 0, 0], ["impact0", "debris"], ["rumble"],
  {"title": {"text": "REAL", "cx": 632, "cy": 92, "w": 165, "rot": 4, "color": [31, 42, 68], "appear": 0.0, "font": "Bangers-Regular.ttf"}}),
 (14.68, "any help at all, even useless help, is welcome.", ["any help at all", "even **USELESS** help", "is welcome"],
  f"Shot 07. {CHEF} with grateful teary eyes hugging {CAT}, who is holding a tiny wooden ladle upside down, hearts of steam around them, {SHOP}.",
  [1.0, 1.1, 20, -20, 0, 0, 0, 0], ["warm", "breathe"], ["piano"], {"split": {"at": 0.5, "zoom": 1.3, "cx": 0.55, "cy": 0.5}}),
 (18.00, "Picture a ramen chef at lunch rush.", ["picture a", "**RAMEN** chef", "at lunch rush"],
  f"Shot 08. wide establishing shot of the busy ramen counter, a line of hungry cartoon customers on stools slurping, {CHEF} behind the counter in a blur of motion, steam rising, {SHOP}.",
  [1.08, 1.0, 0, 0, 0, 0, 0, 0], ["haze"], ["steps"], {}),
 (20.32, "Six bowls.", ["six **BOWLS**"],
  f"Shot 09. dynamic low angle: {CHEF} juggling six steaming ramen bowls in the air at once, noodles flying, determined face, {SHOP}.",
  [1.0, 1.12, 0, 0, 0, 0, -2, 2], ["speed", "shake_light"], ["whoosh"], {}),
 (21.36, "Forty orders.", ["forty **ORDERS**"],
  f"Shot 10. close-up of the order ticket rail above the counter crammed and overflowing with blank paper tickets, tickets spilling down like a waterfall, {SHOP}.",
  [1.0, 1.15, 0, 0, -30, 30, 0, 0], ["impact_mid", "debris"], ["rattle"], {}),
 (23.20, "One cat in an apron,", ["one cat", "in an **APRON**"],
  f"Shot 11. heroic low-angle full shot of {CAT} standing on the wooden counter, apron tied, chest puffed out, steam swirling like a cape, {SHOP}.",
  [1.1, 1.0, 0, 0, 20, 0, 0, 0], ["dust_soft", "warm"], ["chestbeat"], {}),
 (24.72, "batting noodles off the counter,", ["**BATTING** noodles", "off the counter"],
  f"Shot 12. action shot: {CAT} swatting a long strand of ramen noodles off the counter with one paw, a bowl tipping over the edge, noodles flying in a comic arc, {SHOP}.",
  [1.0, 1.08, -15, 15, 0, 0, 0, 0], ["impact_mid", "speed"], ["thwip", "crunch"], {}),
 (26.40, "and napping on the order tickets.", ["and **NAPPING**", "on the order tickets"],
  f"Shot 13. top-down shot: {CAT} curled up fast asleep on a fluffy pile of paper order tickets on the counter, tiny Z-shaped steam puffs, {SHOP}.",
  [1.12, 1.02, 0, 0, 0, 0, 0, 0], ["breathe", "dust_soft"], ["exhale"], {}),
 (28.32, "The rush ends.", ["the rush **ENDS**"],
  f"Shot 14. wide quiet shot of the empty ramen shop after closing, stools empty, stacked bowls, one lantern swaying, the noren curtain still, {SHOP}.",
  [1.0, 1.05, 0, 0, 0, 0, 0, 0], ["haze"], ["wind"], {}),
 (29.44, "The chef collapses.", ["the chef **COLLAPSES**"],
  f"Shot 15. {CHEF} collapsed face-down on the wooden counter, arms spread, headband askew, a tiny ghost of exhaustion floating out of his mouth, {SHOP}.",
  [1.0, 1.08, 0, 0, -20, 0, 0, 0], ["impact0"], ["thud"], {}),
 (31.20, "The cat has since submitted a timesheet.", ["the cat has since", "submitted a **TIMESHEET**"],
  f"Shot 16. {CAT} standing beside the slumped {CHEF} and calmly sliding a blank clipboard with a sheet of paper toward his face with one paw, businesslike deadpan, {SHOP}.",
  [1.06, 1.0, 0, 0, 0, 0, 0, 0], ["dust_soft"], ["shutter"], {}),
 (33.60, "For eight hours.", ["for **EIGHT HOURS**"],
  f"Shot 17. extreme close-up of {CAT}'s face staring straight at the viewer with half-lidded deadpan eyes, one ear twitching, warm lantern glow, {SHOP}.",
  [1.0, 1.12, 0, 0, 0, 0, 0, 0], ["fade_out"], ["bell"], {}),
]

shots = []
for i, (t, vo, b, body, m, fx, sfx, extra) in enumerate(S, 1):
    d = {"motion": m, "fx": fx, "sfx": sfx}
    d.update(extra)
    shots.append({"n": i, "vo": vo, "bursts": b, "img": body + " " + STYLE, "cam": "", "sfx": " + ".join(sfx), "dir": d, "t": t})
spec = {"id": "IDIOM0001", "title": "Neko no te mo karitai", "title_stamp": "BORROW A CAT'S HANDS",
        "music_prompt": "Playful Japanese kitchen comedy, shamisen and pizzicato strings with light taiko, bouncy, 112 BPM",
        "music_gain_db": 0, "shots": shots}
json.dump(spec, open("IDIOM0001_spec_v2.json", "w"), ensure_ascii=False, indent=1)
json.dump([s["t"] for s in shots], open("starts.json", "w"))
print(len(shots), "shots")
