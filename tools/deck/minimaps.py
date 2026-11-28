"""Little photographic jeans with red dots: navigation minimaps (paper) and opener cutouts (indigo)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import geometry as g
from kit import A, RED, WHITE, PAPER

SIDE = {"intro": ["tag"], "before": ["cotton", "knee", "hand"], "usage": ["rivet", "culture", "care", "wallet"],
        "after": ["hems"], "concl": [p["id"] for p in g.PARTS]}


def _src():
    for c in ("H1-map.png", "composite.png", "M0.png"):
        p = A("assets", "anatomy", c)
        if os.path.exists(p):
            return Image.open(p).convert("RGB")
    return None


def _bbox(im):
    a = np.asarray(im).astype(int)
    chroma = a.max(2) - a.min(2)
    m = chroma > 14
    rows = np.where(m.sum(1) > m.shape[1] * 0.01)[0]
    cols = np.where(m.sum(0) > m.shape[0] * 0.01)[0]
    return cols[0], rows[0], cols[-1], rows[-1], m


def render_all():
    im = _src()
    if im is None:
        return False
    W, H = im.size
    k = W / g.W
    x0, y0, x1, y1, m = _bbox(im)
    pad = int(W * 0.03)
    box = (max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad))
    out = A("build", "minimap")
    os.makedirs(out, exist_ok=True)
    th = 420
    s = th / (box[3] - box[1])
    small = im.crop(box).resize((int((box[2] - box[0]) * s), th), Image.LANCZOS)
    def pt(pid):
        ax, ay = g.PART[pid]["anchor"] if pid in g.PART else g.point(pid)
        return (ax * k - box[0]) * s, (ay * k - box[1]) * s
    for state in ["none", "all"] + [p["id"] for p in g.PARTS]:
        t = small.copy()
        d = ImageDraw.Draw(t)
        ids = [p["id"] for p in g.PARTS] if state == "all" else ([] if state == "none" else [state])
        for pid in ids:
            x, y = pt(pid)
            r = 11
            d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=WHITE)
            d.ellipse([x - r, y - r, x + r, y + r], fill=RED)
        t.save(os.path.join(out, f"{state}.png"))
    # opener cutouts on indigo: alpha from the pair mask
    mask = Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(3))
    cut = im.copy()
    cut.putalpha(mask)
    th2 = 1500
    s2 = th2 / (box[3] - box[1])
    cut = cut.crop(box).resize((int((box[2] - box[0]) * s2), th2), Image.LANCZOS)
    od = A("build", "opener")
    os.makedirs(od, exist_ok=True)
    for sec, ids in SIDE.items():
        t = cut.copy()
        d = ImageDraw.Draw(t)
        for pid in ids:
            ax, ay = g.PART[pid]["anchor"]
            x, y = (ax * k - box[0]) * s2, (ay * k - box[1]) * s2
            r = 26
            d.ellipse([x - r - 6, y - r - 6, x + r + 6, y + r + 6], fill=WHITE + (255,))
            d.ellipse([x - r, y - r, x + r, y + r], fill=RED + (255,))
        t.save(os.path.join(od, f"{sec}.png"))
    return True


if __name__ == "__main__":
    print(render_all())
