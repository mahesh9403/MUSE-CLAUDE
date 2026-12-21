# Shot 1 v2: the silhouette lands diagonally across a centred moon (9:16, 5 s)

**Why v2 (Uma's notes on v1):**
- The moon sat too high, and the silhouette was too big. It was 62% of the frame width against a 48% moon, so the whole sleigh and both reindeer were never inside the moon together.
- Santa flew dead level. QA measured 0% descent, although v1 asked for "gliding slightly downward".
- Uma wants him to come down on a slant, as if he is landing.

**What changed:**
- **New first frame:** `assets/shot1-first-frame-v2.png`.
  - The moon is centred: x 50%, y 42%, 62% of the frame width.
  - The silhouette is 70% of the moon's diameter, so the whole group fits inside the disc. It is tipped nose-down by 12°.
  - It starts at the top left, fully in frame.
  - Path check: `assets/shot1-v2-path-check.jpg` shows the start, mid and exit positions, with the IG safe zones in red.
- **Motion beats only:** they now ask for a clear diagonal drop of about 40% of the frame height. Every other line is the same as v1.

**Generate:**
- 9:16, 5 s.
- Image 1 = `assets/shot1-first-frame-v2.png`.
- Output to `christmas/outputs/shot1-v2.mp4`.

## Prompt

```text
Image 1 is the first frame. One continuous shot, no cuts, 5 seconds, real time. A Christmas night in a 3D animated film; do not render it as live action or photoreal. The camera does not move; the whole moon stays in the centre of the frame the whole time.

Keep exactly as in Image 1: the huge full moon, the navy starry sky, and Santa in his sleigh with the gifts, pulled by two antlered reindeer, all one solid black silhouette. They stay pure black the whole time: no face, no colour, no detail ever appears on them. The only light is the moon.

0-1s: from the top left, the sleigh and reindeer dive down on a steep diagonal, reindeer first and lower than the sleigh, galloping in the air, the reins tight.
1-3s: still descending, they cross the middle of the moon; the whole sleigh and both reindeer are inside the bright disc together.
3-5s: they keep coming down and leave the frame at the lower right, well below the moon, about four tenths of the frame height lower than where they started. Only the moon and the stars remain.

Snowflakes fall gently in front of the moon the whole time. No text, no letters, no logo. No slow motion.

Audio: sleigh bells coming closer and passing, a soft whoosh as the sleigh passes, gentle wind. No music, no voices.
```

## Claude's checks on the result
- [ ] The silhouette descends at least 30% of the frame height from entry to exit (v1: 0%).
- [ ] At about 2 s the whole group is inside the moon.
- [ ] It stays black: mean luma under 20 over the moon.
- [ ] The moon does not move or change size.
