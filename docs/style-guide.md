# Style guide: the 2.5D motion comic

Every video this kit makes is a **motion comic**: still comic panels, generated one per voiceover phrase, brought to life in post with layered parallax, camera moves, comic-book effects and kinetic captions. No AI video model is used, so the look stays consistent and the images cost 0 credits.

![Contact sheet: the 17 Flow frames of the sample](../projects/idiom-skits/sample/contact_sheet.jpg)

## 1. The panels (Google Flow, Nano Banana 2.1)

| Element | Rule | Sample (Idiom Skits 0001) |
|---|---|---|
| Medium | bold clean 2D comic, thick black ink outlines, flat cel shading with soft gradients | Sunday-comic look |
| Palette | 3-4 named hex colours, warm, one accent for emphasis | broth gold #E8A33D, lantern red #C8382D, navy #1F2A44, cream #F4E9D4 |
| Characters | 1-2 recurring characters, each a fixed parenthesised descriptor pasted **verbatim** into every prompt | `(CHEF KENJI, ... white twisted hachimaki headband ...)`, `(MOCHI, a chubby orange tabby ... tiny navy apron)` |
| Location | one locked setting, INDOOR/OUTDOOR stated | small ramen counter shop, red lanterns, navy noren |
| Framing | vertical 9:16, a new angle on every cut (close-up → two-shot → overhead → wide → extreme close-up) | 17 shots, never the same angle twice in a row |
| Space for text | ask for "the upper third left empty for a title" or "a plain cream area ... empty for a label" | Flow draws a blank card, which then carries LITERAL / REAL |
| Never | text, letters, signs with writing, speech bubbles, panel borders, photorealism, 3D, extra limbs | (Avoid list in every prompt) |

Why it holds together: the same STYLE string and the same character strings appear in every prompt, so a model with no memory between images still draws the same chef and the same cat.

## 2. Motion (render_v2.py)

- **Parallax:** `rembg` cuts the subject out; the background is inpainted where the subject was, so foreground and background move at different speeds (`dir.fg`, default 1.6x).
- **Camera:** a slow push, pull or pan on every shot (`dir.motion` = zoom, x, y, rotation from → to, eased). Shots over 3 s split into a second, tighter angle (`dir.split`).
- **Comic effects:** impact frames (one inverted frame, then a white flash, with a hit sound), light shake, speed blur, dust, steam haze, warm-up, breathing zoom, fade-out on the last shot.
- **Finish:** vignette and fine film grain on every frame, so clean AI panels read as printed ink.

## 3. Type

| Layer | Font | Treatment |
|---|---|---|
| Hook title (frame 1) | Bangers | 3-5 words, red, slightly rotated, distressed paint texture, stamped into the empty sky of the panel |
| Term | the term's own script (Noto Sans CJK Black for CJK) | navy, centred, on the term shot |
| LITERAL / REAL | Bangers | stamped onto the blank cards drawn into those two panels |
| Captions | Anton, all caps, white with a heavy black outline | 2-3 word bursts at 40% height, timed to the voiceover's word timings |
| Power word | Bangers, gold, 150% pop and a small wobble | one per line, marked `**WORD**` in the spec |

## 4. Sound

- Voiceover: one clear narrator (sample: ElevenLabs "James – Clear British Narrator", eleven_v4), dry and deadpan; `[pause]`, `[beat]`, `[deadpan]` tags for timing.
- Music: an instrumental bed matched to the setting's culture (sample: shamisen, pizzicato strings, light taiko, 112 BPM), levelled to about -27 LUFS and ducked under the voice.
- SFX: synthesised in code per cut (whoosh, thud, rattle, bell, heartbeat ...), with an extra hit on every impact frame.
- Master: about -14 to -16 LUFS integrated.

## 5. Story shape (Idiom Skits)

hook (0-3 s) → term card → LITERAL picture → "but" → REAL picture → everyday scenario in 6-8 quick cuts → collapse → one deadpan line → fade.

![Rendered stills from the sample](../projects/idiom-skits/sample/rendered_stills.jpg)
