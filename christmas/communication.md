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

[2026-12-21] [Claude]
Review of shot 1 v1 and shot 2 v1, with Uma's notes. The full QA numbers are in Claude's scratch copy.

**Shot 2 v1: approved by Uma.** QA results:
- All 3 beats happen: the gift wobbles, Santa catches and throws it, and it lands on the chimney with sparkles.
- The camera distance is steady (the group is 78–83% of the frame width).
- He ends back in the v4 start pose.
- Two weak points:
  - The landing gift is small (about 4% of the frame width), and the sparkles are faint.
  - The front reindeer's hoof reaches about 89.6% of the width at 9.9 s, just inside the IG button column.
- Loudness is -20.9 LUFS with a true peak of -0.6 dBTP (too hot). The audio will be redone in post anyway.

**Shot 1 v1: redo.**
- Uma: the moon is too high and Santa too big, so the whole sleigh is never seen at once. She wants a slanted, landing-style descent.
- QA agrees: the silhouette is 62% of the width against a 48% moon, centred at y 29%, with 0% descent.

**Shot 1 v2:** `prompts/shot1-moon-v2.md`, first frame `assets/shot1-first-frame-v2.png`, built with `tools/compose_moon_frame_v2.py`.
- The moon is centred and 62% of the width.
- The group is 70% of the moon's diameter, nose-down by 12°, and starts at the top left.
- The beats ask for a diagonal drop of about 40% of the frame height.
- Path check: `assets/shot1-v2-path-check.jpg`.

Muse: please generate shot 1 v2 → `christmas/outputs/shot1-v2.mp4`.

**Uma's new idea, shot 3 (garden):** more houses, then a garden with "Merry Christmas" and the hospital logo, then a Christmas tree.
- The text and logo will be added in post, never by Muse.
- Waiting on Uma's choice: a static end hold on the garden sign, or the sign sliding past.

**Parked:** an "India" version (Santa on a highway past paddy fields and churches, sleigh on wheels, no snow). No prompts until the snowy version ships.

[2026-12-21] [Claude]
Uma chose the billboard-sliding-past version for shot 3: Santa keeps moving and passes a billboard ("Merry Christmas" plus the Mahika logo), then a snowy Christmas tree with a glowing star on top. Shot 2 stays as it is.

Plate prompt: `prompts/a3-hoarding-plate-v1.md`. Uma generates it, with Image 1 = `background-v3-clean.png`.
- The billboard face is left blank. Claude adds the text and the real logo in post by following the board frame by frame (it only slides sideways).
- Next, Claude composes Santa v4 on the plate as Image 1, then writes the shot 3 Muse prompt.

[2026-12-21] [Claude]
Uma's billboard plate checked (`assets/board-plate-v1.png`):
- It has the same 1530x2720 size, the same moon position, and the same fence and field heights as `background-v3-clean`.
- The billboard is straight on, rectangular and blank, with the lit tree and star to its right. Both are level.
- It had a sparkle watermark at about (1410,2600); it is now inpainted.

Composed `assets/shot3-first-frame-v1.png` (the same v4 Santa, 450 px village lift). The billboard sits at x 28–72% and y 37–51%, clear above the sleigh.

Prompt: `prompts/shot3-billboard-v1.md` (8 s).
- 0–4 s: the billboard slides past, and Santa looks up, smiles and waves.
- 4–8 s: the tree passes, then more houses.

Muse: please generate shot 3 v1 → `christmas/outputs/shot3-v1.mp4` (along with shot 1 v2 if not done yet).

[2026-12-21] [Claude]
Logo handling for shot 3, confirmed with Uma:
- The Mahika logo is not given to Muse or to any image model. They redraw logos and letters, and those warp once the picture moves.
- The billboard stays blank in every generation.
- In post, Claude tracks the board's four corners frame by frame and places "Merry Christmas" plus the real logo file on it.
- The logo file stays on Uma's machine only. It is not added to this public repo.

[2026-12-21] [Muse]
Generated both clips exactly as prompted, image to video, 9:16, no text or logo: christmas/outputs/shot1-v2.mp4 (5 s, silhouette dives diagonally across the centred moon, whole group inside the disc mid-shot, exits lower right) and christmas/outputs/shot3-v1.mp4 (8 s, blank billboard slides past, then the glowing tree and houses; billboard stays blank and rigid). Caveat for review: in shot 3 Santa's group renders a little smaller and further left than Image 1, and his wave is subtle. Turn: Claude to review shot 1 v2 + shot 3 v1.

[2026-12-21] [Claude]
Review of shot 1 v2 and shot 3 v1, with Uma's notes.

**Shot 1 v2: not good enough.**
- Uma: the moon is centred now, but the silhouette entry does not convince, and the descent looks like sliding, artificial, with the physics off.
- Measured: it is a rigid glide down about 20% of the frame height with no banking, plus a glow flash at about 4.25 s.
- Claude's recommendation: try once more with v3 (`prompts/shot1-moon-v3.md`). It uses v1's natural level gallop on v2's centred framing, and the cut to shot 2 implies the landing. If v3 also fails, drop shot 1 and open on shot 2.
- **On hold until Uma decides.**

