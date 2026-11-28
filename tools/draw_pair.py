"""Vector drawing of the pair from geometry.py (PIL, supersampled).

Outputs (assets/anatomy/guide/):
  G0-layout-reference.png   flat silhouette, no text - attach to the M0 prompt
  G1-regions-annotated.png  the same with the nine edit windows numbered
  masks/<file>.png          white = the only pixels an edit may change
  P0-placeholder.png        line-drawing stand-in used by the deck until M0 lands
  minimap/<state>.png       small silhouettes for evidence-slide corners
"""
import os, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import geometry as g

ROOT = os.path.join(os.path.dirname(__file__), "..")
OUT = os.path.join(ROOT, "assets", "anatomy", "guide")
FONT_MONO = os.path.expanduser("~/.fonts/IBMPlexMono-Medium.ttf")

PAPER = (232, 233, 231)
INDIGO = (34, 52, 86)
DENIM = (62, 92, 134)
FADED = (157, 176, 200)
INK = (21, 23, 28)
COPPER = (178, 107, 60)
RED = (192, 38, 45)
THREAD_GOLD = (196, 150, 82)


def bez(p0, p1, p2, n=40):
    return [((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
             (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in [i / n for i in range(n + 1)]]


def S(pts, s):
    return [(x * s, y * s) for x, y in pts]


def draw_pair(d, s=1.0, fill=DENIM, line=INK, stitch=THREAD_GOLD, lw=4, detail=True, rivet=COPPER):
    """Draw the pair onto ImageDraw d, scaled by s from design space."""
    cm = g.cm
    o = g.outline()
    d.polygon(S(o, s), fill=fill)
    d.line(S(o + [o[0]], s), fill=line, width=max(1, int(lw * s * 1.2)), joint="curve")
    if not detail:
        return
    L = max(1, int(lw * s))
    CX, TOP, WB = g.CX, g.TOP, g.WB_BOTTOM
    # waistband
    wl = (CX - g.WAIST_HALF - cm(0.4), WB)
    d.line(S([wl, (2 * CX - wl[0], WB)], s), fill=line, width=L)
    d.line(S([(wl[0] + cm(0.5), TOP + cm(0.5)), (2 * CX - wl[0] - cm(0.5), TOP + cm(0.5))], s), fill=stitch, width=max(1, L // 2))
    # belt loops
    for x in g.LOOPS:
        d.rectangle(S([(x - cm(0.7), TOP - cm(0.6)), (x + cm(0.7), WB + cm(1.0))], s), fill=fill, outline=line, width=L)
    # top button + fly
    bx, by = CX, (TOP + WB) / 2
    r = cm(1.0)
    d.ellipse(S([(bx - r, by - r), (bx + r, by + r)], s), fill=rivet, outline=line, width=L)
    fly = [(CX + cm(3.2), WB)] + bez((CX + cm(3.2), g.CROTCH_Y - cm(7)), (CX + cm(3.2), g.CROTCH_Y - cm(2)), (CX, g.CROTCH_Y - cm(1.5)))
    d.line(S(fly, s), fill=stitch, width=L, joint="curve")
    d.line(S([(CX, WB), (CX, g.CROTCH_Y)], s), fill=line, width=L)
    # front pockets (scoop), both sides
    for sgn in (-1, 1):
        top = (CX + sgn * cm(11), WB)
        side = (CX + sgn * cm(24.8), g.y_at(15))
        ctrl = (CX + sgn * cm(13), g.y_at(14.5))
        curve = bez(top, ctrl, side)
        d.line(S(curve, s), fill=line, width=L, joint="curve")
        d.line(S([(x + sgn * cm(0.6), y + cm(0.6)) for x, y in curve], s), fill=stitch, width=max(1, L // 2), joint="curve")
        for p in (top, side):
            rr = cm(0.55)
            d.ellipse(S([(p[0] - rr, p[1] - rr), (p[0] + rr, p[1] + rr)], s), fill=rivet)
    # coin pocket (audience left = wearer's right)
    x0, y0, x1, y1 = g.COIN_L
    d.line(S([(x0, y0), (x0, y1), (x1, y1), (x1, y0)], s), fill=stitch, width=max(1, L // 2))
    d.line(S([(x0, y0 + cm(1.0)), (x1, y0 + cm(1.0))], s), fill=stitch, width=max(1, L // 2))
    for p in ((x0, y0 + cm(0.4)), (x1, y0 + cm(0.4))):
        rr = cm(0.45)
        d.ellipse(S([(p[0] - rr, p[1] - rr), (p[0] + rr, p[1] + rr)], s), fill=rivet)
    # knee rips (both knees, factory-torn): pale weft threads
    for kx, ky in (g.KNEE_L, g.KNEE_R):
        rw, rh = cm(6.5), cm(2.2)
        d.ellipse(S([(kx - rw, ky - rh), (kx + rw, ky + rh)], s), fill=(214, 218, 226))
        for i in range(-3, 4):
            yy = ky + i * cm(0.55)
            ww = rw * math.sqrt(max(0, 1 - (i * cm(0.55) / rh) ** 2)) * 1.05
            d.line(S([(kx - ww, yy), (kx + ww, yy)], s), fill=(250, 250, 248), width=max(1, L // 2))
    # hems
    for sgn in (-1, 1):
        hx0 = CX + sgn * (g.HIP_HALF - cm(1.0))
        hx1 = CX + sgn * g.HEM_GAP / 2
        y = g.HEM_Y - cm(2.5)
        d.line(S([(hx0, y), (hx1, y)], s), fill=stitch, width=max(1, L // 2))


def new(bg=PAPER, scale=1.0):
    im = Image.new("RGB", (int(g.W * scale), int(g.H * scale)), bg)
    return im, ImageDraw.Draw(im)


def save_aa(im, path, out_w):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    w, h = im.size
    im.resize((out_w, int(h * out_w / w)), Image.LANCZOS).save(path, optimize=True)


def font(px):
    return ImageFont.truetype(FONT_MONO, int(px))


def main():
    # G0: flat reference (no text)
    im, d = new(scale=1.0)
    draw_pair(d, 1.0)
    save_aa(im, os.path.join(OUT, "G0-layout-reference.png"), 1536)

    # G1: annotated windows
    im, d = new(scale=1.0)
    draw_pair(d, 1.0, fill=FADED, line=(90, 100, 115))
    for i, p in enumerate(g.PARTS):
        x0, y0, x1, y1 = p["region"]
        d.rectangle([x0, y0, x1, y1], outline=RED, width=8)
        tag = p["file"]
        f = font(70)
        tw = d.textlength(tag, font=f)
        d.rectangle([x0, y0 - 92, x0 + tw + 30, y0], fill=RED)
        d.text((x0 + 15, y0 - 88), tag, font=f, fill=(255, 255, 255))
    f = font(64)
    d.text((80, 60), "LAYOUT GUIDE - audience left/right - every window fixed", font=f, fill=INK)
    d.text((80, g.H - 140), "Edit ONLY inside the numbered window. Pixels outside stay identical to M0.", font=font(56), fill=INK)
    save_aa(im, os.path.join(OUT, "G1-regions-annotated.png"), 1536)

    # masks
    for p in g.PARTS:
        m = Image.new("L", (g.W, g.H), 0)
        ImageDraw.Draw(m).rectangle(p["region"], fill=255)
        save_aa(m.convert("RGB"), os.path.join(OUT, "masks", p["file"] + ".png"), 1024)

    # P0: placeholder plate (line drawing, museum-plate feel)
    im, d = new(scale=1.0)
    draw_pair(d, 1.0, fill=(150, 176, 206), line=(52, 66, 92), stitch=THREAD_GOLD, lw=5)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    save_aa(im, os.path.join(OUT, "P0-placeholder.png"), 2000)

    # minimaps: one per part, plus 'none' and 'all'
    for state in ["none", "all"] + [p["id"] for p in g.PARTS]:
        sc = 0.12
        mm = Image.new("RGBA", (int(g.W * sc * 2), int(g.H * sc * 2)), (0, 0, 0, 0))
        dd = ImageDraw.Draw(mm)
        draw_pair(dd, sc * 2, fill=(0, 0, 0, 0), line=(110, 128, 155), stitch=(0, 0, 0, 0), lw=7, detail=False)
        targets = [p["id"] for p in g.PARTS] if state == "all" else ([] if state == "none" else [state])
        for pid in targets:
            ax, ay = g.PART[pid]["anchor"]
            r = 120
            dd.ellipse([(ax - r) * sc * 2, (ay - r) * sc * 2, (ax + r) * sc * 2, (ay + r) * sc * 2], fill=RED)
        save_aa(mm, os.path.join(OUT, "minimap", f"{state}.png"), mm.size[0] // 2)
    print("guide written")


if __name__ == "__main__":
    main()
