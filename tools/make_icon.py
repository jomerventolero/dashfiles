"""Builds crates/rf-app/assets/dashfiles.ico (and dashfiles.png) from the SVG logo.

Every icon size is rendered from vector (no downscaling): dashfiles.svg for 32 px and up,
dashfiles-small.svg (no glow / rim light, larger chevron) for 16–24 px, which is what the
taskbar and Explorer show. Uses cairosvg when available, or headless Chrome/Edge otherwise;
packing uses Pillow. Usage: python tools/make_icon.py
"""
import io
import os
import shutil
import subprocess
import tempfile

from PIL import Image

ASSETS = os.path.join(os.path.dirname(__file__), "..", "crates", "rf-app", "assets")
BIG = os.path.join(ASSETS, "dashfiles.svg")
SMALL = os.path.join(ASSETS, "dashfiles-small.svg")
SIZES = [16, 20, 24, 32, 40, 48, 64, 128, 256]
SMALL_MAX = 24


def try_cairosvg():
    try:
        import cairosvg
        return cairosvg
    except ImportError:
        return None


def browser():
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.exists(p):
            return p
    return shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")


def render_browser(svg_path, size, work, exe):
    """One size, rendered by the browser at exactly size x size, transparent."""
    page = os.path.join(work, f"icon-{size}.html")
    with open(svg_path, encoding="utf-8") as f:
        svg = f.read()
    svg = svg.replace("<svg ", f'<svg width="{size}" height="{size}" ', 1)
    with open(page, "w", encoding="utf-8") as f:
        f.write(f"<!doctype html><html><body style='margin:0;background:transparent'>{svg}</body></html>")
    out = os.path.join(work, f"icon-{size}.png")
    subprocess.run(
        [
            exe,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--user-data-dir={os.path.join(work, 'profile')}",
            "--default-background-color=00000000",
            f"--window-size={size},{size}",
            f"--screenshot={out}",
            "file:///" + page.replace("\\", "/"),
        ],
        check=True,
        capture_output=True,
    )
    return Image.open(out).convert("RGBA").crop((0, 0, size, size))


def main():
    cairo = try_cairosvg()
    if cairo is not None:
        images = [
            Image.open(io.BytesIO(cairo.svg2png(url=SMALL if s <= SMALL_MAX else BIG, output_width=s, output_height=s))).convert("RGBA")
            for s in SIZES
        ]
    else:
        exe = browser()
        if not exe:
            raise SystemExit("cairosvg or Chrome/Edge is needed to render the SVG")
        work = tempfile.mkdtemp(prefix="df-icon-")
        try:
            images = [render_browser(SMALL if s <= SMALL_MAX else BIG, s, work, exe) for s in SIZES]
        finally:
            shutil.rmtree(work, ignore_errors=True)

    biggest = images[-1]
    out = os.path.join(ASSETS, "dashfiles.ico")
    # each size is its own rendering (Pillow keeps appended images whose size matches)
    # plain BMP frames: every Windows API and tool reads them (some choke on PNG frames)
    biggest.save(out, sizes=[(s, s) for s in SIZES], append_images=images[:-1], bitmap_format="bmp")
    biggest.save(os.path.join(ASSETS, "dashfiles.png"))
    print("wrote", os.path.abspath(out))


if __name__ == "__main__":
    main()
