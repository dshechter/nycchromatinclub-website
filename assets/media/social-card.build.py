#!/usr/bin/env python3
"""Build the social sharing card at assets/media/sharing.png.

    python3 assets/media/social-card.build.py

The theme picks a share image in this order: a page's own featured image, then
`assets/media/sharing.*`, then a site logo, then the favicon. Event pages have
featured images, but every other page — the home page included — was falling
through to the 64px favicon SVG, which most platforms will not render at all.
This fills that slot for the whole site.

1200x630 is the size Open Graph consumers crop to. Built from the same two
assets as the hero, so a share card and the site look like the same place.

NOTE the filename. The theme globs `media/sharing.*`, so ANY file whose stem is
"sharing" is a candidate — naming this script sharing.build.py made Hugo publish
the script itself as the share image. Keep the script stem different from the
output's.

Requires pillow. Run hero-skyline.build.py first if the skyline has changed.
"""
import pathlib
from PIL import Image

W, H = 1200, 630
HERE = pathlib.Path(__file__).resolve().parent
bg_src = Image.open(HERE / "hero-skyline.jpg").convert("RGB")
lockup = Image.open(HERE / "logo" / "lockup-dark.png").convert("RGBA")

# Crop the hero to the card's aspect ratio from the bottom, where the skyline
# is, rather than scaling the whole thing and squashing it.
scale = W / bg_src.width
bg = bg_src.resize((W, int(bg_src.height * scale)), Image.LANCZOS)
card = bg.crop((0, bg.height - H, W, bg.height)) if bg.height >= H else bg.resize((W, H), Image.LANCZOS)

lw = int(W * 0.62)
lockup = lockup.resize((lw, max(1, int(lockup.height * lw / lockup.width))), Image.LANCZOS)
card = card.convert("RGBA")
card.alpha_composite(lockup, ((W - lw) // 2, (H - lockup.height) // 2 - 10))

out = HERE / "sharing.png"
card.convert("RGB").save(out, optimize=True)
print("wrote", out.name, card.size, out.stat().st_size, "bytes")
