"""Create web-optimized, metadata-free copies of Nishant's illustrated portrait.

Source: source-images/nishant-illustrated.png (square, circular portrait on navy).
Outputs in assets/: avatar (WebP + JPG, 720px), small avatar (320px),
OG image (1200x630), favicon PNGs (32, 180, 192).
"""
from pathlib import Path
from PIL import Image, ImageDraw

ROOT = Path(__file__).parent
SRC = ROOT / "source-images" / "nishant-illustrated.png"
OUT = ROOT / "assets"
NAVY = (16, 24, 39)  # matches --bg #101827


def clean(im):
    c = Image.new("RGB", im.size)
    c.paste(im.convert("RGB"))
    return c


def sized(src, px):
    return clean(src.resize((px, px), Image.Resampling.LANCZOS))


def circle(src, px):
    im = src.resize((px, px), Image.Resampling.LANCZOS).convert("RGBA")
    big = px * 4
    mask = Image.new("L", (big, big), 0)
    # the glowing ring sits close to the edge; keep a hair of margin
    m = int(big * 0.01)
    ImageDraw.Draw(mask).ellipse((m, m, big - m, big - m), fill=255)
    im.putalpha(mask.resize((px, px), Image.Resampling.LANCZOS))
    return im


def main():
    src = Image.open(SRC).convert("RGB")
    for px, name in [(720, "nishant-avatar"), (320, "nishant-avatar-sm")]:
        im = sized(src, px)
        im.save(OUT / f"{name}.webp", "WEBP", quality=82, method=6)
        im.save(OUT / f"{name}.jpg", "JPEG", quality=84, optimize=True, progressive=True)
    og = Image.new("RGB", (1200, 630), NAVY)
    og.paste(sized(src, 600), (300, 15))
    og.save(OUT / "og-image.jpg", "JPEG", quality=84, optimize=True, progressive=True)
    for px, name in [(32, "favicon-32.png"), (180, "apple-touch-icon.png"), (192, "icon-192.png")]:
        circle(src, px).save(OUT / name, "PNG", optimize=True)


if __name__ == "__main__":
    main()
