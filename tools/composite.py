"""Build the anatomy composite from Astra's images.

    python3 tools/composite.py            # M0 + any D1..D9 present -> assets/anatomy/composite.png
    python3 tools/composite.py --check    # report fit only

Steps
1. Sample the paper colour from M0's border -> assets/anatomy/paper.json (the slide ground).
2. Pad M0 to 2:3 with that paper colour.
3. Auto-fit: find the pair's bounding box (pixels that differ from paper) and scale/translate the
   image so the box matches the fixed geometry in tools/geometry.py (waistband top -> hem bottom).
   Every label, leader line and the red thread then land on the right part.
4. For each D-edit present: apply the same pad+fit, then paste ONLY its window from geometry.py
   onto the base with a feathered edge. Pixels outside the window always come from M0.
"""
import os, sys, json
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
import geometry as g

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
AN = os.path.join(ROOT, "assets", "anatomy")
OUT_W = 2000                       # composite width (2:3 -> 2000 x 3000)
K = OUT_W / g.W


def find(name):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = os.path.join(AN, name + ext)
        if os.path.exists(p):
            return p
    return None


def paper_colour(im):
    a = np.asarray(im.convert("RGB")).astype(float)
    h, w, _ = a.shape
    b = max(4, int(min(h, w) * 0.03))
    border = np.concatenate([a[:b].reshape(-1, 3), a[-b:].reshape(-1, 3), a[:, :b].reshape(-1, 3), a[:, -b:].reshape(-1, 3)])
    return tuple(int(v) for v in np.median(border, axis=0))


def pair_bbox(im, paper, thr=28):
    a = np.asarray(im.convert("RGB").filter(ImageFilter.GaussianBlur(2))).astype(float)
    diff = np.abs(a - np.array(paper)).sum(axis=2)
    mask = diff > thr
    # ignore thin noise: need a decent count per row/col
    rows = np.where(mask.sum(axis=1) > mask.shape[1] * 0.02)[0]
    cols = np.where(mask.sum(axis=0) > mask.shape[0] * 0.02)[0]
    if len(rows) == 0 or len(cols) == 0:
        return None
    return cols[0], rows[0], cols[-1], rows[-1]


def fit(im, paper, target_box=None):
    """Return a 2:3 OUT_W image where the pair box matches the geometry's pair box."""
    im = im.convert("RGB")
    if g.CALIBRATED and abs(im.width / im.height - 2 / 3) < 0.01:
        # M0-calibrated geometry: the photo IS the coordinate system; no refit
        return im.resize((OUT_W, int(OUT_W * 1.5)), Image.LANCZOS), dict(native=True)
    bb = pair_bbox(im, paper)
    tx0, ty0, tx1, ty1 = [v * K for v in (g.CX - g.HIP_HALF, g.TOP, g.CX + g.HIP_HALF, g.BOT)]
    canvas = Image.new("RGB", (OUT_W, int(OUT_W * 1.5)), paper)
    if bb is None:
        im2 = im.resize((OUT_W, int(im.height * OUT_W / im.width)))
        canvas.paste(im2, (0, (canvas.height - im2.height) // 2))
        return canvas, None
    x0, y0, x1, y1 = bb
    s = (ty1 - ty0) / max(1, (y1 - y0))           # match height (waistband top -> hem bottom)
    im2 = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    cx = (x0 + x1) / 2 * s
    dx = int((tx0 + tx1) / 2 - cx)
    dy = int(ty0 - y0 * s)
    canvas.paste(im2, (dx, dy))
    # refill any uncovered margin with paper (paste already on paper canvas)
    return canvas, dict(scale=s, dx=dx, dy=dy, bbox=[int(v) for v in bb],
                        width_ratio=((x1 - x0) * s) / (tx1 - tx0))


def _blur(a, r):
    """Separable box blur x2 (≈ Gaussian) on a 2-D float array."""
    for _ in range(2):
        for ax in (0, 1):
            c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(2)], mode="edge"), axis=ax)
            a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a


def match_paper(d, base, region, margin):
    """Remove the edit's low-frequency paper drift (vignettes) inside the window, keeping local detail
    such as shadows and fibres: D' = D * (blurred M0 paper / blurred D paper), applied on M0's paper pixels."""
    x0, y0, x1, y1 = [int(v * K) for v in region]
    x0, y0 = max(0, x0 - margin), max(0, y0 - margin)
    x1, y1 = min(base.width, x1 + margin), min(base.height, y1 + margin)
    B = np.asarray(base.crop((x0, y0, x1, y1))).astype(float)
    D = np.asarray(d.crop((x0, y0, x1, y1))).astype(float)
    chroma = B.max(axis=2) - B.min(axis=2)
    w = ((chroma < 14) & (B.mean(axis=2) > 150)).astype(float)
    if w.sum() < 50:
        return d
    r = max(8, int(OUT_W * 0.03))
    ws = _blur(w, r) + 1e-6
    out = D.copy()
    soft = np.clip(_blur(w, max(2, r // 6)), 0, 1)
    for ch in range(3):
        gain = (_blur(B[..., ch] * w, r) / ws) / (_blur(D[..., ch] * w, r) / ws + 1e-6)
        gain = np.where(ws > 0.02, gain, 1.0)
        out[..., ch] = D[..., ch] * (1 + (gain - 1) * soft)
    d = d.copy()
    d.paste(Image.fromarray(np.clip(out, 0, 255).astype("uint8")), (x0, y0))
    return d


def window_mask(size, region, feather):
    m = Image.new("L", size, 0)
    x0, y0, x1, y1 = [v * K for v in region]
    ImageDraw.Draw(m).rectangle([x0 + feather, y0 + feather, x1 - feather, y1 - feather], fill=255)
    return m.filter(ImageFilter.GaussianBlur(feather / 2))


def main():
    m0p = find("M0")
    if not m0p:
        print("No assets/anatomy/M0.* yet. Nothing to do.")
        return
    m0 = Image.open(m0p)
    paper = paper_colour(m0)
    json.dump({"rgb": list(paper), "source": os.path.basename(m0p)}, open(os.path.join(AN, "paper.json"), "w"))
    warm = paper[0] - paper[2]
    print("paper", paper, "(warm cast!)" if warm > 6 else "")
    base, info = fit(m0, paper)
    print("M0 fit:", info)
    if info and "width_ratio" in info and not (0.85 < info["width_ratio"] < 1.15):
        print("WARNING: the pair's width/height ratio differs from the guide by more than 15%;"
              " labels may sit slightly off. Consider adjusting tools/geometry.py HIP_HALF.")
    if "--check" in sys.argv:
        return
    feather = int(OUT_W * 0.012)
    used = []
    skip = set(os.environ.get("SKIP_EDITS", "D5-rivet").split(","))
    for p in g.PARTS:
        if p["file"] in skip:
            continue
        dp = find(p["file"])
        if not dp:
            continue
        d, dinfo = fit(Image.open(dp), paper)
        d = match_paper(d, base, p["region"], feather * 2)
        base = Image.composite(d, base, window_mask(base.size, p["region"], feather))
        used.append(p["file"])
    base.save(os.path.join(AN, "composite.png"), optimize=True)
    print("composite.png written with edits:", used or "none (M0 only)")


if __name__ == "__main__":
    main()
