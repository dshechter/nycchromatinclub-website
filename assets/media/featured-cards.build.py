#!/usr/bin/env python3
"""Build the event card images at content/events/<slug>/featured.png.

    hugo                                     # once, so the Inter woff2 exists
    python3 assets/media/featured-cards.build.py

Rendered through headless Chromium rather than drawn with Pillow, so the cards
are set in the site's own Inter instead of whatever face happens to be
installed. Pass the browser with --chrome, or set CHROME.

Re-running this rewrites every card, and a different Chromium build hints text
slightly differently, so the PNGs churn even when nothing about them changed.
If you only meant to add or edit one card, `git checkout --` the others back.

The cards live beside the event pages they belong to, which is why the outputs
are not next to this script; the template is assets/media/featured-card.build.html.

Card wording deliberately avoids ordinals ("Symposium 2025", not "2nd Annual
Symposium") to match the rest of the site.
"""
import argparse
import os
import pathlib
import shutil
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TEMPLATE = ROOT / "assets/media/featured-card.build.html"
LOGO = ROOT / "assets/media/logo/nyc-chromatin-club.png"
FONT = ROOT / "public/dist/font/Inter.var.woff2"

CARDS = [
    ("symposium-2024", "Symposium 2024", "July 12, 2024 &nbsp;·&nbsp; Icahn School of Medicine at Mount Sinai"),
    ("symposium-2025", "Symposium 2025", "July 15, 2025 &nbsp;·&nbsp; Albert Einstein College of Medicine"),
    ("symposium-2026", "Symposium 2026", "July 21, 2026 &nbsp;·&nbsp; Columbia University"),
    # No date or venue yet. The card still has to exist: it is the event's
    # share image as well as its listing thumbnail, and 2027 was the only
    # symposium without one.
    ("symposium-2027", "Symposium 2027", "Summer 2027 &nbsp;·&nbsp; Date and venue to be announced"),
]


def find_chrome(explicit):
    if explicit:
        return explicit
    for c in (os.environ.get("CHROME"),
              "/opt/pw-browsers/chromium-1194/chrome-linux/chrome",
              shutil.which("chromium"), shutil.which("google-chrome")):
        if c and pathlib.Path(c).exists():
            return c
    raise SystemExit("no Chromium found — pass --chrome /path/to/chrome")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chrome")
    args = ap.parse_args()
    chrome = find_chrome(args.chrome)

    if not FONT.exists():
        raise SystemExit(f"{FONT} missing — run `hugo` once first so the theme's Inter is extracted")

    tpl = TEMPLATE.read_text()
    for slug, title, subtitle in CARDS:
        out = ROOT / "content/events" / slug / "featured.png"
        html = (tpl.replace("__TITLE__", title)
                   .replace("__SUBTITLE__", subtitle)
                   .replace("__LOGO__", LOGO.as_uri())
                   .replace("__FONT__", FONT.as_uri()))
        with tempfile.TemporaryDirectory() as td:
            page = pathlib.Path(td) / "card.html"
            page.write_text(html)
            subprocess.run([chrome, "--headless", "--no-sandbox", "--disable-gpu",
                            "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--window-size=1600,900",
                            f"--screenshot={out}", page.as_uri()],
                           check=True, capture_output=True)
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
