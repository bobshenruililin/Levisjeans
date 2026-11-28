"""The anatomy map: photo + code-drawn overlay (dimming, red thread, rivet dots)
+ native tag labels. The thread is never baked into the photograph."""
import os, sys, math
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import geometry as g
import draw_pair as dp
from kit import *

OVL_DIR = A("build", "overlays")
os.makedirs(OVL_DIR, exist_ok=True)

# photo frame on the slide (inches): the pair fills the height; the photo's own
# paper runs off the top and bottom edges, seamless with the slide ground.
PH = 8.1
PW = PH * g.W / g.H
PX0 = (SW - PW) / 2
PY0 = -0.27
CROP = (0, -PY0 / PH, 0, (PY0 + PH - SH) / PH)


def photo_path():
    for c in ("H1-map.png", "composite.png", "M0.png"):
        p = A("assets", "anatomy", c)
        if os.path.exists(p):
            return p
    return A("assets", "anatomy", "guide", "P0-placeholder.png")


def is_placeholder():
    return photo_path().endswith("P0-placeholder.png")


def to_slide(x, y):
    return PX0 + x / g.W * PW, PY0 + y / g.H * PH


# ---------------------------------------------------------------- overlay
OS = 0.5                                     # overlay scale vs design space


def catmull(pts, n=24):
    if len(pts) < 2:
        return pts
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n
            t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def region_mask(lit):
    """L-mode mask (255 = lit) in overlay space."""
    w, h = int(g.W * OS), int(g.H * OS)
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    hem_top = g.HEM_Y - g.cm(10)
    if lit == "all":
        m.paste(255, (0, 0, w, h))
        return m
    for key in ([lit] if isinstance(lit, str) else lit):
        if key == "before":
            d.rectangle([0, int((g.TOP - g.cm(3)) * OS), int((g.CX - g.cm(1.5)) * OS), int(hem_top * OS)], fill=255)
        elif key == "usage":
            d.rectangle([int((g.CX + g.cm(1.5)) * OS), 0, w, int(hem_top * OS)], fill=255)
        elif key == "after":
            d.rectangle([0, int(hem_top * OS), w, h], fill=255)
        elif key == "intro":
            x0, y0, x1, y1 = g.PART["tag"]["region"]
            d.rectangle([int(x0 * OS), int(y0 * OS), int(x1 * OS), int(y1 * OS)], fill=255)
        elif key in g.PART:
            x0, y0, x1, y1 = g.PART[key]["region"]
            pad = g.cm(1.0)
            d.rounded_rectangle([int((x0 - pad) * OS), int((y0 - pad) * OS), int((x1 + pad) * OS), int((y1 + pad) * OS)],
                                radius=int(g.cm(3) * OS), fill=255)
    return m.filter(ImageFilter.GaussianBlur(int(g.cm(1.6) * OS)))


def render_overlay(name, lit="all", upto=None, current=None, frame_part=None, dim=0.0, dim_soft=None):
    """Transparent PNG matching the photo frame.
    lit: region key(s) or 'all'; upto: index in g.THREAD the red thread reaches;
    current: part id ringed in red; frame_part: draw a hairline crop frame for the cut-zoom."""
    w, h = int(g.W * OS), int(g.H * OS)
    ov = Image.new("RGBA", (w * 2, h * 2), (0, 0, 0, 0))          # supersample x2
    S2 = OS * 2
    # dimming
    if lit != "all" and dim > 0:          # v3: off; the dark classic pair reads as faded when dimmed
        m = region_mask(lit).resize((w * 2, h * 2)).filter(ImageFilter.GaussianBlur(70))
        a = int(255 * dim)
        inv = Image.eval(m, lambda v: int(a * (1 - v / 255)))
        if dim_soft:                                               # partially lit side
            m2 = region_mask(dim_soft).resize((w * 2, h * 2)).filter(ImageFilter.GaussianBlur(70))
            inv = Image.composite(Image.eval(m, lambda v: int(a * 0.55 * (1 - v / 255))), inv, m2)
        paper = Image.new("RGBA", (w * 2, h * 2), PAPER + (255,))
        paper.putalpha(inv)
        ov = Image.alpha_composite(ov, paper)
    d = ImageDraw.Draw(ov)
    # thread
    if upto is not None and upto >= 1:
        pts = [g.point(k) for k in g.THREAD[: upto + 1]]
        curve = [(x * S2, y * S2) for x, y in pts]          # taut thread between pins
        d.line(curve, fill=WHITE + (235,), width=int(17 * S2 / OS * 0.5), joint="curve")   # halo: visible on indigo
        d.line(curve, fill=RED + (255,), width=int(10 * S2 / OS * 0.5), joint="curve")
    # rivet dots on visited anchors
    if upto is not None:
        seen = []
        for k in g.THREAD[: upto + 1]:
            x, y = g.point(k)
            if (x, y) in seen:
                continue
            seen.append((x, y))
            r = 34 * S2
            d.ellipse([x * S2 - r, y * S2 - r, x * S2 + r, y * S2 + r], fill=COPPER + (255,), outline=WHITE + (255,), width=int(7 * S2))
    if current:
        x, y = g.PART[current]["anchor"]
        r = 78 * S2
        d.ellipse([x * S2 - r - 6 * S2, y * S2 - r - 6 * S2, x * S2 + r + 6 * S2, y * S2 + r + 6 * S2], outline=WHITE + (235,), width=int(8 * S2))
        d.ellipse([x * S2 - r, y * S2 - r, x * S2 + r, y * S2 + r], outline=RED + (255,), width=int(10 * S2))
    if frame_part:
        x0, y0, x1, y1 = g.PART[frame_part]["region"]
        d.rectangle([x0 * S2, y0 * S2, x1 * S2, y1 * S2], outline=INK + (200,), width=int(5 * S2))
    ov = ov.resize((w, h), Image.LANCZOS)
    p = os.path.join(OVL_DIR, name + ".png")
    ov.save(p, optimize=True)
    return p


