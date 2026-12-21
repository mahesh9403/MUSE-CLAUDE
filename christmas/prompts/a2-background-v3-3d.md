# A2 v3: background plate, 3D look, LEVEL side-on lane (image)

**Why v3:** the v2 result is fine as a picture, but it can't be used for a side-tracking shot (Uma spotted the slope):
1. **The ground slopes and the scene looks into the distance.** The field rolls away from the camera, and the side fences are drawn in perspective (on an angle). When the camera tracks sideways, the world has to slide past **level**. On a slope, the model either tilts the sleigh, makes it drift up or down, or turns the move into a curve. The reference reel works because its road and fences run perfectly flat, side to side.
2. **It's still the painted 2D look**, not the 3D look of our Santa, so he would look pasted on.
3. **It has the sparkle watermark** at the bottom right again.

**Generate:**
- An image model, **9:16, 2K**, making 4.
- **Only Image 1** = `assets/santa-asset-v2-3d.png`, for the style.
- Do not give v0 as a reference this time: it pulls the result back to the 2D painting and the perspective layout.

## Prompt

```text
A vertical 9:16 still from a high-quality 3D animated feature film, in exactly the same 3D style, materials and soft lighting as Image 1. Do not show anything from Image 1 itself: no Santa, no sleigh, no reindeer, no gifts, no people, no animals.

Camera: looking straight from the side at eye level, perfectly level, like a stage set seen from the front. Everything is arranged in flat horizontal bands from left to right; nothing slopes and nothing goes into the distance at an angle.

Top half: a deep navy-blue night sky full of small twinkling stars and gently falling snowflakes. A large glowing pale-yellow full moon in the upper right. The upper middle of the sky is empty.

Middle band, far away: a small snowy village in one row along a flat horizon: cosy houses with thick snow on the roofs, warm orange light in the windows, a glowing paper Christmas star lantern at the front of each house, a small church with a tall spire and a glowing star on top, thin smoke from one chimney, snowy pine trees between the houses.

Lower third: a smooth snowy road that runs perfectly straight and level from the left edge to the right edge of the picture, parallel to the bottom of the frame, softly lit by the moon. Behind the road, a low snowy bank runs along it, also perfectly level.

Bottom band, close to the camera: a low wooden fence running straight from left to right, parallel to the frame, with snow-covered bushes in front of it, in soft blue shadow.

Colours: navy, blue and white, with warm yellow and orange only in the moon, the windows, the lanterns and the church star. No red anywhere.

No text, no letters, no logo, no watermark, no sparkle mark in any corner.
```

## Claude's checks
- [ ] The road, the bank behind it and the front fence are **all horizontal**. Claude measures this: the road edge should be within about 1–2° of level.
- [ ] It's the 3D look, matching Santa.
- [ ] The road is at about 60–75% of the picture's height.
- [ ] The moon is at the top right and the upper middle is empty.
- [ ] No red, and no watermark.
