"""Build the dark-background version of the club lockup.

    python3 assets/media/logo/lockup-dark.build.py

Reads  assets/media/logo/lockup.png   (the master: full colour, black wordmark,
                                       transparent ground, 3888px wide)
Writes assets/media/logo/lockup-dark.png

The master is the logo exactly as designed, which assumes a white page. Two
things have to change before it can sit on the navy hero:

  1. The wordmark is black, so it is recoloured to white. Only near-neutral
     dark pixels are touched, which leaves the nucleosome's blue core and the
     navy roundel alone.

  2. The "C" roundel is #003884 — the same navy as the hero behind it, so the
     disc disappears and only its white letter is left floating while the
     orange "N" and grey "Y" keep their discs. It is lifted to a lighter tint
     of the same hue so all three roundels read as one set. Set LIFT_C = False
     to keep the exact brand navy instead.

Re-run this whenever the master changes. Requires pillow, numpy and scipy.
"""
import pathlib
import numpy as np
from PIL import Image
from scipy import ndimage

LIFT_C = True
C_LIFTED = (47, 116, 205)          # #2F74CD — #003884 lifted, same hue family

here = pathlib.Path(__file__).parent
src = np.array(Image.open(here / "lockup.png").convert("RGBA")).astype(int)
rgb, alpha = src[..., :3], src[..., 3]
opaque = alpha > 8

# The wordmark: near-neutral and dark. The nucleosome's blues are far too
# saturated to match, and the navy roundel is much lighter than the cut-off.
wordmark = (rgb.max(2) < 80) & ((rgb.max(2) - rgb.min(2)) < 32) & opaque
out = src.copy()
for c in range(3):
    out[..., c] = np.where(wordmark, 255, out[..., c])

if LIFT_C:
    # Locate the navy disc rather than hardcoding it, so the script survives a
    # re-export of the master at another size. It is the navy blob in the
    # roundels, which occupy the left third of the lockup.
    left = np.zeros(alpha.shape, bool)
    left[:, : int(alpha.shape[1] * 0.32)] = True
    navy = (rgb[..., 0] < 80) & (abs(rgb[..., 1] - 56) < 60) & (abs(rgb[..., 2] - 132) < 60) & opaque & left
    ys, xs = np.where(navy)
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    r = (xs.max() - xs.min()) / 2
    yy, xx = np.mgrid[0 : alpha.shape[0], 0 : alpha.shape[1]]
    disc = ((xx - cx) ** 2 + (yy - cy) ** 2) <= (r + 6) ** 2
    target = (rgb[..., 0] < 95) & (abs(rgb[..., 2] - 132) < 75) & opaque & disc
    for c, v in enumerate(C_LIFTED):
        out[..., c] = np.where(target, v, out[..., c])
    print(f"lifted the C roundel at ({cx:.0f},{cy:.0f}) r={r:.0f}")

dst = here / "lockup-dark.png"
Image.fromarray(out.astype(np.uint8), "RGBA").save(dst)
print("wrote", dst.name, Image.open(dst).size)
