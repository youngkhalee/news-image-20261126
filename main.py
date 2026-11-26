#!/usr/bin/env python3
"""The World in One Day - Thursday, 26 November 2026.

A newspaper front page drawn entirely in code (Python 3 stdlib only,
no network, fully deterministic). Writes one PNG to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png outside the grader).

The day's stories, as reported on 26 November 2026:
  LEAD  A Thanksgiving nor'easter forces New York to postpone the
        100th Macy's Thanksgiving Day Parade to Saturday - the first
        weather postponement in its 100-year history - as a major
        storm targets 250M+ people and cuts power to ~300,000.
  1     Trump unveils new tariffs on 14 trading partners, plus a
        25% tariff on India, reopening a global trade confrontation.
  2     Russia strikes Kyiv with ballistic missiles (7 wounded) and
        hits grain ships near Odesa; Ukraine diplomacy stalls.
  3     Israeli strikes kill nine in Gaza; Houthis strike Saudi
        ports Jeddah and Jizan; tankers hit mines near Hormuz.
  4     North Korea's Kim vows to build more nuclear weapons after
        ignoring Trump's overture.
  5     A fuel tanker fire on Cairo's Ring Road kills 30 people.
  TECH  Memory-chip shortage triples some RAM prices; the FCC
        clears SpaceX's 'Starmind' space data-centre constellation.
"""
import os
import struct
import zlib

W = 1024
H = 1024

# --- palette -------------------------------------------------------------
PAPER = (246, 241, 227)
PAPER_D = (232, 223, 199)
INK = (24, 24, 28)
NAVY = (22, 42, 84)
RED = (178, 32, 38)
GOLD = (198, 148, 32)
SKY = (96, 138, 188)
SKY_D = (52, 84, 138)
GREY = (110, 108, 100)
WHITE = (255, 255, 255)
ORANGE = (224, 110, 30)
TEAL = (28, 118, 110)
GREEN = (52, 120, 52)
BROWN = (120, 78, 40)

# --- 5x7 bitmap font ------------------------------------------------------
# Each glyph: 7 rows, 5 bits per row, '1' = ink.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11100", "10010", "10001", "10001", "10001", "10010", "11100"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "01010", "00100", "00100", "00100", "01010", "10001"),
    "Y": ("10001", "01010", "00100", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "+": ("00000", "00100", "00100", "01110", "00100", "00100", "00000"),
    "*": ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
}


