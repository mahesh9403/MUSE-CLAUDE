# Shot 1 v3: level flight straight across the centre of the moon (9:16, 5 s). ON HOLD until Uma decides

**Why v3:**
- **Uma on v2:** the diagonal dive does not convince. The physics feel off: the whole group slides down like a cut-out on a slope.
- **Claude's measurement:** the silhouette stays rigid and slides about 20% of the frame height down, with no banking and no change in the reindeers' effort. At about 4.25 s there is a flash where the moon's glow briefly brightens.
- **What looked natural in v1:** level flight with a galloping gallop. So v3 keeps v1's natural level flight and v2's framing (centred moon, whole group inside it). It drops the dive.
- **The landing is implied by the cut:** shot 2 opens with him driving on the ground.

**First frame:** `assets/shot1-first-frame-v3.png`.
- Moon centred, 62% of the frame width.
- The group is level, 70% of the moon's diameter, at moon-centre height, and starts at the left.
- Path check: `assets/shot1-v3-path-check.jpg`.

**Generate:** 9:16, 5 s, Image 1 = the v3 frame, output to `christmas/outputs/shot1-v3.mp4`.

## Prompt

```text
Image 1 is the first frame. One continuous shot, no cuts, 5 seconds, real time. A Christmas night in a 3D animated film; do not render it as live action or photoreal. The camera does not move; the whole moon stays in the centre of the frame the whole time and does not change in size or brightness.

Keep exactly as in Image 1: the huge full moon, the navy starry sky, and Santa in his sleigh with the gifts, pulled by two antlered reindeer, all one solid black silhouette. They stay pure black the whole time: no face, no colour, no detail ever appears on them. The only light is the moon.

0-3s: the sleigh and reindeer fly level from left to right straight across the middle of the moon, the reindeer galloping hard in the air with legs stretching and folding, the reins tight, the sleigh gently rising and dipping a little with each stride; at about 2 seconds the whole group is inside the bright disc.
3-5s: they fly on and leave the frame on the right at the same height. Only the moon and the stars remain.

Small snowflakes fall gently in front of the moon the whole time. No text, no letters, no logo. No slow motion.

Audio: sleigh bells coming closer and passing, a soft whoosh as the sleigh passes, gentle wind. No music, no voices.
```
