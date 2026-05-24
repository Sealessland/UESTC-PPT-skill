from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "generated"
OUTPUT = ROOT / "assets" / "generated" / "base_template_radio_style_20260524.pptx"

TEMPLATE_WATERMARK = ASSETS / "template_watermark.png"
TEMPLATE_LINE3 = ASSETS / "template_line3.png"
TEMPLATE_COVER_TOP = ASSETS / "template_cover_top_faded.png"
TEMPLATE_COVER_BOTTOM = ASSETS / "template_cover_bottom_faded.png"
TEMPLATE_COVER_BRAND = ASSETS / "template_cover_brand.png"
TEMPLATE_MOTTO = ASSETS / "template_cover_title.png"

BG = RGBColor(255, 255, 255)
ACCENT = RGBColor(1, 92, 164)
TEXT = RGBColor(43, 52, 69)
MUTED = RGBColor(96, 106, 122)
LINE = RGBColor(188, 200, 218)
WHITE = RGBColor(255, 255, 255)


def set_slide_bg(slide) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = BG


def add_image(slide, path: Path, left: float, top: float, width: float, height: float | None = None) -> None:
    if height is None:
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width))
    else:
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width), height=Inches(height))


def add_text(slide, left: float, top: float, width: float, height: float, text: str, size: int = 18, bold: bool = False, color: RGBColor = TEXT, align=PP_ALIGN.LEFT) -> None:
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.TOP
    first = True
    for raw in text.split("\n"):
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        run = p.add_run()
        run.text = raw
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = color
        run.font.name = "Microsoft YaHei"


def add_panel(slide, left: float, top: float, width: float, height: float, fill_rgb=WHITE):
    shape = slide.shapes.add_shape(
        MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE,
        Inches(left),
        Inches(top),
        Inches(width),
        Inches(height),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_rgb
    shape.fill.transparency = 0.22
    shape.line.color.rgb = LINE
    shape.line.width = Pt(1.0)
    return shape


def add_cover_center_text(slide, left: float, top: float, width: float, height: float, text: str, size: int, color: RGBColor) -> None:
    box = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = 0
    tf.margin_right = 0
    tf.margin_top = 0
    tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = color
    run.font.name = "Microsoft YaHei"


def cover(prs: Presentation) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide)
    top_band = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.6))
    top_band.fill.solid()
    top_band.fill.fore_color.rgb = ACCENT
    top_band.line.fill.background()

    add_image(slide, TEMPLATE_COVER_TOP, 0.0, 0.48, 13.333, 2.01)
    add_image(slide, TEMPLATE_COVER_BOTTOM, 0.01, 6.25, 13.33, 1.27)
    add_image(slide, TEMPLATE_COVER_BRAND, 4.62, 1.07, 4.12, 0.94)
    add_image(slide, TEMPLATE_LINE3, 4.62, 7.0, 0.79, 0.17)
    add_image(slide, TEMPLATE_LINE3, 7.95, 7.14, 0.79, 0.17)
    add_cover_center_text(slide, -0.01, 2.56, 13.34, 1.87, "模板封面标题", 30, WHITE)

    rows = [
        (4.62, 3.90, 4.01, "汇报时间：YYYY/MM/DD"),
        (5.29, 4.96, 2.67, "汇报人：姓名"),
        (3.16, 5.91, 6.92, "小组成员：成员1 成员2 成员3"),
    ]
    for left, top, width, text in rows:
        box = slide.shapes.add_shape(MSO_AUTO_SHAPE_TYPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.5))
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.fill.transparency = 0.0
        box.line.color.rgb = ACCENT
        box.line.width = Pt(1.4)
        add_cover_center_text(slide, left + 0.03, top + 0.02, width - 0.06, 0.46, text, 20 if top < 5.5 else 18, ACCENT)


def build() -> None:
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    cover(prs)
    prs.save(OUTPUT)


if __name__ == "__main__":
    build()