# ---------------------------------------------------------------- slide
LABEL_POS = {   # section labels on the overview map: (x, y) of tag, anchor key
    "intro":  ((0.6, 0.62), "tag"),
    "before": ((0.6, 3.05), "knee"),
    "usage":  ((9.55, 2.25), "culture"),
    "after":  ((0.6, 6.45), "hemL"),
    "concl":  ((9.55, 6.45), "hemR"),
}
SEC_LABEL = {"intro": "01 INTRODUCTION", "before": "02 BEFORE CONSUMPTION", "usage": "03 USAGE & CONSUMPTION",
             "after": "04 AFTER CONSUMPTION", "concl": "05 CONCLUSION"}

PART_LABEL = {
    "tag": "01 THE SWING TAG", "cotton": "02 COTTON", "knee": "02 THE WORN KNEE", "hand": "02 A WORKER'S HAND",
    "rivet": "03 THE RIVET", "culture": "03 THE LOOK", "care": "03 THE CARE LABEL", "wallet": "03 WALLET & RECEIPT",
    "hems": "04 TWO HEMS, TWO FUTURES",
}


def place_photo(slide, overlay, px0=None):
    x = PX0 if px0 is None else px0
    image(slide, photo_path(), x, 0, w=PW, h=SH, crop=CROP)
    image(slide, overlay, x, 0, w=PW, h=SH, crop=CROP)


def leader(slide, tag_box, anchor_key, active=True):
    x, y, w, h = tag_box
    ax, ay = to_slide(*g.point(anchor_key))
    sx = x + w if ax > x + w else x
    sy = y + h / 2
    line(slide, sx, sy, ax, ay, color=(INK if active else HAIR), lw=(0.9 if active else 0.6))
    dot(slide, ax, ay, 0.085, fill=COPPER if active else HAIR)


def section_labels(slide, lit=None, which=None):
    for key, ((x, y), anchor) in LABEL_POS.items():
        if which and key not in which:
            continue
        on = (lit is None) or (key == lit) or lit == "all"
        box = tag(slide, x, y, SEC_LABEL[key], size=13, color=(INK if on else MUTE),
                  border=(INK2 if on else HAIR))
        if key != "concl":
            leader(slide, box, anchor, active=on)


def part_label(slide, part, side=None):
    ax, ay = to_slide(*g.PART[part]["anchor"])
    lab = PART_LABEL[part]
    w = len(lab) * (13 / 72 * 0.74) * 1.05 + 0.42
    if side is None:
        side = "l" if ax < SW / 2 else "r"
    x = (PX0 - 0.25 - w) if side == "l" else (PX0 + PW + 0.25)
    y = min(max(ay - 0.18, 0.5), 6.7)
    box = tag(slide, x, y, lab, size=13, color=INK, border=INK2)
    leader(slide, box, part, active=True)
    return box