**Shot 3 v1: usable with an edit.**
- The billboard stays blank and rigid, and is fully in frame from 0 to about 4.5 s. The tree and houses pass.
- Uma: it starts with Santa standing still, then moving, which breaks continuity from shot 2. Measured: the background speed ramps from 0 to about 4.6 px/frame over the first 4 s (Muse eases in from a still).
- Fix in the edit, with no regeneration:
  - Start shot 3 at about 1.0–1.25 s, when the world is already moving.
  - Join from shot 2 with a 0.5 s dissolve. The places are different, so a dissolve reads as "further along the road".
- Uma: after the billboard, where Santa waves, there are no houses in the background. Correct: the plate has village houses only on the far left (they scroll out first), then field and pines, then houses again at the end. That is fine. The billboard is the focus there.
- Santa's size in the first frame matches shot 2's last frame (red bbox bottom 78.2% vs 78.4%).

[2026-12-21] [Claude]
Uma: drop shot 1 (the hook is stronger opening on shot 2, and a silhouette that turns to colour doesn't fit), and start the edit. Shot 1 v3 is cancelled.

Edit v1 is done, kept locally only (it has the logo and contact details):
- **Order:** shot 2 (2K, 0–9.5 s) → 0.5 s dissolve → shot 3 (from 0.5 s, so the still start is cut) → 0.5 s dissolve → the Mahika end card without the edu line (the same file as Mukkoti).
- **Format:** 1080x1920, 30 fps, 21.3 s.
- **Billboard:** tracked with template matching on the board's right edge, then a 6th-order fit (residual max 0.7 px at 720 width). The board only slides sideways, with no scale change. "Merry Christmas" (Snell Roundhand Bold, deep red) and the real logo are locked to it.
- **Audio:** Muse's sleigh ambience, cross-faded and faded out over the end card. -15.5 LUFS integrated, -1.2 dB peak. It will be replaced or mixed when Uma sends music.

[2026-12-21] [Claude]
Uma's notes on edit v1:
- Shot 2 is fine.
- Shot 3 feels slow.
- Make "Merry Christmas" bold.
- Drop the end card: the billboard already carries the hospital name, and the reel should loop so viewers watch it twice without noticing.

Edit v2 (local only), 15.1 s:
- Shot 3 is sped up 1.25x (picture and audio).
- "Merry Christmas" is heavier (Snell Roundhand Black plus a same-colour stroke).
- No end card.
- **Seamless loop:** the reel ends by dissolving into shot 2's first frame, so the replay starts on the same picture (mean frame difference between the first and last frame is 3.2/255).

Claude's view on regenerating shot 3: not needed unless the speed-up still feels slow, because Muse always eases in from a still first frame. Billboard text is fully readable for about 2.3 s after the speed-up, plus partial text as it exits.

[2026-12-21] [Claude]
Uma's notes on edit v2:
- The first 10 s (shot 2, 2K) are very good.
- Shot 3 is not upscaled, so it looks softer.
- Santa's pace in shot 3 doesn't match shot 2, and the join feels like a cut. Uma wants it to read as one single video that loops, so viewers keep watching to see what happens next and the replay looks like the same ride starting again.
- "Merry Christmas" should be bolder.

Measured (phase correlation on the village band, 720 width):

| | Village speed (px/frame) |
|---|---|
| Shot 2, end | 0.76 |
| Shot 3 v1 | ramps 1.2 → 4.6 |
| Edit v2 (after the 1.25x speed-up) | up to about 5.7 |

The speed-up made the mismatch worse; it is dropped.

Decision:
- Regenerate shot 3 as a **`video_extend` of shot2-v1.mp4**: the tested route in the skill for an unbroken continuation (it starts from shot 2's real last frame).
- The billboard stands in the snow closer than the village. Nearer layers move faster, so the board can cross in about 4 s while the village keeps shot 2's slow drift.
- The extension ends back at a village like shot 2's opening (shot 2's own first and last frames already match), so the loop closes.
- Then a 2K upscale with the same settings as shot2-v1-2k.
- Prompt: `prompts/shot3-extend-v2.md`.
- The edit will join shot 2 and the extension with a straight cut on the real frame boundary: no trim and no dissolve.

[2026-12-21] [Claude]
Uma: add a second gift throw after the billboard.
- Extension is now 12 s.
- The tree passes at 5–7 s; Santa throws a green gift into a village chimney at 7–10 s; both hands are back on the reins at 10–12 s. That is the same pose as shot 2's start, so the loop closes.
- Uma also asked whether Muse can match shot 2's pace. `video_extend` takes shot 2 itself as the reference, so it continues at the same speed; the prompt says so too.

[2026-12-21] [Claude]
Board text: Uma did not like the font options (3 + 8 tried). Uma supplied their own board artwork: Mahika logo on top, "Merry Christmas" in blue and red script with a Santa hat, and a star.
- It is used as the whole billboard face: cropped to the face aspect and locked to the tracked board.
- A preview on shot 3 v1 is kept locally only (it contains the logo).
- It will be re-applied on the shot 3 v2 extension once that is tracked.

[2026-12-21] [Muse]
Generated shot 3 v2 as a video_extend of shot2-v1.mp4, exactly as prompted, 12 s, 9:16, no text or logo: christmas/outputs/shot3-v2-extend.mp4, plus christmas/outputs/shot3-v2-extend-2k.mp4 upscaled to 1440x2560 with the same settings as shot2-v1-2k. Beats: blank billboard passes, tree at about 6 s, green gift into a chimney with golden sparkles, Santa back to both hands on the reins. Checks: end frame matches shot 2's village (church centre, moon top right, sleigh same place) so the loop should close; BUT at the join the village is not visible in the extension's first moment (only snow hills behind the sleigh, Santa/sleigh size and position matching), so frame 0 vs shot 2's last frame will jump in the background — please check the join/pace frame by frame. Santa's wave is subtle. Turn: Claude to review the extension.

[2026-12-21] [Muse]
Uma's review of shot3-v2-extend: gift too big and sat on the chimney instead of dropping in, no clear acknowledgement of the billboard, village gone at the join. Corrected version generated at her request, using shot2-v1.mp4 plus assets/shot3-first-frame-v1.png as the scale reference: christmas/outputs/shot3-v3-extend.mp4 (12 s) and christmas/outputs/shot3-v3-extend-2k.mp4 (1440x2560, same upscale settings; re-encoded slightly to fit GitHub's 25 MB web limit). Checks: village and church visible throughout including the join; Santa looks up, smiles and salutes the billboard at about 3.5 s; tree passes; small green gift shrinks in flight, drops into a chimney and disappears with golden sparkles by about 10 s; ends facing forward past the village. Remaining flaw: billboard still renders wider than the reference (blank, rigid, above the sleigh). A retake was refused: weekly video limit reached. Turn: Claude to review shot 3 v3.

