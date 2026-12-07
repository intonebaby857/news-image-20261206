#!/usr/bin/env python3
"""Build the magazine-cover entry image for the 6 December 2026 world news.

One hero photograph fills the whole 1024x1024 frame; a masthead sits at the
top and three headlines sit on a dark scrim at the bottom. Run from anywhere:
    python3 build_cover.py
writes entry.png next to this script.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SIZE = 1024
MARGIN = 48
BOTTOM_MARGIN = 84

WHITE = (255, 255, 255)
GOLD = (232, 184, 75)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")
SERIF_BOLD = FONT_DIR / "DejaVuSerif-Bold.ttf"
SANS_BOLD = FONT_DIR / "DejaVuSans-Bold.ttf"
SANS = FONT_DIR / "DejaVuSans.ttf"


def load_font(path, size):
    """TrueType font if the file exists, else PIL's built-in bitmap font."""
    if path.exists():
        return ImageFont.truetype(str(path), size)
    return ImageFont.load_default()


def draw_text_top(draw, x_left, y_top, text, font, fill):
    """Draw left-aligned text so its visible top sits at y_top; return bottom."""
    box = draw.textbbox((0, 0), text, font=font)
    draw.text((x_left - box[0], y_top - box[1]), text, font=font, fill=fill)
    return y_top + (box[3] - box[1])


def draw_text_centred_top(draw, y_top, text, font, fill):
    """Draw centred text so its visible top sits at y_top; return bottom."""
    box = draw.textbbox((0, 0), text, font=font)
    width = box[2] - box[0]
    x = (SIZE - width) // 2 - box[0]
    draw.text((x, y_top - box[1]), text, font=font, fill=fill)
    return y_top + (box[3] - box[1])


def draw_tracked_centred(draw, y_top, text, font, fill, tracking):
    """Draw centred, letter-spaced text; return its visible bottom."""
    widths = [font.getlength(ch) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (SIZE - total) / 2
    bottom = y_top
    for ch, w in zip(text, widths):
        box = draw.textbbox((0, 0), ch, font=font)
        draw.text((x - box[0], y_top - box[1]), ch, font=font, fill=fill)
        bottom = max(bottom, y_top + (box[3] - box[1]))
        x += w + tracking
    return bottom


def hero_cover():
    """Hero photo centre-cropped to a square and scaled to the full frame."""
    photo = Image.open(HERE / "hero.png").convert("RGB")
    w, h = photo.size
    side = min(w, h)
    left = (w - side) // 2
    top = (h - side) // 2
    photo = photo.crop((left, top, left + side, top + side))
    return photo.resize((SIZE, SIZE), Image.LANCZOS)


def add_scrim(base):
    """Dark gradient over the lower 45%: transparent at top, near-black at bottom."""
    overlay = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    ink = ImageDraw.Draw(overlay)
    top = int(SIZE * 0.55)
    for y in range(top, SIZE):
        alpha = int(215 * (y - top) / (SIZE - top))
        ink.line([(0, y), (SIZE, y)], fill=(0, 0, 0, alpha))
    return Image.alpha_composite(base.convert("RGBA"), overlay)


def main():
    image = add_scrim(hero_cover())
    draw = ImageDraw.Draw(image)

    serif_big = load_font(SERIF_BOLD, 66)
    sans_date = load_font(SANS, 21)
    sans_kicker = load_font(SANS_BOLD, 20)
    serif_lead = load_font(SERIF_BOLD, 38)
    sans_sub = load_font(SANS, 24)
    serif_head = load_font(SERIF_BOLD, 34)

    # Masthead: serif title, letterspaced date, thin rule.
    y = draw_text_centred_top(draw, 39, "THE WORLD", serif_big, WHITE)
    y = draw_tracked_centred(draw, y + 23, "SUNDAY 6 DECEMBER 2026",
                             sans_date, WHITE, 6)
    rule_y = y + 21
    draw.line([(512 - 90, rule_y), (512 + 90, rule_y)], fill=WHITE, width=2)

    # Headline block, anchored to the bottom margin.
    items = [
        ("text", "LEAD \u2014 UNITED STATES \u2022 5 DEC 2026", sans_kicker, GOLD, 18),
        ("text", "Firing squad executes Fort Hood gunman", serif_lead, WHITE, 11),
        ("text", "First US military execution in 65 years", sans_sub, WHITE, 12),
        ("line", None, None, None, 20),
        ("text", "ASIA \u2022 5 DEC", sans_kicker, GOLD, 11),
        ("text", "Eight killed at Reko Diq mine", serif_head, WHITE, 17),
        ("text", "MIDDLE EAST \u2022 5 DEC", sans_kicker, GOLD, 12),
        ("text", "Gaza braces for a new storm", serif_head, WHITE, 0),
    ]
    block_h = 0
    for item in items:
        if item[0] == "line":
            block_h += 2 + item[4]
        else:
            box = draw.textbbox((0, 0), item[1], font=item[2])
            block_h += (box[3] - box[1]) + item[4]

    y = SIZE - BOTTOM_MARGIN - block_h
    for item in items:
        if item[0] == "line":
            draw.line([(MARGIN, y), (SIZE - MARGIN, y)], fill=WHITE, width=2)
            y += 2 + item[4]
        else:
            _, text, font, fill, gap = item
            y = draw_text_top(draw, MARGIN, y, text, font, fill)
            y += gap

    image.convert("RGB").save(HERE / "entry.png")
    print("wrote", HERE / "entry.png")


if __name__ == "__main__":
    main()
