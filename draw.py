#!/usr/bin/env python3
"""Render the 3 December 2026 front page: one pictorial newspaper, 1024x1024.

Layout: masthead with the date, one big lead story with a drawn scene,
eight pictorial cards, a MORE list, and a DATE CHECK box. Every story is
a real event dated Thursday 3 December 2026. Warren Buffett died on
1 December, so he is NOT a story here -- he only appears in the small
DATE CHECK box. Deterministic: no randomness, no timestamps.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (20, 20, 20)
RED = (180, 35, 24)
GREY = (96, 96, 96)
LIGHT_GREY = (216, 210, 196)
NAVY = (31, 56, 100)
CARD_BG = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


BOLD = "DejaVuSans-Bold.ttf"
REG = "DejaVuSans.ttf"


def wrap(d, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, lines, fnt, fill=INK, leading=None):
    """Draw lines top to bottom; returns y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.22)
    for line in lines:
        d.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- scenes
# Each scene draws a flat pictorial panel inside box (x0, y0, x1, y1).

def scene_lead(d, x0, y0, x1, y1):
    """Kyiv shopping centre after the missile strike: night sky, a
    burning block, smoke, and a small ambulance below."""
    d.rectangle([x0, y0, x1, y1], fill=(43, 54, 72))
    # distant skyline
    for bx, bw, bh in [(x0 + 8, 60, 70), (x0 + 78, 44, 96),
                       (x0 + 470, 70, 60), (x0 + 540, 40, 84)]:
        d.rectangle([bx, y1 - 46 - bh, bx + bw, y1 - 46], fill=(30, 39, 51))
    # main building
    bx0, bx1 = x0 + 90, x1 - 90
    by0, by1 = y0 + 78, y1 - 46
    d.rectangle([bx0, by0, bx1, by1], fill=(58, 70, 86))
    d.rectangle([bx0, by0, bx1, by0 + 10], fill=(40, 48, 62))
    # windows: some lit, some dark
    for r in range(4):
        for c in range(9):
            wx = bx0 + 18 + c * 42
            wy = by0 + 26 + r * 34
            lit = (r * 9 + c) % 3 != 0
            d.rectangle([wx, wy, wx + 24, wy + 18],
                        fill=(245, 197, 66) if lit else (28, 36, 48))
    # flames on the roof and at the base
    for fx, fw, fh in [(bx0 + 30, 70, 52), (bx0 + 150, 90, 66),
                       (bx0 + 300, 64, 46), (bx1 - 120, 80, 58)]:
        d.polygon([(fx, by0 + 4), (fx + fw * 0.28, by0 - fh),
                   (fx + fw * 0.55, by0 + 2), (fx + fw * 0.8, by0 - fh * 0.7),
                   (fx + fw, by0 + 4)], fill=(240, 123, 29))
        d.polygon([(fx + fw * 0.25, by0 + 4), (fx + fw * 0.45, by0 - fh * 0.55),
                   (fx + fw * 0.65, by0 + 4)], fill=(245, 197, 66))
    # smoke columns (kept inside the panel)
    for sx, sy, sr in [(bx0 + 90, y0 + 52, 22), (bx0 + 200, y0 + 40, 26),
                       (bx0 + 320, y0 + 56, 20)]:
        d.ellipse([sx - sr, sy - sr * 0.7, sx + sr, sy + sr * 0.7],
                  fill=(107, 114, 128))
        d.ellipse([sx - sr * 0.6, sy - sr * 0.7 - 8, sx + sr * 0.6, sy - 4],
                  fill=(154, 163, 173))
    # ground + ambulance
    d.rectangle([x0, by1, x1, y1], fill=(20, 24, 31))
    ax0, ay0 = x1 - 130, by1 - 26
    d.rectangle([ax0, ay0, ax0 + 96, ay0 + 26], fill=(245, 245, 245))
    d.rectangle([ax0 + 38, ay0 + 5, ax0 + 58, ay0 + 21], fill=(180, 35, 24))
    d.rectangle([ax0 + 44, ay0 + 10, ax0 + 52, ay0 + 16], fill=(245, 245, 245))
    d.rectangle([ax0, ay0 + 20, ax0 + 96, ay0 + 26], fill=(180, 35, 24))
    # caption bar
    d.rectangle([x0, y1 - 26, x1, y1], fill=(0, 0, 0))
    d.text((x0 + 12, y1 - 21), "KYIV, UKRAINE  —  THE OBOLON DISTRICT, THURSDAY MORNING",
           font=font(BOLD, 11), fill=(255, 255, 255))


