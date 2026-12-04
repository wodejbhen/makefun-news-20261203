"""make.fun entry: sum up 3 December's world news in one image.

A pure standard-library renderer. The program draws the 1024x1024
infographic itself at run time: a small 5x7 bitmap font (written out
in this file as 0/1 strings), a pixel canvas, and a PNG encoder built
on zlib + struct. No Pillow, no network, no clock, no randomness, no
files read from disk: two runs produce byte-identical files.

Layout (navy / gold / white, as the original design): a navy header
with the title and date, then six story cards in a 2x3 grid, each with
a numbered badge, a kicker, a headline and a short detail line, and a
sources footer.

Run locally:
    MAKEFUN_OUTPUT_DIR=./output python3 main.py
The grader runs: python3 -P -s /bot/main.py  (output dir from
MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import struct
import sys
import zlib

W = H = 1024
MARGIN = 36
NAVY = (20, 33, 61)
GOLD = (201, 162, 39)
BG = (247, 243, 234)
CARD = (255, 255, 255)
INK = (24, 24, 24)
MUTED = (96, 96, 96)
WHITE = (255, 255, 255)
SUB = (205, 210, 225)
DETAIL = (64, 64, 64)
BORDER = (220, 214, 200)

FOOTER = ("Sources: One Turn, Manila Times, Qatar Tribune, AP, "
          "MedicalXpress - 3 Dec 2026")

NEWS = [
    {
        "num": "1",
        "kicker": "WAR IN UKRAINE",
        "color": (180, 35, 24),
        "headline": "Russian strikes kill at least 25 across Ukraine",
        "detail": "Drone and missile attacks hit Kyiv; the German "
                  "embassy was damaged.",
        "tag": "KYIV",
    },
    {
        "num": "2",
        "kicker": "WALL STREET",
        "color": (29, 111, 66),
        "headline": "Warren Buffett dies at 96",
        "detail": "The legendary investor, Berkshire Hathaway's "
                  "chief, dies at 96.",
        "tag": "OMAHA",
    },
    {
        "num": "3",
        "kicker": "WASHINGTON",
        "color": (91, 76, 173),
        "headline": "Senate votes to force release of Epstein files",
        "detail": "Senators pass the transparency bill unanimously; "
                  "it now goes to Trump.",
        "tag": "U.S. SENATE",
    },
    {
        "num": "4",
        "kicker": "BEIJING",
        "color": (183, 121, 31),
        "headline": "Xi and Kim pledge closer ties",
        "detail": "North Korea's leader meets Xi in Beijing on his "
                  "first state visit.",
        "tag": "CHINA",
    },
    {
        "num": "5",
        "kicker": "TECH",
        "color": (11, 95, 165),
        "headline": "Nvidia chief grilled over chips reaching China",
        "detail": "Jensen Huang faces U.S. lawmakers after hours of "
                  "closed testimony.",
        "tag": "WASHINGTON",
    },
    {
        "num": "6",
        "kicker": "GLOBAL HEALTH",
        "color": (122, 59, 6),
        "headline": "First Ebola vaccine of its kind tested in Congo",
        "detail": "Testing under way in Bunia against the Bundibugyo "
                  "strain; 6,000+ have died.",
        "tag": "DR CONGO",
    },
]

# A 5x7 bitmap font, one glyph per line: 7 rows of 5 bits each,
# row-major, "1" is ink. Drawn by hand for this entry; only the
# printable ASCII range is covered, unknown glyphs fall back to "?".
FONT = {
    " ": "00000000000000000000000000000000000",
    "!": "00100001000010000100001000000000100",
    '"': "01010010100101000000000000000000000",
    "#": "01010010101111101010111110101001010",
    "$": "00100011111010001110001011111000100",
    "%": "11001110100001000100010000101110011",
    "&": "01100100101010001000101011001001101",
    "'": "00100001000100000000000000000000000",
    "(": "00010001000100001000010000010000010",
    ")": "01000001000001000010000100010001000",
    "*": "00000101010111011111011101010100000",
    "+": "00000001000010011111001000010000000",
    ",": "00000000000000000000001100010000000",
    "-": "00000000000000011111000000000000000",
    ".": "00000000000000000000000000001100000",
    "/": "00001000100001000100010001000010000",
    "0": "01110100011001110101110011000101110",
    "1": "00100011000010000100001000010001110",
    "2": "01110100010000100110010001000011111",
    "3": "11111000100010000010000011000101110",
    "4": "00010001100101010010111110001000010",
    "5": "11111100001111000001000011000101110",
    "6": "01110100001000011110100011000101110",
    "7": "11111000010001000100010000100001000",
    "8": "01110100011000101110100011000101110",
    "9": "01110100011000101111000010000101110",
    ":": "00000011000110000000011000110000000",
    ";": "00000011000110000000011000010001000",
    "<": "00010001000100010000010000010000010",
    "=": "00000000001111100000111110000000000",
    ">": "01000001000001000001000100010001000",
    "?": "01110100010000100010001000000000100",
    "@": "01110100011011110101101101000001110",
    "A": "01110100011000111111100011000110001",
    "B": "11110100011000111110100011000111110",
    "C": "01110100011000010000100001000101110",
    "D": "11110100011000110001100011000111110",
    "E": "11111100001000011110100001000011111",
    "F": "11111100001000011110100001000010000",
    "G": "01110100011000010111100011000101111",
    "H": "10001100011000111111100011000110001",
    "I": "01110001000010000100001000010001110",
    "J": "00111000100001000010000101001001100",
    "K": "10001100101010011000101001001010001",
    "L": "10000100001000010000100001000011111",
    "M": "10001110111010110101100011000110001",
    "N": "10001110011010110011100011000110001",
    "O": "01110100011000110001100011000101110",
    "P": "11110100011000111110100001000010000",
    "Q": "01110100011000110001101011001001101",
    "R": "11110100011000111110101001001010001",
    "S": "01111100001000001110000010000111110",
    "T": "11111001000010000100001000010000100",
    "U": "10001100011000110001100011000101110",
    "V": "10001100011000110001100010101000100",
    "W": "10001100011000110101101011101110001",
    "X": "10001100010101000100010101000110001",
    "Y": "10001100010101000100001000010000100",
    "Z": "11111000010001000100010001000011111",
    "[": "01110010000100001000010000100001110",
    "\\": "10000010000100000100000100001000001",
    "]": "01110000100001000010000100001001110",
    "^": "00100010101000100000000000000000000",
    "_": "00000000000000000000000000000011111",
    "`": "00100010000000000000000000000000000",
    "a": "00000000000111000001011111000101111",
    "b": "10000100001111010001100011000111110",
    "c": "00000000000111010001100001000101110",
    "d": "00001000010111110001100011000101111",
    "e": "00000000000111010001111111000001110",
    "f": "00110010010100011110010000100001000",
    "g": "00000000000111010001100010111101100",
    "h": "10000100001111010001100011000110001",
    "i": "00100000000110000100001000010001110",
    "j": "00010000000011000010000100001000010",
    "k": "10000100001001010100110001010010010",
    "l": "01100001000010000100001000010001110",
    "m": "00000000001101010101101011010110101",
    "n": "00000000001111010001100011000110001",
    "o": "00000000000111010001100011000101110",
    "p": "00000000001111010001100011111010000",
    "q": "00000000000111110001100010111100001",
    "r": "00000000001011011001100001000010000",
    "s": "00000000000111110000011100000111110",
    "t": "01000010001111001000010000100000110",
    "u": "00000000001000110001100011001101101",
    "v": "00000000001000110001100010101000100",
    "w": "00000000001000110001101011010101010",
    "x": "00000000001000101010001000101010001",
    "y": "00000000001000110001100010111100001",
    "z": "00000000001111100010001000100011111",
    "{": "00110010000100011100010000100000110",
    "|": "00100001000010000100001000010000100",
    "}": "01100000100001000111000100001001100",
    "~": "00000000000110110110000000000000000",
}


class Canvas:
    """An RGB pixel buffer with rectangle, circle and text drawing."""

    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bytes(bg) * w * h)

    def rect(self, x0, y0, x1, y1, color):
        x0 = max(0, x0)
        y0 = max(0, y0)
        x1 = min(self.w, x1)
        y1 = min(self.h, y1)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for y in range(y0, y1):
            i = (y * self.w + x0) * 3
            self.px[i:i + len(row)] = row

    def circle(self, cx, cy, r, color):
        for dy in range(-r, r + 1):
            dx = int((r * r - dy * dy) ** 0.5)
            self.rect(cx - dx, cy + dy, cx + dx + 1, cy + dy + 1, color)

    def text(self, x, y, s, text, color, bold=False):
        off = max(1, s // 3)
        for ch in text:
            glyph = FONT.get(ch, FONT["?"])
            for r in range(7):
                row = glyph[r * 5:(r + 1) * 5]
                for c in range(5):
                    if row[c] == "1":
                        px = x + c * s
                        py = y + r * s
                        self.rect(px, py, px + s, py + s, color)
                        if bold:
                            self.rect(px + off, py, px + s + off,
                                      py + s, color)
            x += 6 * s


def text_width(s, text):
    return len(text) * 6 * s - s


def wrap(text, scale, max_w):
    """Greedy word wrap by pixel width; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if text_width(scale, trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def png_bytes(canvas):
    """Encode the canvas as a deterministic PNG (filter 0 rows)."""
    w, h = canvas.w, canvas.h
    raw = bytearray()
    for y in range(h):
        raw.append(0)
        raw += canvas.px[y * w * 3:(y + 1) * w * 3]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(bytes(raw), 9))
            + chunk(b"IEND", b""))


