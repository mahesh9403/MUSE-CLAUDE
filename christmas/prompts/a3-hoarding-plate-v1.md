# A3 v1: shot 3 background plate. Billboard, then a Christmas tree, on the same level lane (image)

**Uma's idea (shot 3, a new shot after shot 2):** Santa keeps driving. On his way he passes a large billboard that says "Merry Christmas", with the Mahika logo beside it. A little further on there is a snowy Christmas tree with a glowing star on top.

**How we build it:**
1. Uma generates this plate. Image 1 = `assets/background-v3-clean.png`, so it is the same place, the same 3D look and the same heights for the road, bank and fence.
2. **The billboard face is left blank on purpose.** An image or video model cannot draw our logo cleanly, and the lettering wobbles once it moves. Claude adds "Merry Christmas" and the real Mahika logo in post. The board is flat and faces the camera, so it only slides sideways and is easy to follow frame by frame.
3. Claude places the same v4 Santa on it with `tools/compose_frame.py` (same size and position as shot 2). That becomes Image 1 of shot 3 for Muse.
4. Shot 2 and shot 3 are joined with a short dissolve.

**Generate:**
- Image model, 9:16, 2K, make 4.
- Image 1 = `assets/background-v3-clean.png`.

## Prompt

```text
A vertical 9:16 still from the same 3D animated film as Image 1: the same place a little further along the same road, in exactly the same 3D style, colours and moonlight. Keep exactly as in Image 1: the camera height and angle, the night sky with stars, the full moon in the same place at the upper right, the straight level snowy road, the low snowy bank behind it and the wooden fence with snowy bushes along the bottom, all at the same heights in the picture. Everything is in flat horizontal bands, perfectly level, seen straight from the side.

In the middle band, standing on the snowy bank behind the road, from left to right:
- on the far left, the end of the village: two small snowy houses with warm orange windows and a glowing paper Christmas star lantern;
- in the centre, one large roadside billboard on two dark wooden posts, facing the camera perfectly straight on, not turned or tilted. The board is wide, about two thirds of the picture width, with a perfectly blank plain cream-white face, a thin gold frame, a line of small warm fairy lights along its edges and a little snow on its top edge;
- on the right, a tall snow-covered pine Christmas tree with warm golden fairy lights wound around it, a few red and gold baubles, and a big bright glowing gold star on the top.

The bottom of the billboard and the base of the tree stand on the bank behind the road. Their upper parts rise into the sky band, below the moon.

Colours: navy, blue and white, with warm gold and orange only in the moon, the windows, the lanterns, the fairy lights and the star.

The billboard face stays completely empty: no text, no letters, no logo, no picture on it. No text anywhere, no watermark, no sparkle mark in any corner. No people, no animals, no Santa, no sleigh.
```

## Claude's checks
- [ ] The road, bank and fence are at the same heights as in `background-v3-clean.png` (measured) and level to within about 1–2°.
- [ ] The billboard faces straight on, is a clean rectangle, and is blank.
- [ ] The billboard and the star on the tree are above where Santa will sit (runners at 79% of the height). Claude lifts the middle band as in v4 if needed.
- [ ] The moon matches shot 2, and there is no watermark.
