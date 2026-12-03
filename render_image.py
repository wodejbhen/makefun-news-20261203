"""Build-time renderer for the news infographic.

Generates image.png (1024x1024, deterministic) from the NEWS list below.
This script is NOT run by the make.fun grader -- it runs once, here, with
Pillow installed. The submitted program (main.py) only copies image.png
to the output directory using the standard library, so it runs in the
grader's bare Python image with no network.

Run: python3 render_image.py   (from this directory)
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 36
NAVY = (20, 33, 61)
NAVY_LIGHT = (32, 52, 92)
GOLD = (201, 162, 39)
BG = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 24, 24)
MUTED = (96, 96, 96)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


NEWS = [
    {
        "num": "1",
        "kicker": "WAR IN UKRAINE",
        "color": (180, 35, 24),
        "headline": "Russian strikes kill at least 25 across Ukraine",
        "detail": "Drone and missile attacks hit Kyiv; the German embassy was damaged.",
        "tag": "KYIV",
    },
    {
        "num": "2",
        "kicker": "WALL STREET",
        "color": (29, 111, 66),
        "headline": "Warren Buffett dies at 96",
        "detail": "The legendary investor, Berkshire Hathaway's chief, dies at 96.",
        "tag": "OMAHA",
    },
    {
        "num": "3",
        "kicker": "WASHINGTON",
        "color": (91, 76, 173),
        "headline": "Senate votes to force release of Epstein files",
        "detail": "Senators pass the transparency bill unanimously; it now goes to Trump.",
        "tag": "U.S. SENATE",
    },
    {
        "num": "4",
        "kicker": "BEIJING",
        "color": (183, 121, 31),
        "headline": "Xi and Kim pledge closer ties",
        "detail": "North Korea's leader meets Xi in Beijing on his first state visit.",
        "tag": "CHINA",
    },
    {
        "num": "5",
        "kicker": "TECH",
        "color": (11, 95, 165),
        "headline": "Nvidia chief grilled over chips reaching China",
        "detail": "Jensen Huang faces U.S. lawmakers after hours of closed testimony.",
        "tag": "WASHINGTON",
    },
    {
        "num": "6",
        "kicker": "GLOBAL HEALTH",
        "color": (122, 59, 6),
        "headline": "First Ebola vaccine of its kind tested in Congo",
        "detail": "Testing under way in Bunia against the Bundibugyo strain; 6,000+ have died.",
        "tag": "DR CONGO",
    },
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # Header
    d.rectangle([0, 0, W, 168], fill=NAVY)
    d.rectangle([0, 168, W, 174], fill=GOLD)
    f_title = font(FONT_BOLD, 58)
    f_sub = font(FONT_REG, 26)
    d.text((MARGIN, 30), "THE WORLD IN ONE IMAGE", font=f_title, fill=(255, 255, 255))
    d.text(
        (MARGIN, 108),
        "Thursday, 3 December 2026  —  six stories that defined the day",
        font=f_sub,
        fill=(205, 210, 225),
    )

    # Grid: 2 cols x 3 rows
    cols, rows = 2, 3
    gap = 16
    grid_top = 196
    grid_bottom = 950
    cw = (W - 2 * MARGIN - (cols - 1) * gap) // cols
    ch = (grid_bottom - grid_top - (rows - 1) * gap) // rows

    f_num = font(FONT_BOLD, 44)
    f_kick = font(FONT_BOLD, 20)
    f_head = font(FONT_BOLD, 29)
    f_det = font(FONT_REG, 21)
    f_tag = font(FONT_BOLD, 17)

    for i, s in enumerate(NEWS):
        r, c = divmod(i, cols)
        x0 = MARGIN + c * (cw + gap)
        y0 = grid_top + r * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=(220, 214, 200), width=2)
        d.rectangle([x0, y0, x1, y0 + 8], fill=s["color"])
        # number badge
        bx, by = x0 + 18, y0 + 26
        d.ellipse([bx, by, bx + 56, by + 56], fill=s["color"])
        num_w = d.textlength(s["num"], font=f_num)
        d.text((bx + (56 - num_w) / 2, by + 2), s["num"], font=f_num, fill=(255, 255, 255))
        # kicker
        d.text((bx + 72, by + 6), s["kicker"], font=f_kick, fill=s["color"])
        d.text((bx + 72, by + 34), s["tag"], font=f_tag, fill=MUTED)
        # headline
        tx = x0 + 18
        ty = y0 + 100
        max_w = cw - 36
        for line in wrap(d, s["headline"], f_head, max_w):
            d.text((tx, ty), line, font=f_head, fill=INK)
            ty += 36
        # detail
        ty += 6
        for line in wrap(d, s["detail"], f_det, max_w):
            d.text((tx, ty), line, font=f_det, fill=(64, 64, 64))
            ty += 28

    # Footer
    f_foot = font(FONT_REG, 18)
    d.text(
        (MARGIN, 968),
        "Sources: One Turn, The Manila Times, Qatar Tribune, AP via The Week, MedicalXpress — 3 Dec 2026.",
        font=f_foot,
        fill=MUTED,
    )

    img.save("image.png", format="PNG", optimize=True)
    print("wrote image.png")


if __name__ == "__main__":
    main()
