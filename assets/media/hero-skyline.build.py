#!/usr/bin/env python3
"""Build the home-page hero background from the club's own skyline art.

Run from the repo root:  python3 assets/media/hero-skyline.build.py
Requires: pillow, numpy.

Source is assets/media/skyline.png — the skyline exactly as it appears in the
club's printed flyers, lifted at 5100px wide from the 2024 Save-the-Date PDF.
An earlier version of this script recovered the skyline from the small logo
PNG instead, which meant masking the wordmark off and guessing where the art
ended; with the real art there is nothing to guess but the waterline.

The art is skyline-above / mirrored-reflection-below on white, with the club
wordmark sitting in the top right — it is baked into the artwork, not drawn
over it, in every PDF the club has published. The hero draws its own lockup on
top, so this masks that copy off; otherwise it ghosts through the background.
Both the wordmark and the waterline are located from the art rather than
hardcoded, so a re-export at a different size still works.
"""
from PIL import Image, ImageFilter
import numpy as np
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'skyline.png')
OUT = os.path.join(HERE, 'hero-skyline.jpg')

im = Image.open(SRC).convert('RGB')
a = np.array(im).astype(np.float32)
lum = a.mean(axis=2)
ink = (lum < 235).astype(np.float32)

# --- mask the wordmark baked into the top right -------------------------
# The skyline itself is drawn in flat mid greys, so within the masthead band
# anything strongly coloured (the roundels, the nucleosome) or near-black (the
# wordmark) belongs to the logo and nothing else does. Taking the union of both
# gives the whole lockup; keying on one roundel's colour finds only that
# roundel and leaves the rest of the word behind to ghost through the hero.
band = int(im.height * 0.20)
head = a[:band]
saturated = (head.max(axis=2) - head.min(axis=2)) > 40
near_black = head.mean(axis=2) < 70
logo = saturated | near_black
if logo.any():
    ly, lx = np.nonzero(logo)
    margin = max(2, int(im.width * 0.006))
    ink[: ly.max() + margin, max(0, lx.min() - margin): lx.max() + margin] = 0.0

rows = ink.sum(axis=1)
waterline = int(np.max(np.nonzero(rows > rows.max() * 0.80)))
ink[waterline + 2:, :] = 0.0

# Darker ink reads as the foreground skyline, lighter ink as the haze band of
# buildings behind it. Keeping them apart lets the hero hold depth instead of
# flattening into one silhouette.
depth = np.clip((235.0 - lum) / 235.0, 0, 1)
depth[ink == 0] = 0.0

ys, xs = np.nonzero(ink)
top, bot, left, right = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
sil = Image.fromarray((depth[top:bot, left:right] * 255).astype(np.uint8), 'L')

# --- compose -----------------------------------------------------------
W, H = 2400, 1100
grad = np.zeros((H, W, 3), dtype=np.uint8)
for y in range(H):
    t = y / (H - 1)
    # Stays dark all the way down: white type sits over the lower half of the
    # hero (lead paragraph, buttons, stats) and needs the contrast.
    grad[y, :, :] = [int(c0 + (c1 - c0) * t) for c0, c1 in zip((0, 18, 50), (0, 42, 96))]
bg = Image.fromarray(grad, 'RGB')

# Warm glow low-left, so the brand orange lives in the art and not only on
# the buttons sitting over it.
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((yy - H * 0.92) / (W * 0.42)) ** 2 + ((xx - W * 0.26) / (W * 0.42)) ** 2)
fall = np.clip(1.0 - d, 0, 1) ** 2
gp = np.zeros((H, W, 3), dtype=np.float32)
for i, c in enumerate((255, 102, 0)):
    gp[:, :, i] = fall * c * 0.26
bg = Image.fromarray(np.clip(np.array(bg).astype(np.float32) + gp, 0, 255).astype(np.uint8), 'RGB')

sh = int(sil.height * W / sil.width)
sk = sil.resize((W, sh), Image.LANCZOS)

# A dimmer, larger, offset copy behind the main skyline reads as haze.
mask2 = Image.new('L', (W, H), 0)
sk2 = sk.resize((int(W * 1.12), int(sh * 1.12)), Image.LANCZOS)
mask2.paste(sk2.point(lambda v: int(v * 0.10)), (-int(W * 0.09), H - int(sh * 1.12) - 30))
bg = Image.composite(Image.new('RGB', (W, H), (95, 140, 210)), bg,
                     mask2.filter(ImageFilter.GaussianBlur(2)))

mask = Image.new('L', (W, H), 0)
mask.paste(sk.point(lambda v: int(v * 0.30)), (0, H - sh))
bg = Image.composite(Image.new('RGB', (W, H), (120, 170, 235)), bg, mask)

bg.save(OUT, quality=88, optimize=True)
print('wrote', OUT, bg.size, '(waterline row', waterline, 'of', im.height, ')')