class Canvas:
    """A tiny RGB raster with rect / disc / line / text helpers."""

    def __init__(self, w, h, bg):
        self.w = w
        self.h = h
        self.px = bytearray(bg * (w * h))

    def set(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            i = (y * self.w + x) * 3
            self.px[i:i + 3] = bytes(c)

    def rect(self, x, y, w, h, c):
        for yy in range(max(0, y), min(self.h, y + h)):
            base = (yy * self.w) * 3
            for xx in range(max(0, x), min(self.w, x + w)):
                i = base + xx * 3
                self.px[i:i + 3] = bytes(c)

    def frame(self, x, y, w, h, c, t=3):
        self.rect(x, y, w, t, c)
        self.rect(x, y + h - t, w, t, c)
        self.rect(x, y, t, h, c)
        self.rect(x + w - t, y, t, h, c)

    def disc(self, cx, cy, r, c):
        for yy in range(cy - r, cy + r + 1):
            for xx in range(cx - r, cx + r + 1):
                if (xx - cx) ** 2 + (yy - cy) ** 2 <= r * r:
                    self.set(xx, yy, c)

    def ellipse(self, cx, cy, rx, ry, c):
        for yy in range(cy - ry, cy + ry + 1):
            for xx in range(cx - rx, cx + rx + 1):
                if ((xx - cx) / max(1, rx)) ** 2 + ((yy - cy) / max(1, ry)) ** 2 <= 1.0:
                    self.set(xx, yy, c)

    def line(self, x0, y0, x1, y1, c, t=2):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        for s in range(steps + 1):
            x = x0 + (x1 - x0) * s // steps
            y = y0 + (y1 - y0) * s // steps
            for dy in range(-(t // 2), t - t // 2):
                for dx in range(-(t // 2), t - t // 2):
                    self.set(x + dx, y + dy, c)

    def tri(self, x0, y0, x1, y1, x2, y2, c):
        lo_x, hi_x = min(x0, x1, x2), max(x0, x1, x2)
        lo_y, hi_y = min(y0, y1, y2), max(y0, y1, y2)
        d = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
        if d == 0:
            return
        for yy in range(lo_y, hi_y + 1):
            for xx in range(lo_x, hi_x + 1):
                w0 = ((y1 - y2) * (xx - x2) + (x2 - x1) * (yy - y2)) / d
                w1 = ((y2 - y0) * (xx - x2) + (x0 - x2) * (yy - y2)) / d
                if w0 >= 0 and w1 >= 0 and (1 - w0 - w1) >= 0:
                    self.set(xx, yy, c)


def text_w(s, scale):
    return len(s) * 6 * scale - scale


def draw_text(cv, x, y, s, scale, c, align="left"):
    s = s.upper()
    w = text_w(s, scale)
    if align == "center":
        x -= w // 2
    elif align == "right":
        x -= w
    for ch in s:
        glyph = FONT.get(ch, FONT[" "])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "1":
                    cv.rect(x + col * scale, y + row * scale, scale, scale, c)
        x += 6 * scale
    return w


def wrap(s, scale, max_w):
    words = s.upper().split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(trial, scale) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def draw_para(cv, x, y, s, scale, c, max_w, leading=None, align="left"):
    leading = leading or 9 * scale
    for ln in wrap(s, scale, max_w):
        draw_text(cv, x, y, ln, scale, c, align=align)
        y += leading
    return y


# --- scene pieces ----------------------------------------------------------

def storm_scene(cv, x, y, w, h):
    """Lead art: a parade balloon battling a nor'easter over Manhattan."""
    cv.rect(x, y, w, h, SKY)
    # buildings silhouette
    for bx, bw, bh in ((0, 60, 120), (66, 44, 170), (116, 70, 96),
                       (300, 54, 150), (360, 64, 110), (428, 40, 180)):
        cv.rect(x + bx, y + h - bh, bw, bh, NAVY)
        for wy in range(y + h - bh + 12, y + h - 14, 26):
            for wx in range(x + bx + 8, x + bx + bw - 10, 18):
                cv.rect(wx, wy, 8, 10, GOLD)
    cv.rect(x, y + h - 26, w, 26, INK)
    # storm clouds
    for cx, cy, r in ((70, 34, 30), (130, 26, 38), (205, 34, 30),
                      (330, 28, 36), (400, 36, 30)):
        cv.ellipse(x + cx, y + cy, r + 18, r, (58, 64, 78))
    # rain streaks, slanting hard in the wind
    for i in range(46):
        rx = x + 12 + (i * 37) % (w - 24)
        ry = y + 58 + (i * 53) % (h - 130)
        cv.line(rx, ry, rx - 12, ry + 22, WHITE, 2)
    # wind gusts
    for gy in (86, 118):
        cv.line(x + 18, y + gy, x + 120, y + gy, WHITE, 3)
        cv.line(x + 330, y + gy + 8, x + 440, y + gy + 8, WHITE, 3)
    # the balloon: a big round parade balloon, tilted by the gust
    bx, by = x + w // 2 - 16, y + h // 2 - 6
    cv.ellipse(bx, by, 86, 74, RED)
    cv.ellipse(bx - 26, by - 26, 26, 18, (226, 92, 96))
    cv.disc(bx + 30, by - 8, 9, WHITE)
    cv.disc(bx + 32, by - 8, 4, INK)
    cv.tri(bx + 78, by + 6, bx + 104, by + 16, bx + 76, by + 26, GOLD)
    draw_text(cv, bx, by + 30, "100", 3, WHITE, align="center")
    # tether ropes down to handlers on the street
    for hx in (-52, -14, 26, 58):
        cv.line(bx + hx // 2, by + 66, bx + hx, y + h - 30, INK, 2)
        cv.disc(bx + hx, y + h - 34, 6, GOLD)
    cv.frame(x, y, w, h, INK, 4)


def icon_tariffs(cv, x, y):
    cv.rect(x, y, 54, 40, BROWN)
    cv.frame(x, y, 54, 40, INK, 2)
    cv.line(x, y + 20, x + 54, y + 20, INK, 2)
    cv.line(x + 27, y, x + 27, y + 40, INK, 2)
    draw_text(cv, x + 66, y + 2, "%", 5, RED)


def icon_missile(cv, x, y):
    cv.rect(x + 4, y + 26, 46, 14, NAVY)
    cv.rect(x + 12, y + 14, 8, 12, NAVY)
    cv.rect(x + 30, y + 18, 8, 8, NAVY)
    cv.line(x + 88, y + 4, x + 58, y + 30, RED, 4)
    cv.tri(x + 58, y + 30, x + 70, y + 26, x + 62, y + 38, ORANGE)
    for sx, sy in ((96, 34), (104, 22), (86, 44)):
        cv.disc(x + sx, y + sy - 20, 3, GOLD)


def icon_ship(cv, x, y):
    cv.rect(x + 8, y + 22, 74, 12, NAVY)
    cv.tri(x + 82, y + 22, x + 96, y + 34, x + 82, y + 34, NAVY)
    cv.rect(x + 30, y + 8, 10, 14, GREY)
    cv.rect(x + 46, y + 12, 16, 10, RED)
    for wx in range(0, 100, 16):
        cv.line(x + wx, y + 40, x + wx + 8, y + 36, SKY_D, 2)


def icon_atom(cv, x, y):
    cv.disc(x + 28, y + 20, 8, RED)
    for dx, dy in ((0, -16), (14, 8), (-14, 8), (0, 16), (14, -8), (-14, -8)):
        cv.line(x + 28, y + 20, x + 28 + dx, y + 20 + dy, INK, 2)
        cv.disc(x + 28 + dx, y + 20 + dy, 4, GOLD)
    draw_text(cv, x + 62, y + 6, "A-BOMB", 2, INK)


def icon_fire(cv, x, y):
    cv.rect(x + 2, y + 18, 52, 16, GREY)
    cv.disc(x + 12, y + 36, 5, INK)
    cv.disc(x + 42, y + 36, 5, INK)
    cv.tri(x + 66, y + 2, x + 54, y + 26, x + 78, y + 26, ORANGE)
    cv.tri(x + 66, y + 12, x + 59, y + 27, x + 73, y + 27, RED)
    cv.tri(x + 66, y + 20, x + 62, y + 28, x + 70, y + 28, GOLD)


def icon_chip(cv, x, y):
    cv.rect(x + 12, y + 6, 34, 30, TEAL)
    cv.frame(x + 12, y + 6, 34, 30, INK, 2)
    for px in range(x + 16, x + 44, 8):
        cv.line(px, y, px, y + 6, INK, 2)
        cv.line(px, y + 36, px, y + 42, INK, 2)
    draw_text(cv, x + 58, y + 8, "RAM X3", 2, RED)


PANELS = [
    ("TRADE * WASHINGTON", RED, icon_tariffs,
     "NEW TARIFFS HIT 14 PARTNERS",
     "25% on India. Trade truce at risk."),
    ("WAR * UKRAINE", NAVY, icon_missile,
     "RUSSIAN MISSILES STRIKE KYIV",
     "7 wounded. Grain ships hit near Odesa."),
    ("MIDDLE EAST", ORANGE, icon_ship,
     "GAZA STRIKES KILL NINE",
     "Saudi ports struck. Hormuz tankers mined."),
    ("ASIA * NORTH KOREA", INK, icon_atom,
     "KIM VOWS MORE NUCLEAR WEAPONS",
     "Trump overture ignored. Arsenal grows."),
    ("AFRICA * EGYPT", BROWN, icon_fire,
     "CAIRO TANKER FIRE KILLS 30",
     "Ring Road blaze injures 15 more."),
    ("TECH * CHIPS IN SPACE", TEAL, icon_chip,
     "RAM PRICES TRIPLE",
     "Chip shortage bites. Orbit centres cleared."),
]


def panel(cv, x, y, w, h, kicker, color, icon, head, body):
    cv.rect(x, y, w, h, WHITE)
    cv.frame(x, y, w, h, INK, 2)
    cv.rect(x, y, w, 26, color)
    draw_text(cv, x + 10, y + 6, kicker, 2, WHITE)
    icon(cv, x + 12, y + 38)
    draw_para(cv, x + 12, y + 86, head, 3, INK, w - 24, leading=28)
    draw_para(cv, x + 12, y + 148, body, 2, (52, 50, 46),
              w - 24, leading=19)


def build():
    cv = Canvas(W, H, PAPER)
    cv.frame(10, 10, W - 20, H - 20, INK, 4)
    # masthead
    draw_text(cv, W // 2, 30, "MAKE.FUN * PICTURE OF THE DAY * NO. 26", 2,
              GREY, align="center")
    draw_text(cv, W // 2, 56, "THE WORLD IN ONE DAY", 8, INK, align="center")
    cv.rect(36, 138, W - 72, 6, INK)
    cv.rect(36, 150, W - 72, 46, NAVY)
    draw_text(cv, W // 2, 160, "THURSDAY, 26 NOVEMBER 2026", 4, WHITE,
              align="center")
    draw_text(cv, 52, 164, "EST. 2026", 2, GOLD)
    draw_text(cv, W - 52, 164, "ONE IMAGE", 2, GOLD, align="right")
    # lead story
    draw_text(cv, 36, 214, "NEW YORK * THANKSGIVING * WEATHER", 3, RED)
    draw_text(cv, 36, 248, "STORM STOPS", 7, INK)
    draw_text(cv, 36, 306, "THE PARADE", 7, RED)
    storm_scene(cv, 36, 372, 452, 200)
    ly = draw_para(cv, 512, 372,
                   "The 100th Macy's Thanksgiving Day Parade is postponed "
                   "to Saturday - a first in 100 years - as a nor'easter "
                   "with 60 mph gusts batters New York.", 2, INK, 476,
                   leading=21)
    ly = draw_para(cv, 512, ly + 10,
                   "The storm targets 250M+ people and cuts power to "
                   "some 300,000 homes. New York City is under a state "
                   "of emergency.", 2, (52, 50, 46), 476, leading=21)
    draw_para(cv, 512, ly + 10,
              "A FedEx cargo jet overran the runway at Miami airport.",
              2, (52, 50, 46), 476, leading=21)
    cv.rect(36, 592, W - 72, 4, INK)
    # six panels, 3 across x 2 down
    pw, ph, gx, gy = 309, 194, 14, 12
    for i, (kick, col, icon, head, body) in enumerate(PANELS):
        px = 36 + (i % 3) * (pw + gx)
        py = 606 + (i // 3) * (ph + gy)
        panel(cv, px, py, pw, ph, kick, col, icon, head, body)
    return cv


def save_png(cv, path):
    raw = bytearray()
    for yy in range(cv.h):
        raw.append(0)
        raw += cv.px[yy * cv.w * 3:(yy + 1) * cv.w * 3]

    def chunk(tag, data):
        out = struct.pack(">I", len(data)) + tag + data
        return out + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", cv.w, cv.h, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)
    return len(png)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    size = save_png(build(), os.path.join(out_dir, "entry.png"))
    print(f"wrote entry.png ({size} bytes)")


if __name__ == "__main__":
    main()
