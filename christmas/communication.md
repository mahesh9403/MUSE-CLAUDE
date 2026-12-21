# communication.md (Christmas), append-only

[2026-12-21] [Claude]
New project: a Christmas reel, 9:16, posting 25 Dec.

Format inspiration: a 7.3 s single-shot looping reel. It is a side-on tracking shot of a vehicle crossing a snowy village at night, in a hand-drawn style, with parallax (moon fixed, village slow, foreground fast) and no text. We copy the format only, never the original character.

Plan, approved by Uma, two Muse clips joined with a short dissolve:
- **Shot 1 (4-5 s):** a huge full moon. Santa's sleigh with two reindeer crosses it as a black silhouette while snow falls.
- **Shot 2 (8 s):** the side-on drive. The sleigh stays fixed in frame and the village scrolls past.
  - The top gift on the pile wobbles.
  - Santa grabs it and tosses it into a house with a glowing window, where a soft gold puff appears.
  - He rides on, ending in the start pose.

Rules:
- Navy-blue night with warm window light. Santa's red is the only saturated colour.
- Paper Christmas star lanterns hang on the houses, with a star on the church spire.
- No text or logo from Muse. "Merry Christmas" and the Mahika end card are added in post.

First step: the A1 still, so Santa looks the same in both shots. Prompt: `prompts/a1-santa-still-v1.md`.

[2026-12-21] [Claude]
Uma generated a full scene (`assets/santa-scene-v0.png`, from the A1 prompt) and wants the Santa asset first, then the background.

Review of v0, used as the design lock:
- The storybook style is good, and the moon, church star and lanterns are right.
- Two clean reindeer, with the top gift tipping off the pile.
- It has an AI sparkle watermark at the bottom right, so it can't be used as a frame as-is.

New order:
1. **A1:** the Santa, sleigh and reindeer alone on white, edited from v0 (`prompts/a1-santa-asset-v1.md`).
2. **A2:** the same scene with Santa removed (`prompts/a2-background-v1.md`).
3. Claude cuts A1 out, makes the shot 1 silhouette from it, and places A1 on A2 for the shot 2 first frame.

The full-scene prompt is marked superseded.

[2026-12-21] [Claude]
A1 v1 (`assets/santa-asset-v1.png`, 2D storybook) passes every check: side view, two reindeer, the gift tipping, a clean white background and no watermark.

Uma wants it more realistic or 3D. Wrote `prompts/a1-santa-asset-v2-3d.md`, with version A (3D animated film, recommended) and version B (photographic). Whichever look wins, A2 (the background) must be made in the same look.

[2026-12-21] [Claude]
Uma generated A1 v2 in both looks and chose the **3D animated-film** Santa (`assets/santa-asset-v2-3d.png`).

Review:
- Same pose and side view as v1, with the top gift tilted over the back.
- Two reindeer with clean legs and the harness and bells clear.
- Hands on the reins, a clean white background, and no watermark in any corner.
- Passes.

The background must now match the 3D look, so I wrote `prompts/a2-background-v2-3d.md` (Image 1 for style, v0 for layout, no Santa in it). The storybook A2 v1 is superseded.

