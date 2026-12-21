# Shot 3 v1: Santa drives past the billboard, then the Christmas tree (9:16, 8 s)

**Image 1:** `assets/shot3-first-frame-v1.png`, built by Claude.
- **Plate:** Uma's plate `assets/board-plate-v1.png`, with the sparkle watermark inpainted.
- **Village lift:** 450 px, the same as v4.
- **Santa:** the same v4 composite (`tools/compose_frame.py 0.85 0.79 450 0.03`), so he matches shot 2 exactly.
- **Billboard position:** x 28–72% and y 37–51% of the frame, clear above the sleigh and outside the IG zones. Check image: `assets/shot3-first-frame-v1-ig-safezones.jpg`.

**The billboard stays blank.** Claude adds "Merry Christmas" and the Mahika logo in post by following the board. Muse must not write anything on it.

**Generate:**
- 9:16, 8 s.
- Image 1 = `assets/shot3-first-frame-v1.png`.
- Output to `christmas/outputs/shot3-v1.mp4`.

## Prompt

```text
Image 1 is the first frame. One continuous shot, no cuts, 8 seconds, real time. A Christmas night in a 3D animated film; do not render it as live action or photoreal.

Keep exactly as in Image 1: the same Santa with a white beard and red suit, the same red sleigh with gold runners and pile of gifts, the same two reindeer with harness and gold bells, the same billboard, Christmas tree, houses and moon.

The camera travels level beside the sleigh at its exact speed and stays at the same distance, so Santa, the whole sleigh and both reindeer stay in the same place and fully in frame, while the world slides past from right to left: the fence at the bottom fast, the snowy field slowly, the billboard, the tree and the houses slowly; the moon and stars do not move. The ground stays flat. The reindeer keep galloping, bells shaking. The only light is the moon, the warm windows, the fairy lights and the star on the tree.

The billboard is a flat, rigid, blank cream-white rectangle in a gold frame with fairy lights. It stays perfectly straight and the same size, and nothing ever appears on its face.

0-4s: the billboard slides slowly to the left; Santa looks up at it, smiles and gives a small wave with one hand.
4-8s: the billboard leaves the frame on the left and the glowing Christmas tree with the gold star passes behind the sleigh, followed by a few more snowy houses with warm windows coming in from the right. Santa faces forward with both hands on the reins.

Snow falls gently throughout. No text, no letters, no logo. No slow motion.

Audio: sleigh bells in rhythm with the reindeer, soft hoof beats on snow, runners hissing, gentle wind. No music, no voices.
```

## Claude's checks on the result
- [ ] The billboard stays blank, rigid and rectangular. Claude tracks its corners.
- [ ] The billboard is fully in frame and readable for at least 2.5 s.
- [ ] The tree passes, and Santa stays the same size and inside the IG safe zones.
- [ ] Nothing is written anywhere.
