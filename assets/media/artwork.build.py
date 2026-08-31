#!/usr/bin/env python3
"""Extract the two source art assets from the club's Save-the-Date PDF.

    python3 assets/media/artwork.build.py

Reads  assets/media/sources/save-the-date-2024.pdf
Writes assets/media/logo/lockup.png   (3888px, transparent, black wordmark)
       assets/media/skyline.png       (5100px, skyline over its reflection)

Everything else the site draws is derived from those two by lockup-dark.build.py
and hero-skyline.build.py, so this is the top of the chain: change the logo and
re-run this, then those.

Why a PDF and not a bitmap: in the flyer the wordmark is live Helvetica text and
the roundels are vector, so rendering the page at 900 dpi gives a far cleaner
master than any PNG the club has. The nucleosome and the skyline are the only
raster parts.

Requires pillow, numpy, scipy and pymupdf.
"""
import pathlib

import numpy as np
import pymupdf
from PIL import Image
from scipy import ndimage

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / "sources" / "save-the-date-2024.pdf"

# The lockup on page 1, in PDF points. Tight to the art: any slack shows up as
# transparent padding that then throws off the hero's optical alignment.
LOGO_RECT = pymupdf.Rect(285.5, 29.0, 596.5, 71.5)
LOGO_DPI = 900

# The skyline is placed as four stacked full-width bands plus a thin base
# strip, in this order down the page.
SKYLINE_XREFS = [13, 15, 17, 19, 21]


def build_lockup(doc):
    page = doc[0]
    tmp = pymupdf.open()
    p = tmp.new_page(width=LOGO_RECT.width, height=LOGO_RECT.height)
    p.show_pdf_page(pymupdf.Rect(0, 0, LOGO_RECT.width, LOGO_RECT.height),
                    doc, 0, clip=LOGO_RECT)
    pm = p.get_pixmap(dpi=LOGO_DPI)
    a = np.array(Image.frombytes("RGB", (pm.width, pm.height), pm.samples)).astype(int)

    black = (a.max(2) < 80) & ((a.max(2) - a.min(2)) < 32)
    white = a.min(2) > 238
    lab, n = ndimage.label(white)

    # Every white region is one of three things: the page behind the art, a
    # counter inside a black letter, or one of the white N/Y/C glyphs sitting
    # on a coloured disc. The first two have to become transparent — the
    # wordmark gets recoloured white later, and an opaque counter would then
    # show as a blob. The glyphs must stay. Tell them apart by what surrounds
    # them: a counter is ringed by black, a glyph by roundel colour.
    alpha = np.full(a.shape[:2], 255.0)
    for i in range(1, n + 1):
        comp = lab == i
        ring = ndimage.binary_dilation(comp, iterations=6) & ~comp
        if ring.sum() and black[ring].mean() > 0.4:
            alpha[comp] = 0
    alpha[lab == lab[0, 0]] = 0

    # Feather the halo the page background leaves behind, or the lockup gets a
    # bright fringe when it is composited onto the navy hero.
    lum = a.mean(2)
    halo = (alpha > 0) & ndimage.binary_dilation(alpha == 0, iterations=2) & (lum > 200)
    alpha[halo] = np.clip((255 - lum[halo]) / 55 * 255, 0, 255)

    out = HERE / "logo" / "lockup.png"
    Image.fromarray(np.dstack([a, alpha]).astype(np.uint8), "RGBA").save(out)
    print("wrote", out.relative_to(HERE.parent.parent), Image.open(out).size)


def build_skyline(doc):
    tiles = []
    for xref in SKYLINE_XREFS:
        px = pymupdf.Pixmap(doc, xref)
        if px.n - px.alpha > 3:
            px = pymupdf.Pixmap(pymupdf.csRGB, px)
        mode = "RGB" if px.n == 3 else "L"
        tiles.append(Image.frombytes(mode, (px.width, px.height), px.samples).convert("RGB"))

    width = max(t.width for t in tiles)
    canvas = Image.new("RGB", (width, sum(t.height for t in tiles)), (255, 255, 255))
    y = 0
    for t in tiles:
        if t.width != width:
            t = t.resize((width, int(t.height * width / t.width)), Image.LANCZOS)
        canvas.paste(t, (0, y))
        y += t.height

    out = HERE / "skyline.png"
    canvas.save(out, optimize=True)
    print("wrote", out.relative_to(HERE.parent.parent), canvas.size)


def main():
    if not SRC.exists():
        raise SystemExit(f"{SRC} missing")
    doc = pymupdf.open(SRC)
    build_lockup(doc)
    build_skyline(doc)
    doc.close()


if __name__ == "__main__":
    main()
