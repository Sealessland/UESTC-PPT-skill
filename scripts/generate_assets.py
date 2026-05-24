from __future__ import annotations

from pathlib import Path
from zipfile import ZipFile

from PIL import Image


ROOT = Path(__file__).resolve().parent.parent
GENERATED = ROOT / "assets" / "generated"
REFERENCE_PPT = Path("/home/sealessland/Downloads/最新无线电汇报.pptx")


def ensure_dirs() -> None:
    GENERATED.mkdir(parents=True, exist_ok=True)


def extract_template_assets() -> None:
    if not REFERENCE_PPT.exists():
        return
    mapping = {
        "ppt/media/image4.png": GENERATED / "template_cover_brand.png",
        "ppt/media/image5.png": GENERATED / "template_cover_title.png",
        "ppt/media/image6.png": GENERATED / "template_line3.png",
        "ppt/media/image7.png": GENERATED / "template_watermark.png",
        "ppt/media/image8.png": GENERATED / "template_footer_band.png",
        "ppt/media/image1.jpeg": GENERATED / "template_cover_bottom_photo.jpeg",
        "ppt/media/image2.png": GENERATED / "template_cover_top_photo.png",
    }
    with ZipFile(REFERENCE_PPT) as zf:
        for src, dst in mapping.items():
            dst.write_bytes(zf.read(src))


def build_faded_cover_assets() -> None:
    top_src = GENERATED / "template_cover_top_photo.png"
    bottom_src = GENERATED / "template_cover_bottom_photo.jpeg"
    top_out = GENERATED / "template_cover_top_faded.png"
    bottom_out = GENERATED / "template_cover_bottom_faded.png"

    if not top_src.exists() or not bottom_src.exists():
        raise FileNotFoundError(
            "template cover source assets are missing; provide the reference PPT or restore tracked assets"
        )

    with Image.open(top_src).convert("RGB") as img:
        w, h = img.size
        cropped = img.crop((0, int(h * 0.09614), w, int(h * (1.0 - 0.63164))))
        faded = Image.blend(cropped, Image.new("RGB", cropped.size, "white"), 0.69)
        faded.save(top_out)

    with Image.open(bottom_src).convert("RGB") as img:
        w, h = img.size
        cropped = img.crop((0, int(h * 0.36056), w, int(h * (1.0 - 0.47056))))
        faded = Image.blend(cropped, Image.new("RGB", cropped.size, "white"), 0.76)
        faded.save(bottom_out)


def main() -> None:
    ensure_dirs()
    extract_template_assets()
    build_faded_cover_assets()


if __name__ == "__main__":
    main()
