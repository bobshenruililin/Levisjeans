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


def _nconv(v, w, r):
    return _blur(v * w, r) / (_blur(w, r) + 1e-6)


def composite_part(base, d, region, margin_px):
    """Change-aware paste of one edit window.
    Paper (M0 low chroma): out = M0 + (D - background(D)) -> keeps labels, fibres, shadows; drops vignettes.
    Denim: window core + genuinely changed pixels (dilated, closed, feathered) -> frames and seams never cut off."""
    x0, y0, x1, y1 = [int(v * K) for v in region]
    m = margin_px
    X0, Y0, X1, Y1 = max(0, x0 - m), max(0, y0 - m), min(base.width, x1 + m), min(base.height, y1 + m)
    B = np.asarray(base.crop((X0, Y0, X1, Y1))).astype(float)
    D = np.asarray(d.crop((X0, Y0, X1, Y1))).astype(float)
    h, w = B.shape[:2]
    chB = B.max(2) - B.min(2)
    paper = ((chB < 14) & (B.mean(2) > 150)).astype(float)
    paper_s = np.clip(_blur(paper, 3), 0, 1)
    # paper: keep M0's paper; take from the edit only genuinely new objects (blue fibres, white label/fibres)
    chD = D.max(2) - D.min(2)
    obj = ((chD > 20) | (D.mean(2) > 232) | ((D.mean(2) - B.mean(2) > 12) & (D.mean(2) > 196))) & (paper > 0.5)
    obj_img = Image.fromarray((obj * 255).astype("uint8")).filter(ImageFilter.MedianFilter(5)).filter(ImageFilter.MaxFilter(5))
    obj_a = np.asarray(obj_img.filter(ImageFilter.GaussianBlur(2))).astype(float) / 255
    shadow = Image.new("L", (w, h), 0)
    so = max(3, int(OUT_W * 0.004))
    shadow.paste(obj_img.filter(ImageFilter.GaussianBlur(so * 2)), (so, so + 2))
    sh = np.asarray(shadow).astype(float) / 255 * 0.22
    out_paper = B * (1 - sh[..., None])
    out_paper = out_paper * (1 - obj_a[..., None]) + D * obj_a[..., None]
    # denim: core window + changed pixels
    Bb = np.asarray(Image.fromarray(B.astype("uint8")).filter(ImageFilter.GaussianBlur(3))).astype(float)
    Db = np.asarray(Image.fromarray(D.astype("uint8")).filter(ImageFilter.GaussianBlur(3))).astype(float)
    changed = (np.abs(Bb - Db).sum(2) > 75) & (paper < 0.5)
    ch_img = Image.fromarray((changed * 255).astype("uint8"))
    ch_img = ch_img.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.MinFilter(11))
    core = Image.new("L", (w, h), 0)
    f = int(OUT_W * 0.008)
    ImageDraw.Draw(core).rectangle([x0 - X0 + f, y0 - Y0 + f, x1 - X0 - f, y1 - Y0 - f], fill=255)
    den = np.maximum(np.asarray(core), np.asarray(ch_img)).astype(float) / 255
    den = np.clip(_blur(den, max(3, f)), 0, 1) * (1 - paper_s)
    # fade everything to M0 at the outer margin
    edge = Image.new("L", (w, h), 0)
    ImageDraw.Draw(edge).rectangle([int(m * 0.6), int(m * 0.6), w - int(m * 0.6), h - int(m * 0.6)], fill=255)
    edge = np.asarray(edge.filter(ImageFilter.GaussianBlur(int(m * 0.25)))).astype(float) / 255
    a_den = (den * edge)[..., None]
    a_pap = (paper_s * edge)[..., None]
    out = B * (1 - a_den - a_pap) + D * a_den + out_paper * a_pap
    base = base.copy()
    base.paste(Image.fromarray(np.clip(out, 0, 255).astype("uint8")), (X0, Y0))
    return base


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
    skip = set(os.environ.get("SKIP_EDITS", "D5-rivet,D4-tag,D7-carelabel").split(","))
    for p in g.PARTS:
        if p["file"] in skip:
            continue
        dp = find(p["file"])
        if not dp:
            continue
        d, dinfo = fit(Image.open(dp), paper)
        base = composite_part(base, d, p["region"], int(OUT_W * 0.05))
        used.append(p["file"])
    # components laid over the finished composite (e.g. the swing tag lifted by colour from its best take)
    cal = json.load(open(os.path.join(AN, "anatomy-m0.json"))) if os.path.exists(os.path.join(AN, "anatomy-m0.json")) else {}
    for comp in [cal.get("care_component"), cal.get("tag_component")]:
      if comp and os.path.exists(os.path.join(AN, comp["source"])):
        src = Image.open(os.path.join(AN, comp["source"])).convert("RGB").resize(base.size, Image.LANCZOS)
        mk = Image.open(os.path.join(AN, comp["mask"])).convert("L").resize(base.size, Image.LANCZOS)
        sh = Image.new("L", base.size, 0)
        sh.paste(mk.filter(ImageFilter.GaussianBlur(int(OUT_W * 0.004))), (int(OUT_W * 0.003), int(OUT_W * 0.004)))
        dark = Image.eval(base, lambda v: int(v * 0.72))
        base = Image.composite(dark, base, Image.eval(sh, lambda v: int(v * 0.45)))
        base = Image.composite(src, base, mk.filter(ImageFilter.GaussianBlur(1)))
        used.append(comp["source"] + " component")
    base.save(os.path.join(AN, "composite.png"), optimize=True)
    print("composite.png written with edits:", used or "none (M0 only)")


if __name__ == "__main__":
    main()