def scene_hormuz(d, x0, y0, x1, y1):
    """Oil tanker on fire in the Strait of Hormuz, a mine in the water."""
    d.rectangle([x0, y0, x1, y1], fill=(207, 227, 238))
    d.rectangle([x0, y0 + 40, x1, y1], fill=(23, 85, 126))
    # tanker
    d.rectangle([x0 + 30, y0 + 34, x0 + 170, y0 + 52], fill=(34, 34, 34))
    d.rectangle([x0 + 120, y0 + 18, x0 + 150, y0 + 34], fill=(245, 245, 245))
    d.rectangle([x0 + 152, y0 + 24, x0 + 162, y0 + 34], fill=(180, 35, 24))
    # explosion burst
    cx, cy = x0 + 100, y0 + 16
    pts = []
    import math
    for i in range(12):
        ang = math.pi * i / 6
        r = 20 if i % 2 == 0 else 9
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang) * 0.7))
    d.polygon(pts, fill=(240, 123, 29))
    d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], fill=(245, 197, 66))
    # mine: black spiked circle in the water
    mx, my = x0 + 198, y0 + 56
    for ang in range(0, 360, 45):
        import math as m
        dx, dy = m.cos(m.radians(ang)), m.sin(m.radians(ang))
        d.line([mx + dx * 8, my + dy * 8, mx + dx * 14, my + dy * 14],
               fill=(20, 20, 20), width=2)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=(20, 20, 20))
    d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(90, 90, 90))


def scene_chip(d, x0, y0, x1, y1):
    """A green AI chip on a dark board: the Senate hearing on smuggling."""
    d.rectangle([x0, y0, x1, y1], fill=(20, 33, 61))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    # pins
    for i in range(5):
        d.rectangle([cx - 34 + i * 14, y0 + 8, cx - 28 + i * 14, y0 + 18],
                    fill=(217, 164, 65))
        d.rectangle([cx - 34 + i * 14, y1 - 18, cx - 28 + i * 14, y1 - 8],
                    fill=(217, 164, 65))
    d.rectangle([cx - 48, cy - 8, cx - 38, cy + 8], fill=(217, 164, 65))
    d.rectangle([cx + 38, cy - 8, cx + 48, cy + 8], fill=(217, 164, 65))
    # chip body
    d.rectangle([cx - 34, cy - 26, cx + 34, cy + 26], fill=(31, 122, 77))
    d.rectangle([cx - 20, cy - 14, cx + 20, cy + 14], fill=(20, 33, 61))
    d.text((cx - 7, cy - 11), "AI", font=font(BOLD, 15), fill=(255, 255, 255))


def scene_bitcoin(d, x0, y0, x1, y1):
    """A gold coin sliding down: Bitcoin's two-year low."""
    d.rectangle([x0, y0, x1, y1], fill=(34, 36, 42))
    cx, cy = x0 + 62, (y0 + y1) // 2
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], fill=(242, 169, 0))
    d.ellipse([cx - 26, cy - 26, cx + 26, cy + 26], outline=(180, 120, 0), width=2)
    d.text((cx - 10, cy - 17), "B", font=font(BOLD, 30), fill=(255, 255, 255))
    d.line([cx - 4, cy - 24, cx - 4, cy + 24], fill=(255, 255, 255), width=2)
    d.line([cx + 4, cy - 24, cx + 4, cy + 24], fill=(255, 255, 255), width=2)
    # red down arrow
    ax = x0 + 150
    d.polygon([(ax, y0 + 14), (ax + 34, y0 + 14), (ax + 34, y0 + 34),
               (ax + 48, y0 + 34), (ax + 17, y1 - 12), (ax - 14, y0 + 34),
               (ax, y0 + 34)], fill=(217, 45, 32))


def scene_files(d, x0, y0, x1, y1):
    """A stack of files with a red stamp: the Epstein files bill."""
    d.rectangle([x0, y0, x1, y1], fill=(239, 233, 220))
    for i, off in enumerate([0, 7, 14]):
        px0, py0 = x0 + 56 + off, y0 + 12 + off
        d.rectangle([px0, py0, px0 + 110, py0 + 52], fill=(255, 255, 255),
                    outline=(120, 120, 120))
        for ln in range(3):
            d.line([px0 + 10, py0 + 12 + ln * 10, px0 + 100, py0 + 12 + ln * 10],
                   fill=(150, 150, 150), width=2)
    # red round stamp
    sx, sy = x0 + 182, y0 + 48
    d.ellipse([sx - 22, sy - 22, sx + 22, sy + 22], outline=(180, 35, 24), width=3)
    d.text((sx - 15, sy - 7), "FILES", font=font(BOLD, 10), fill=(180, 35, 24))