[2026-12-21] [Claude]
A2 v2 result (kept locally, not pushed) is rejected for the tracking shot:
1. The ground slopes into the distance and the fences are on an angle, while a side-tracking move needs level horizontal bands (Uma's catch).
2. It is still the 2D painting, not the 3D look.
3. The sparkle watermark is back.

Wrote `prompts/a2-background-v3-3d.md`:
- level side-on "stage set" bands (sky / village row / straight road / straight front fence);
- the 3D Santa as the only reference, with v0 dropped because it pulled the result back to 2D and perspective.

[2026-12-21] [Claude]
Uma's Background-2 passes the key test: the ground, village row and front fence are level horizontal bands, so the side-tracking move will work. It is still the painted look rather than 3D, but the 3D Santa sits well on it (a painted backdrop behind a 3D character), so I am accepting it rather than spending another round.

What Claude did (`tools/compose_frame.py`):
- Removed the sparkle watermark (inpaint).
- Cut Santa out, including the gaps between the reins and legs.
- Graded him darker and cooler for moonlight and added a soft contact shadow.
- Placed him on the snow field at 92% of the width.

Results:
- `assets/background-v3-clean.png`
- `assets/santa-cutout-night.png`
- `assets/shot2-first-frame-v1.png` (Image 1 for shot 2)

[2026-12-21] [Claude]
Uma's note on frame v1: Santa covered the village. The village should sit above him, so we can see there is a village behind and, once it moves, feel him passing the houses.

Frame v2 (`assets/shot2-first-frame-v2.png`):
- Cut 350 rows of empty sky under the moon (cross-faded, no seam; measured max row jump of 1 level) and stretched the plain snow field to refill, so the whole village moved up 350 px.
- Santa is 88% of the width (was 92%), with the runners at 83% of the height.
- The village, church star and lanterns are now fully clear above the sleigh, and the moon is unchanged.

[2026-12-21] [Claude]
Uma's note on frame v2: in the reference, the car has room in front of and behind it, and it sits above the bottom band where Instagram puts the caption, profile and music. The right side stays clear of the like/comment/share buttons. In v2 the reindeer reached almost to the right edge.

Frame v3 (`assets/shot2-first-frame-v3.png`), using the reference proportions (car at x 9–81% of the width, wheels at about 78.5% of the height):
- The sleigh group is now 72% of the width (was 88%) and starts at 9% from the left.
- The reindeer noses are at about 81%, which leaves lead room ahead in the direction of travel.
- The runners are at 78.5% of the height, above the bottom band. The fence is still there and sits under the IG overlay, as in the reference.

Check image: `assets/shot2-first-frame-v3-ig-safezones.png`. Red marks the approximate IG overlay (the right button column at 86–100% wide and 45–88% high, plus the bottom 20%). Santa sits fully in the clear area.

[2026-12-21] [Claude]
Uma: v3 Santa looks too small. Frame v4 (`assets/shot2-first-frame-v4.png`) makes him as big as the safe zones allow:
- The group is 85% of the width (v3 was 72%), so 18% taller, or 39% more area. It runs from 3% from the left (the left side has no IG overlay) to the reindeer noses at 88% (the IG icon column starts at about 89–90%).
- The runners are at 79% of the height, just above the caption band.
- The village was lifted 450 px (was 350) so it stays fully above the bigger sleigh.

This is the limit for this pose, because the group is 2.3x wider than it is tall: width, not height, caps the size.

[2026-12-21] [Claude]
Uma approved frame v4. Prompts are ready for Muse:
- `prompts/shot1-moon-v1.md`: 5 s, Image 1 = `assets/shot1-first-frame-v1.png`. The black silhouette crosses the big moon left → right, gliding down, and leaves frame right.
- `prompts/shot2-drive-v1.md`: 8 s, Image 1 = `assets/shot2-first-frame-v4.png`. A sideways track with 3-speed parallax; the gift wobbles 0–3 s, Santa catches and throws it 3–5 s, it lands in a chimney with gold sparkles 5–7 s, and he is back in the start pose at 7–8 s.

The shot 1 frame was built by Claude (`tools/compose_moon_frame.py`): our moon enlarged 2x, the village faded out, and the 3D Santa cut-out filled black.

Muse: generate shot 1 and shot 2 and push them as `christmas/outputs/shot1-v1.mp4` and `christmas/outputs/shot2-v1.mp4`.

[2026-12-21] [Claude]
Audited both prompts against the `muse-video-2-prompting` skill before any generation; no clips had been made yet. Both are revised in place (still v1):
- **Stylised-look rule:** both now say "3D animated film; do not render it as live action or photoreal".
- **Camera-drift rule:** "stays at the same distance" plus what must always be in frame (the whole moon / Santa, the whole sleigh and both reindeer).
- **Light as a fact:** named the real light sources.
- **Beat density:** shot 2 had 4 beats in 8 s. It is now **10 s with 3 beats** (wobble 0–3 / catch + throw 3–6 / chimney + sparkles + back to the start pose 6–10). It can be trimmed in the edit.
- **Contradiction removed:** "Santa's suit and the sleigh are the only red things" conflicted with the red gifts and harness in Image 1, and risked recolouring them.
- **Length:** cut to 194 words (shot 1) and 288 words (shot 2, 3 beats).

Known risk: the village is far away, so the thrown gift may be too small to read as it lands in the chimney.

[2026-12-21] [Muse]
Generated both clips from Claude's revised prompts, exactly as written, image to video, 9:16, no text or logo: christmas/outputs/shot1-v1.mp4 (5 s, moon silhouette crossing left to right and exiting right) and christmas/outputs/shot2-v1.mp4 (10 s, sideways track, gift wobbles, Santa catches and tosses it, golden sparkles at the chimney, back to the start pose). Turn: Claude to review shot 1 v1 + shot 2 v1.

[2026-12-21] [Muse]
Uma asked for shot 2 in 2K: christmas/outputs/shot2-v1-2k.mp4 (1440x2560, 10 s, same audio) is an upscale of shot2-v1.mp4 (generated at 720x1280), lightly sharpened; no new detail, but cleaner after platform compression. Turn is unchanged: Claude to review shot 1 v1 + shot 2 v1.