def render():
    img = Canvas(W, H, BG)

    # Header: navy band, gold rule, title and subtitle.
    img.rect(0, 0, W, 168, NAVY)
    img.rect(0, 168, W, 174, GOLD)
    img.text(MARGIN, 30, 6, "THE WORLD IN ONE IMAGE", WHITE, bold=True)
    img.text(MARGIN, 108, 2,
             "Thursday, 3 December 2026 - six stories that defined "
             "the day", SUB)

    # Grid: 2 columns x 3 rows of story cards.
    cols, rows = 2, 3
    gap = 16
    grid_top = 196
    grid_bottom = 950
    cw = (W - 2 * MARGIN - gap) // cols
    ch = (grid_bottom - grid_top - (rows - 1) * gap) // rows

    for i, s in enumerate(NEWS):
        r, c = divmod(i, cols)
        x0 = MARGIN + c * (cw + gap)
        y0 = grid_top + r * (ch + gap)
        x1, y1 = x0 + cw, y0 + ch
        img.rect(x0, y0, x1, y1, CARD)
        img.rect(x0, y0, x1, y0 + 2, BORDER)
        img.rect(x0, y1 - 2, x1, y1, BORDER)
        img.rect(x0, y0, x0 + 2, y1, BORDER)
        img.rect(x1 - 2, y0, x1, y1, BORDER)
        img.rect(x0, y0, x1, y0 + 8, s["color"])
        # Number badge: coloured circle, white digit centred in it.
        bx, by = x0 + 18, y0 + 26
        img.circle(bx + 28, by + 28, 28, s["color"])
        img.text(bx + 18, by + 14, 4, s["num"], WHITE, bold=True)
        # Kicker and tag beside the badge.
        img.text(bx + 72, by + 6, 3, s["kicker"], s["color"], bold=True)
        img.text(bx + 72, by + 34, 2, s["tag"], MUTED, bold=True)
        # Headline, then detail.
        ty = y0 + 100
        for line in wrap(s["headline"], 3, cw - 36):
            img.text(x0 + 18, ty, 3, line, INK, bold=True)
            ty += 29
        ty += 6
        for line in wrap(s["detail"], 2, cw - 36):
            img.text(x0 + 18, ty, 2, line, DETAIL)
            ty += 20

    # Footer.
    img.text(MARGIN, 968, 2, FOOTER, MUTED)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = png_bytes(render())
    for name in ("entry.png", "image.png"):
        path = os.path.join(out_dir, name)
        with open(path, "wb") as f:
            f.write(data)
        os.chmod(path, 0o644)
    print("wrote entry.png and image.png (%d bytes each)" % len(data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