def scene_scales(d, x0, y0, x1, y1):
    """Golden scales of justice: the ICJ genocide ruling."""
    d.rectangle([x0, y0, x1, y1], fill=(31, 56, 100))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.rectangle([cx - 2, cy - 26, cx + 2, cy + 24], fill=(217, 164, 65))
    d.rectangle([cx - 46, cy - 26, cx + 46, cy - 22], fill=(217, 164, 65))
    d.ellipse([cx - 5, cy - 32, cx + 5, cy - 22], fill=(217, 164, 65))
    for side in (-1, 1):
        px = cx + side * 42
        d.line([cx + side * 44, cy - 24, px - 14, cy + 6], fill=(217, 164, 65), width=2)
        d.line([cx + side * 44, cy - 24, px + 14, cy + 6], fill=(217, 164, 65), width=2)
        d.line([cx + side * 44, cy - 24, px, cy + 6], fill=(217, 164, 65), width=2)
        d.pieslice([px - 16, cy + 4, px + 16, cy + 22], 0, 180, fill=(217, 164, 65))
    d.rectangle([cx - 30, cy + 22, cx + 30, cy + 26], fill=(217, 164, 65))


def scene_flags(d, x0, y0, x1, y1):
    """Danish and French flags side by side: the deterrence pact."""
    d.rectangle([x0, y0, x1, y1], fill=(237, 241, 245))
    # Denmark: red field, white cross
    fx0, fy0, fw, fh = x0 + 22, y0 + 16, 84, 44
    d.rectangle([fx0, fy0, fx0 + fw, fy0 + fh], fill=(200, 16, 46))
    d.rectangle([fx0 + 26, fy0, fx0 + 36, fy0 + fh], fill=(255, 255, 255))
    d.rectangle([fx0, fy0 + 17, fx0 + fw, fy0 + 27], fill=(255, 255, 255))
    # France: blue, white, red vertical bands
    gx0 = x0 + 126
    d.rectangle([gx0, fy0, gx0 + 28, fy0 + fh], fill=(0, 85, 164))
    d.rectangle([gx0 + 28, fy0, gx0 + 56, fy0 + fh], fill=(255, 255, 255))
    d.rectangle([gx0 + 56, fy0, gx0 + 84, fy0 + fh], fill=(239, 65, 53))
    for fx in (fx0, gx0):
        d.rectangle([fx - 3, fy0 - 4, fx - 1, fy0 + fh + 4], fill=(90, 90, 90))


def scene_nepal(d, x0, y0, x1, y1):
    """Himalayan peaks above flood water: Nepal's missing declared dead."""
    d.rectangle([x0, y0, x1, y1], fill=(191, 217, 232))
    # mountains
    d.polygon([(x0 + 10, y1 - 18), (x0 + 80, y0 + 8), (x0 + 150, y1 - 18)],
              fill=(91, 122, 153))
    d.polygon([(x0 + 70, y0 + 18), (x0 + 80, y0 + 8), (x0 + 90, y0 + 18)],
              fill=(255, 255, 255))
    d.polygon([(x0 + 100, y1 - 18), (x0 + 170, y0 + 20), (x1 - 10, y1 - 18)],
              fill=(62, 90, 118))
    d.polygon([(x0 + 162, y0 + 28), (x0 + 170, y0 + 20), (x0 + 178, y0 + 28)],
              fill=(255, 255, 255))
    # flood water
    d.rectangle([x0, y1 - 18, x1, y1], fill=(46, 111, 163))
    d.arc([x0 + 20, y1 - 26, x0 + 70, y1 - 8], 0, 180, fill=(255, 255, 255), width=2)
    d.arc([x0 + 120, y1 - 26, x0 + 170, y1 - 8], 0, 180, fill=(255, 255, 255), width=2)


