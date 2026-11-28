"""Opener art: the pair's silhouette on deep indigo, the section's parts in red."""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import geometry as g
import draw_pair as dp
from kit import A, RED, COPPER, FADED, INDIGO

SIDE = {"intro": ["tag"], "before": ["cotton", "knee", "hand"], "usage": ["rivet", "culture", "care", "wallet"],
        "after": ["hems"], "concl": [p["id"] for p in g.PARTS]}


def render_all():
    out = A("assets", "anatomy", "guide", "opener")
    os.makedirs(out, exist_ok=True)
    sc = 0.5
    for sec, parts in SIDE.items():
        im = Image.new("RGBA", (int(g.W * sc), int(g.H * sc)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        dp.draw_pair(d, sc, fill=(0, 0, 0, 0), line=FADED + (150,), stitch=FADED + (90,), lw=5, rivet=FADED + (120,))
        for p in g.PARTS:
            ax, ay = p["anchor"]
            on = p["id"] in parts
            r = (70 if on else 34) * sc
            d.ellipse([ax * sc - r, ay * sc - r, ax * sc + r, ay * sc + r], fill=(RED if on else COPPER) + (255,))
        bb = im.getbbox()
        im.crop(bb).save(os.path.join(out, f"{sec}.png"))
