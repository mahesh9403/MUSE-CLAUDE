# A1: Santa asset on its own (image edit, v1)

**Why separate:** Uma's idea is the character first, then the background.
- The same Santa, sleigh and reindeer go into both shots.
- Claude can turn the cut-out into the black silhouette for shot 1 (moon crossing) without generating anything new.
- Claude places the figure in the frame itself.

**Source:** `assets/santa-scene-v0.png` (Uma's first generation). Its Santa, sleigh, reindeer and gift pile are the design we keep.

**Generate:**
- An image-edit model (Nano Banana Pro or similar), with **santa-scene-v0.png as Image 1**.
- **16:9 or 3:2 landscape** (the group is wide), 2K.
- Make 4 and pick 1.

## Prompt

```text
Image 1 shows Santa Claus in a red sleigh pulled by two reindeer. Keep the same Santa, the same red sleigh with curled gold runners, the same two brown reindeer with the same harness and reins, and the same pile of wrapped gifts, in exactly the same hand-drawn storybook style, outlines and colours.

Show only them, alone on a plain flat pure white background, with nothing else: no snow on the ground, no fence, no houses, no sky, no shadow on the ground.

View them exactly from the side, facing right, all level on one line: the sleigh at the left, both reindeer in front at the right in mid-leap. Santa sits upright holding the reins and looks ahead. The top gift on the pile is tilted over the back edge, about to fall off, still touching the pile.

The whole group fits inside the frame with a small white margin on every side. Nothing is cut off.

No text, no letters, no logo, no watermark, no sparkle mark in any corner.
```

## Claude's checks
- [ ] It's the same Santa as v0 (face, beard, suit) and the same sleigh and gifts.
- [ ] Two reindeer, eight legs in total, the harness is clear and the reins reach Santa's hands.
- [ ] The background is flat white with no ground shadow (so the cut-out is clean).
- [ ] Nothing is cropped, and there is **no watermark**. v0 has a small sparkle mark at the bottom right, so it must not be in the final.
