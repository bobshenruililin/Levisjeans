"""One receipt, two sides: used by the slides (native, editable) and by the print props."""
import facts as F

FRONT = [
    ("small", "ILLUSTRATIVE RECEIPT"),
    ("small", "GHAD2001 · GROUP 4"),
    ("rule",),
    ("big", "501 ORIGINAL"),
    ("big", "TEACH ME DESTRUCTED"),
    ("small", "PC9 005013599"),
    ("rule",),
    ("row", "LIST PRICE", f"HK${F.PRICE_LIST:,}"),
    ("total", "YOU PAY (−83%)", f"HK${F.PRICE_SALE}"),
    ("dash",),
    ("red", "NOT ON THIS RECEIPT"),
    ("mid", "WATER · LUNGS · WAGES · DRAINS"),
    ("dash",),
    ("small", "TURN IT OVER AT THE END"),
]

BACK_TITLE = "WHO PAID FOR THE REST?"
BACK = [  # (key, what it cost, who should pay)
    ("LUNGS", "71 of 74 sandblasters sick", "Brands pay for dust extraction"),
    ("RIVER", "Metals in 17 of 21 samples", "Dye houses clean their water"),
    ("WAGES", "This pair = 1⅓ months' pay", "Injury insurance for every worker"),
    ("DRAINS", "4 in 10 garments become waste", "Fees follow the clothes"),
]
BACK_LINE = "If value can travel across borders, why shouldn't responsibility?"
BACK_SOURCES = "Akgun 2015 · Greenpeace 2010 · ILO 2024, HK Labour Dept 2026 · The Or Foundation (advocacy)"


def draw(slide, side, x, y, w, h):
    """Native receipt on a slide."""
    from kit import rect, mono, text, line, WHITE, HAIR, INK, INK2, RED, HEAD
    rect(slide, x, y, w, h, fill=WHITE, line=HAIR, lw=0.6)
    px, cy = x + 0.32, y + 0.32
    iw = w - 0.64
    if side == "front":
        for row in FRONT:
            k = row[0]
            if k == "rule":
                line(slide, px, cy + 0.08, px + iw, cy + 0.08, color=HAIR); cy += 0.22
            elif k == "dash":
                line(slide, px, cy + 0.08, px + iw, cy + 0.08, color=HAIR, dash=True); cy += 0.22
            elif k == "small":
                mono(slide, px, cy, iw, 0.3, row[1], size=11, color=INK2, track=0.6); cy += 0.34
            elif k == "big":
                mono(slide, px, cy, iw, 0.36, row[1], size=17, color=INK, bold=True, track=0.6); cy += 0.4
            elif k == "row":
                mono(slide, px, cy, iw, 0.32, row[1], size=13, color=INK2, track=0.6)
                mono(slide, px, cy, iw, 0.32, row[2], size=13, color=INK2, align="r", track=0.6); cy += 0.38
            elif k == "total":
                mono(slide, px, cy, iw, 0.4, row[1], size=18, color=INK, bold=True, track=0.4)
                mono(slide, px, cy, iw, 0.4, row[2], size=18, color=INK, bold=True, align="r", track=0.4); cy += 0.5
            elif k == "red":
                mono(slide, px, cy, iw, 0.3, row[1], size=12, color=RED, bold=True, track=1.0); cy += 0.34
            elif k == "mid":
                mono(slide, px, cy, iw, 0.34, row[1], size=14, color=INK, bold=True, track=0.4); cy += 0.42
    else:
        mono(slide, px, cy, iw, 0.4, BACK_TITLE, size=18, color=RED, bold=True, track=1.0); cy += 0.55
        line(slide, px, cy, px + iw, cy, color=HAIR); cy += 0.15
        for k, what, fix in BACK:
            mono(slide, px, cy, 1.25, 0.3, k, size=13, color=INK, bold=True)
            text(slide, px + 1.3, cy - 0.03, iw - 1.3, 0.4, what, size=17, color=INK)
            mono(slide, px + 1.3, cy + 0.38, iw - 1.3, 0.3, "→ " + fix.upper(), size=11, color=INK2, bold=True, track=0.4)
            cy += 0.92
            line(slide, px, cy - 0.12, px + iw, cy - 0.12, color=HAIR, dash=True)
        text(slide, px, cy + 0.05, iw, 1.1, BACK_LINE, size=20, font=HEAD, color=INK, spacing=1.0)