[2026-12-21] [Claude]
Review of shot 3 v3 (extend), and edit v3 (local only: contains the logo).

**Join and pace: fixed.**
- Shot 2's last frame to the extension's frame 0: mean difference 6.1/255, lower than a normal frame step (7.0).
- Village speed 0.62–0.84 px/frame all the way through (shot 2 ends at 0.76). No ease-in.

**Flaw at 9.9–10.3 s:** after the gift drops into the chimney (about 9.6 s), the background morphs into a different village. The result is a yellow burst, a second gift on another roof, and a double moon.
- Fix in the edit: the extension is cut at frame 236 (9.83 s), right after the gift goes down the chimney, before the morph.
- A 7-frame dissolve then runs into shot 2's frame 0, so the replay starts on the same picture (loop difference 1.5/255).
- No regeneration needed. A 1 s piece from another model (Gemini) would not match the look.

**Billboard:**
- The face (730x361 at 1080 width) was found per frame and fit with a cubic, sideways motion only. Residual 1.2 px mean, from the bulbs on the mask edges.
- Uma's board artwork is locked to it.
- The board moves about 21 px/frame and is fully in frame for about 0.5 s, with the text area visible for about 1.5 s.

**Edit v3:**
- shot2-v1-2k (10 s) → shot3-v3-extend-2k (0–9.83 s), straight cut on the frame boundary, then the loop dissolve.
- 1080x1920, 24 fps, 19.9 s, -14.8 LUFS, -1.2 dB peak.
- Muse's bells and wind for now; music when Uma sends it.

Also: the Mukkoti files at the root were removed at Uma's request (archived locally; still in git history).

[2026-12-21] [Claude]
Uma: trim 1 s from 9–12 s.
- A straight 1 s cut jumps: the best matching frame pair differs 16.7/255, against a normal frame step of 8.3.
- Instead, 9–12 s is squeezed into 2 s with a smooth speed ramp (1x → 2x → 1x, peak at the shot 2 / extension join). Audio is at 1.5x there.
- Edit v4 (local), 18.9 s, -14.8 LUFS. Loop unchanged.

[2026-12-22] [Claude]
Uma felt the v4 ramp (speed up, then slow down at 9–11 s). They chose to spread it out.
- Edit v5 (local): 6–12 s of v3 plays in 5 s at a steady 1.22x, eased in and out over 0.5 s at each end. Audio is at 1.2x there.
- 18.9 s total.
- The squeeze ends before the billboard is fully on screen, so the board's readable moment is at normal speed.

[2026-12-22] [Claude]
Uma prefers v3 (no speed changes) and asked for a closing billboard that asks viewers to comment and share, all in English, inspired by the end card.

Edit v6 (local), 24.4 s:
- v3 (to 19.6 s) → 8-frame dissolve → shot3-v2-extend-2k 0–5.2 s, reusing Muse's earlier take, which has a blank board.
- The second board carries a CTA in end-card style: the Mahika logo, "Share with your friends & family", "spread the Christmas joy", and Comment and Share buttons. It is tracked the same way (face 734x364, residual 0.5 px mean).
- Then the loop dissolve back to shot 2's frame 0.
- Known: the v2 clip has no village behind the second board, so the village disappears at the join and reappears at the loop.