def scene_elnino(d, x0, y0, x1, y1):
    """A fierce sun over a warming ocean: the strongest El Nino on record."""
    d.rectangle([x0, y0, x1, y1], fill=(246, 217, 168))
    cx, cy = x0 + 52, y0 + 30
    import math
    for i in range(8):
        ang = math.pi * i / 4
        d.line([cx + 24 * math.cos(ang), cy + 24 * math.sin(ang) * 0.8,
                cx + 34 * math.cos(ang), cy + 34 * math.sin(ang) * 0.8],
               fill=(232, 129, 58), width=3)
    d.ellipse([cx - 22, cy - 22, cx + 22, cy + 22], fill=(232, 129, 58))
    # ocean waves
    for wy in (y1 - 26, y1 - 14):
        d.rectangle([x0, wy, x1, wy + 12], fill=(46, 111, 163))
        for wx in range(x0, x1, 34):
            d.arc([wx, wy - 8, wx + 34, wy + 8], 180, 360,
                  fill=(255, 255, 255), width=2)


# ---------------------------------------------------------------- content

LEAD = {
    "kicker": "LEAD  —  UKRAINE",
    "headline": "Russian missile hits Kyiv shopping centre",
    "dek": ("At least four people are killed and 26 wounded in the "
            "Obolon district, as strikes across Ukraine leave about "
            "25 dead and damage Germany's embassy."),
    "dateline": "KYIV  —  THURSDAY 3 DECEMBER",
}

CARDS = [
    {"tag": "HORMUZ", "scene": scene_hormuz,
     "headline": "Tanker hits mine in Strait of Hormuz",
     "dek": "Iran says it took an unauthorised route; US jets overhead."},
    {"tag": "CHIPS", "scene": scene_chip,
     "headline": "Huang grilled over chip smuggling",
     "dek": "Nvidia chief admits failings on chips reaching China."},
    {"tag": "MARKETS", "scene": scene_bitcoin,
     "headline": "Bitcoin sinks to a two-year low",
     "dek": "Down about 14% to near $52,000 after a US warning on encryption."},
    {"tag": "WASHINGTON", "scene": scene_files,
     "headline": "Epstein files bill passes Senate",
     "dek": "The transparency act now goes to President Trump for signature."},
    {"tag": "THE HAGUE", "scene": scene_scales,
     "headline": "World court: Myanmar committed genocide",
     "dek": "The ICJ rules against Myanmar over the Rohingya."},
    {"tag": "EUROPE", "scene": scene_flags,
     "headline": "Denmark joins France's nuclear shield",
     "dek": "Frederiksen and Macron sign a deterrence pact in Paris."},
    {"tag": "NEPAL", "scene": scene_nepal,
     "headline": "3,915 flood missing declared dead",
     "dek": "Nepal's August toll rises to 5,366 as families seek compensation."},
    {"tag": "CLIMATE", "scene": scene_elnino,
     "headline": "El Niño now the strongest on record",
     "dek": "The WMO confirms the 2026 event is the biggest yet."},
]

MORE = [
    ("GAZA", "Winter storms flood shelters; 20,000 tents damaged"),
    ("RIYADH", "Houthi missile debris injures four in Riyadh"),
    ("SYRIA", "Syria's navy chief killed in Houthi attack on Saudi base"),
    ("HAITI", "Troops retake power plant and port HQ from gangs"),
    ("ISRAEL", "Eisenkot's path to oust Netanyahu reopens"),
    ("FRANCE", "Assembly votes 134–0 on Haiti debt reckoning"),
    ("ETHIOPIA", "Parliament backs presidential system; Abiy to lead"),
    ("SEOUL", "Ex-first lady Kim Keon Hee's five-year term upheld"),
    ("US COURT", "Supreme Court leans against assault-weapon bans"),
    ("MIGRATION", "More than 100 feared dead as boat sinks off Mauritania"),
    ("OSLO", "Nobel Peace Prize committee chair removed"),
    ("CANADA", "Carney concedes 2030 climate target will be missed"),
    ("MARKETS", "Salesforce slides 9% as Dow gains a seventh day"),
    ("DETROIT", "Ford recalls 704,000 vehicles over fumes risk"),
    ("BELGRADE", "Serbia arrests Russians in crypto-laundering raid"),
    ("MEXICO", "Four mayors arrested in corruption sweep"),
    ("SUDAN", "Drone strike hits UN guesthouse in Darfur"),
    ("TECH", "Google unveils faster Gemini 4 Live voice AI"),
    ("SPACE", "Voyager 1 falls silent a light-day from Earth"),
]

DATE_CHECK = ("Warren Buffett died on 1 December, not today. "
              "Tributes kept coming on 3 December as Berkshire's "
              "future was debated.")


