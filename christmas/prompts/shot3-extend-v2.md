# Shot 3 v2: extend shot 2 past the billboard and the tree, a second gift, then back to the village (9:16, extend 12 s)

**Why v2:** Uma's notes on edit v2.
- Shot 3 v1 felt like a cut. It was generated from a separately built first frame: a different village, a bigger sleigh, and a background about 6x faster than shot 2. Measured on the village band: shot 2 ends at 0.76 px/frame; shot 3 v1 runs at 1.2–4.6.
- The reel must look like ONE continuous video that loops: the end should lead straight back into the start of shot 2.

**Settings:**
- **Mode: `video_extend`.** Single video reference = `outputs/shot2-v1.mp4`, the 720p original, not the 2K. It starts from shot 2's real last frame, so the same Santa, sleigh, village and speed carry on.
- 9:16. **New part: 12 s.** (Uma added a second gift throw after the tree.)
- No image references on this attempt (it's untested whether extend accepts them).
- Output: `christmas/outputs/shot3-v2-extend.mp4`.

**Then upscale:**
- Upscale the extension to 2K with **the same settings used for `shot2-v1-2k.mp4`**, so both halves match.
- Output: `christmas/outputs/shot3-v2-extend-2k.mp4`.

**Muse, before pushing, please check and log:**
1. **Join:** frame 0 of the extension vs the last frame of shot2-v1. Same Santa, sleigh size and position, same village, and no jump.
2. **Pace:** the world must not stop and restart at the start of the extension.
3. **End frame vs frame 0 of shot2-v1** (the loop): the same village with the church on the left/middle and the moon top right, with the sleigh in the same place.

## Prompt

```text
Continue the video exactly as it is, with no cut: the same Santa with a white beard and red suit, the same red sleigh with gold runners and pile of gifts, the same two reindeer with harness and gold bells, the same snowy night, moon and stars, the same 3D animated film look. Do not render it as live action or photoreal.

The camera keeps travelling level beside the sleigh at exactly the same speed as before and stays at the same distance, so Santa, the whole sleigh and both reindeer stay in the same place in the frame and the same size, fully in frame, for the whole clip. The world keeps sliding past from right to left at the same speeds as before: the fence at the bottom fast, the snowy field slowly, the far village very slowly; the moon does not move. The sleigh never slows down or stops. The ground stays flat. The only light is the moon, the warm windows, the fairy lights and the star on the tree.

0-1s: everything carries on exactly as in the last moment of the video.
1-5s: a large billboard standing on two wooden posts in the snow just behind the sleigh's path, closer than the village, slides in from the right and passes behind the sleigh. It is a flat, rigid, blank cream-white rectangle in a gold frame lined with small warm bulbs, facing the camera squarely; it stays perfectly straight and the same size, and nothing ever appears on its face. As it passes, Santa looks up at it, smiles and gives a small wave with one hand.
5-7s: the billboard leaves the frame on the left; a tall snowy Christmas tree with coloured lights and a glowing gold star on top passes behind the sleigh. Santa puts both hands back on the reins.
7-10s: the snowy village with warm windows and the small church with a star on its spire comes back into view behind the sleigh, the moon high on the right, exactly like the village at the start of the video. Santa picks a small green gift box with a gold bow from the top of the pile and tosses it high towards the village; it arcs down into a snowy chimney and a small puff of golden sparkles rises from it.
10-12s: Santa faces forward with both hands on the reins, as at the start. The clip ends with the sleigh still riding at the same speed past the village.

Snow falls gently throughout. No text, no letters, no logo anywhere. No slow motion.

Audio: sleigh bells in rhythm with the reindeer, soft hoof beats on snow, runners hissing, gentle wind, the same as before; a whoosh as the gift is thrown and a soft chime when it lands. No music, no voices.
```

## Claude's checks on the result
- [ ] Join: no visible jump at shot 2's last frame, and the pace on the village band stays about 0.7–1 px/frame with no ease-in.
- [ ] The billboard stays blank, rigid and square-on, and is readable for at least 2.5 s. Claude re-tracks it on the 2K clip.
- [ ] The tree passes, and Santa keeps the same size and position.
- [ ] Second gift: it leaves his hand, lands in a chimney with sparkles, and Santa is back to both hands on the reins by 10–12 s.
- [ ] The last 2 s look like shot 2's first frame, so the replay join is invisible.
- [ ] Nothing is written anywhere.
