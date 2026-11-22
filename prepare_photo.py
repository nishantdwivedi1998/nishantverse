"""Create web-optimized, EXIF-stripped copies of Nishant's photo."""
from pathlib import Path
from PIL import Image

SRC = Path("/workspace/nishant-website-inputs/photo.jpg")
OUT = Path(__file__).parent / "assets"

def save_clean(im: Image.Image, path: Path, max_w=None, quality=82):
    im = im.convert("RGB")
    if max_w and im.width > max_w:
        height = round(im.height * max_w / im.width)
        im = im.resize((max_w, height), Image.Resampling.LANCZOS)
    clean = Image.new("RGB", im.size)
    clean.paste(im)
    path.parent.mkdir(parents=True, exist_ok=True)
    clean.save(path, format="JPEG", quality=quality, optimize=True, progressive=True)

def main():
    src = Image.open(SRC).convert("RGB")
    save_clean(src.crop((455, 0, 1131, 845)), OUT / "nishant-portrait.jpg", max_w=800)
    save_clean(src.crop((250, 0, 1300, 845)), OUT / "nishant.jpg", max_w=1200)

if __name__ == "__main__":
    main()