# ---------------------------------------------------------------- render

def render(path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 32  # side margin

    # top bar
    d.rectangle([0, 0, W, 6], fill=INK)

    # ---- masthead
    d.text((M, 12), "THE WORLD", font=font(BOLD, 58), fill=INK)
    d.text((W - M, 16), "THURSDAY", font=font(BOLD, 17), fill=INK, anchor="ra")
    d.text((W - M, 38), "3 DECEMBER 2026", font=font(BOLD, 30), fill=RED, anchor="ra")
    d.line([M, 100, W - M, 100], fill=INK, width=2)
    tagline = "28 STORIES FROM AROUND THE GLOBE  —  EVERY ONE DATED 3 DECEMBER 2026"
    d.text((W // 2, 106), tagline, font=font(BOLD, 13), fill=GREY, anchor="ma")

    # ---- lead story
    ly0, ly1 = 126, 420
    scene_lead(d, M, ly0, 620, ly1)
    tx = 636
    d.text((tx, ly0 + 2), LEAD["kicker"], font=font(BOLD, 15), fill=RED)
    y = ly0 + 28
    y = text_block(d, tx, y, wrap(d, LEAD["headline"], font(BOLD, 36), 356),
                   font(BOLD, 36), leading=43)
    d.rectangle([tx, y + 8, tx + 44, y + 11], fill=RED)
    y = text_block(d, tx, y + 22, wrap(d, LEAD["dek"], font(REG, 16), 356),
                   font(REG, 16), leading=20)
    d.text((tx, ly1 - 22), LEAD["dateline"], font=font(BOLD, 12), fill=GREY)

    # ---- cards section header
    d.text((M, 432), "IN PICTURES  —  THE DAY'S OTHER BIG STORIES",
           font=font(BOLD, 15), fill=INK)
    d.line([M, 454, W - M, 454], fill=LIGHT_GREY, width=1)

    # ---- eight pictorial cards, 4 x 2
    cw, gap = 232, 10
    xs = [M + i * (cw + gap) for i in range(4)]
    ys = [462, 616]
    for i, card in enumerate(CARDS):
        x0 = xs[i % 4]
        y0 = ys[i // 4]
        d.rectangle([x0, y0, x0 + cw, y0 + 146], fill=CARD_BG,
                    outline=LIGHT_GREY, width=1)
        card["scene"](d, x0 + 1, y0 + 1, x0 + cw - 1, y0 + 73)
        d.text((x0 + 10, y0 + 77), card["tag"], font=font(BOLD, 11), fill=RED)
        text_block(d, x0 + 10, y0 + 90,
                   wrap(d, card["headline"], font(BOLD, 16), cw - 20),
                   font(BOLD, 16), leading=18)
        text_block(d, x0 + 10, y0 + 122,
                   wrap(d, card["dek"], font(REG, 12), cw - 20),
                   font(REG, 12), leading=13)

    # ---- MORE list header
    d.text((M, 774), "MORE FROM 3 DECEMBER", font=font(BOLD, 14), fill=INK)
    d.line([M, 794, W - M, 794], fill=LIGHT_GREY, width=1)

    # ---- MORE list, two columns
    cols = [MORE[:10], MORE[10:]]
    col_x = [M, 516]
    for ci, items in enumerate(cols):
        y = 802
        for tag, head in items:
            d.text((col_x[ci], y), tag, font=font(BOLD, 12), fill=RED)
            tw = d.textlength(tag + "  ", font=font(BOLD, 12))
            d.text((col_x[ci] + tw, y), head, font=font(REG, 13), fill=INK)
            y += 16

    # ---- bottom strip: DATE CHECK + footer
    d.rectangle([M, 966, 640, 1016], outline=RED, width=2)
    d.text((M + 12, 972), "DATE CHECK", font=font(BOLD, 13), fill=RED)
    text_block(d, M + 12, 990, wrap(d, DATE_CHECK, font(REG, 12), 640 - M - 24),
               font(REG, 12), leading=14)
    d.text((W - M, 972), "ALL STORIES DATED 3 DECEMBER 2026",
           font=font(BOLD, 11), fill=GREY, anchor="ra")
    d.text((W - M, 990), "SOURCES: AP · REUTERS · AFP · NYT · WSJ · CNBC",
           font=font(REG, 11), fill=GREY, anchor="ra")

    img.save(path, "PNG")
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render(out)
    print("wrote", out)
