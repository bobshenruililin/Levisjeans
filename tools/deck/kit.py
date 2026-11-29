"""Design kit: tokens, type scale and slide components (python-pptx).

Everything that appears on a slide goes through these functions, so the
visual system stays one system. Units are inches on a 13.333 x 7.5 slide.
"""
import json, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
A = lambda *p: os.path.join(ROOT, *p)

# ---------------------------------------------------------------- tokens
def _paper():
    p = A("assets", "anatomy", "paper.json")
    if os.path.exists(p):
        return tuple(json.load(open(p))["rgb"])
    return (232, 233, 231)

PAPER = _paper()
INDIGO = (20, 28, 46)        # deep raw indigo: section openers
DENIM = (62, 92, 134)        # denim mid-blue
FADED = (157, 176, 200)      # faded blue
INK = (22, 24, 29)
INK2 = (74, 80, 96)          # secondary text on paper (6.6:1)
MUTE = (128, 136, 150)       # tertiary (nav, inactive) - not for content
COPPER = (168, 97, 47)
RED = (179, 36, 43)          # thread, open questions, identified harms ONLY
WHITE = (250, 250, 248)
HAIR = (150, 156, 168)

# v3.1 type: Apple-style sans (Bob, 29 Nov). One family. HEAD text is set bold and tightly tracked
# automatically in text(); its size is scaled because Inter Bold is wider than the old serif.
HEAD = "HEAD"             # marker: resolved to HEAD_FACE in text()
HEAD_FACE = "Inter"
BODY = "Inter"
HEAD_BOLD = True
HEAD_SCALE = 0.9          # keeps the line breaks the serif layout was designed for
HEAD_TRACK_EM = -0.03     # tracking in em (Apple display style)
MONO = "IBM Plex Mono"

# type scale (pt). Content never below 24; nav/meta are the only exceptions.
DISPLAY, H1, H2, BODYPT, LABEL, META = 80, 36, 30, 24, 18, 12

SW, SH = 13.333, 7.5
MX = 0.6                     # side margin


def rgb(c):
    return RGBColor(*c)


# ---------------------------------------------------------------- deck
def new_deck():
    prs = Presentation()
    prs.slide_width = Inches(SW)
    prs.slide_height = Inches(SH)
    return prs


def blank(prs, ground=PAPER):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = rgb(ground)
    return s


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ---------------------------------------------------------------- text
def text(slide, x, y, w, h, runs, size=BODYPT, font=BODY, color=INK, align="l",
         anchor="t", spacing=None, bold=False, track=0, para_space=0, caps=False):
    """runs: str, or list of paragraphs; a paragraph is str or list of (text, overrides)."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE, "b": MSO_ANCHOR.BOTTOM}[anchor]
    bodyPr = tf._txBody.find(qn("a:bodyPr"))
    for child in list(bodyPr):
        bodyPr.remove(child)          # no autofit: sizes are designed
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER, "r": PP_ALIGN.RIGHT}[align]
        if spacing:
            p.line_spacing = spacing
        if para_space and i > 0:
            p.space_before = Pt(para_space)
        segs = para if isinstance(para, list) else [(para, {})]
        for seg in segs:
            if isinstance(seg, str):
                seg = (seg, {})
            t, o = seg
            r = p.add_run()
            r.text = t.upper() if (o.get("caps", caps)) else t
            f = r.font
            fname = o.get("font", font)
            fsize = o.get("size", size)
            is_head = (fname == HEAD)
            if is_head:
                fsize = round(fsize * HEAD_SCALE, 1)
                fname = HEAD_FACE
            f.name = fname
            f.size = Pt(fsize)
            f.bold = o.get("bold", HEAD_BOLD if is_head else bold)
            f.italic = False
            f.color.rgb = rgb(o.get("color", color))
            tr = o.get("track", track if (track or not is_head) else HEAD_TRACK_EM * fsize)
            if tr:
                r._r.get_or_add_rPr().set("spc", str(int(tr * 100)))
    return tb


def headline(slide, s, x=MX, y=0.78, w=11.6, h=1.3, size=H1, color=INK):
    return text(slide, x, y, w, h, s, size=size, font=HEAD, color=color, spacing=0.98)


def mono(slide, x, y, w, h, s, size=META, color=INK2, align="l", bold=False, track=0.5, anchor="t", font=BODY):
    """Labels, credits and kickers. v3: set in the text face (Inter); the mono face is kept only
    for product codes, via code()."""
    return text(slide, x, y, w, h, s, size=size, font=font, color=color, align=align,
                bold=bold, track=track, anchor=anchor)


def code(slide, x, y, w, h, s, size=META, color=INK2, align="l", bold=False, track=0.3, anchor="t"):
    return text(slide, x, y, w, h, s, size=size, font=MONO, color=color, align=align,
                bold=bold, track=track, anchor=anchor)


def kicker(slide, x, y, w, s, color=INK2, size=12, align="l"):
    """Small-caps section kicker (Vogue Business style): Inter bold, tracked caps."""
    return text(slide, x, y, w, 0.32, s, size=size, font=BODY, color=color, bold=True, track=2.0, caps=True,
                align=align)


# ---------------------------------------------------------------- shapes
def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75, shape=MSO_SHAPE.RECTANGLE):
    sp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid()
        sp.fill.fore_color.rgb = rgb(fill)
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = rgb(line)
        sp.line.width = Pt(lw)
    sp.shadow.inherit = False
    if sp.has_text_frame:
        sp.text_frame.text = ""
    return sp


def dot(slide, cx, cy, d, fill, line=None, lw=0.75):
    return rect(slide, cx - d / 2, cy - d / 2, d, d, fill=fill, line=line, lw=lw, shape=MSO_SHAPE.OVAL)


def line(slide, x1, y1, x2, y2, color=HAIR, lw=0.75, dash=False):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = rgb(color)
    c.line.width = Pt(lw)
    if dash:
        ln = c.line._get_or_add_ln()
        pd = ln.makeelement(qn("a:prstDash"), {"val": "sysDot"})
        ln.append(pd)
    return c


def deriv(path, max_px=2400, q=88):
    """Optimised derivative for embedding (masters stay untouched): JPEG for large opaque images."""
    try:
        if os.path.getsize(path) < 1_200_000 or path.lower().endswith((".jpg", ".jpeg")):
            return path
        from PIL import Image as _I
        im = _I.open(path)
        if im.mode in ("RGBA", "LA") or (im.mode == "P" and "transparency" in im.info):
            return path
        out_dir = A("build", "deriv")
        os.makedirs(out_dir, exist_ok=True)
        out = os.path.join(out_dir, os.path.splitext(os.path.basename(path))[0] + f"-{max_px}.jpg")
        if not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(path):
            im = im.convert("RGB")
            im.thumbnail((max_px, max_px), _I.LANCZOS)
            im.save(out, quality=q, optimize=True, progressive=True)
        return out
    except Exception:
        return path


def image(slide, path, x, y, w=None, h=None, crop=None):
    kw = {}
    if w is not None:
        kw["width"] = Inches(w)
    if h is not None:
        kw["height"] = Inches(h)
    pic = slide.shapes.add_picture(deriv(path), Inches(x), Inches(y), **kw)
    if crop:
        l, t, r, b = crop
        pic.crop_left, pic.crop_top, pic.crop_right, pic.crop_bottom = l, t, r, b
    return pic


def cover(slide, path, x=0, y=0, w=SW, h=SH):
    """Place an image to fill the box, cropping the overflow (object-fit: cover)."""
    from PIL import Image
    iw, ih = Image.open(path).size
    box = w / h
    img = iw / ih
    if img > box:  # too wide: crop sides
        keep = box / img
        c = ((1 - keep) / 2, 0, (1 - keep) / 2, 0)
    else:
        keep = img / box
        c = (0, (1 - keep) / 2, 0, (1 - keep) / 2)
    pic = slide.shapes.add_picture(deriv(path), Inches(x), Inches(y), Inches(w), Inches(h))
    pic.crop_left, pic.crop_top, pic.crop_right, pic.crop_bottom = c
    return pic


# ---------------------------------------------------------------- tags
def tag(slide, x, y, s, size=META, fill=WHITE, color=INK, border=HAIR, w=None, h=None,
        hole=True, align="l", bold=True):
    """A white tag: hairline border, punched hole, mono caps. Returns (x, y, w, h)."""
    cw = size / 72 * 0.74                      # Inter bold caps + tracking, advance in inches (approx.)
    tw = w or (len(s) * cw * 1.05 + (0.42 if hole else 0.24))
    th = h or (size / 72 * 1.95)
    rect(slide, x, y, tw, th, fill=fill, line=border, lw=0.6)
    tx = x + (0.30 if hole else 0.12)
    if hole:
        dot(slide, x + 0.15, y + th / 2, size / 72 * 0.42, fill=PAPER, line=border, lw=0.5)
    mono(slide, tx, y, tw - (tx - x) - 0.08, th, s, size=size, color=color, bold=bold, align=align, anchor="m",
         track=0.6)
    return x, y, tw, th


SCALE_TAGS = {"pair": "THIS PAIR", "brand": "THIS BRAND", "sector": "THIS SECTOR"}


def scale_tag(slide, scale, generated=False, x_right=SW - MX, y=0.4):
    """v3: one quiet small-caps line, top right: the scale of the slide's main claim."""
    lab = SCALE_TAGS[scale if isinstance(scale, str) else scale[0]]
    kicker(slide, x_right - 3.2, y, 3.2, lab, color=INK, size=11, align="r")


# ---------------------------------------------------------------- frames
SECTION_KEYS = ["intro", "before", "usage", "after", "concl"]
SECTION_FULL = {"intro": "01 · INTRODUCTION", "before": "02 · BEFORE CONSUMPTION",
                "usage": "03 · USAGE & CONSUMPTION", "after": "04 · AFTER CONSUMPTION",
                "concl": "05 · CONCLUSION & SUGGESTIONS"}


def minimap(slide, part=None, x=None, y=6.42, h=0.9):
    """The little photographic jeans with a red dot: the only navigation an evidence slide needs."""
    mm = A("build", "minimap", f"{part or 'none'}.png")
    if not os.path.exists(mm):
        mm = A("assets", "anatomy", "guide", "minimap", f"{part or 'none'}.png")
    if os.path.exists(mm):
        from PIL import Image
        iw, ih = Image.open(mm).size
        w = h * iw / ih
        image(slide, mm, (SW - MX - w) if x is None else x, y, w=w, h=h)


def frame(slide, section, speaker, scale, part=None, sources="", generated=False, dark=False):
    """Scale tag (top right), sources (bottom left), minimap (bottom right). Nothing else."""
    if scale:
        scale_tag(slide, scale)
    if sources:
        mono(slide, MX, 6.9, 9.6, 0.45, sources, size=10, color=(FADED if dark else INK2), track=0.2)
    minimap(slide, part)


def genimg(slide, key, x, y, w, h, label=False):
    """A generated image (assets/anatomy/<key>.png), cover-cropped, with a small GENERATED tag."""
    p = A("assets", "anatomy", key + ".png")
    if not os.path.exists(p):
        rect(slide, x, y, w, h, fill=(200, 200, 202))
        return
    cover(slide, p, x, y, w, h)
    # v3: no on-slide tags; provenance is on the credits slide and in the methodology report


def evidence_frame(slide, path, x, y, w, h, caption=None, fit="cover"):
    """Real screenshots/photos sit in one consistent clipping frame + caption line."""
    rect(slide, x - 0.06, y - 0.06, w + 0.12, h + 0.12, fill=WHITE, line=HAIR, lw=0.6)
    if fit == "cover":
        cover(slide, path, x, y, w, h)
    else:
        from PIL import Image
        iw, ih = Image.open(path).size
        sc = min(w / iw, h / ih)
        ww, hh = iw * sc, ih * sc
        image(slide, path, x + (w - ww) / 2, y + (h - hh) / 2, w=ww, h=hh)
    if caption:
        mono(slide, x - 0.06, y + h + 0.12, w + 0.12, 0.3, caption, size=10, color=INK2, track=0.2)


# ---------------------------------------------------------------- data components
def arrow(slide, x1, y1, x2, y2, color=INK2, lw=1.0):
    c = line(slide, x1, y1, x2, y2, color=color, lw=lw)
    ln = c.line._get_or_add_ln()
    tail = ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"})
    ln.append(tail)
    return c


def dotgrid(slide, x, y, cols, n, k, d=0.22, gap=0.08, on=RED, off=None, line_off=HAIR):
    """n dots in rows of `cols`; the first k filled `on`."""
    for i in range(n):
        cx = x + (i % cols) * (d + gap) + d / 2
        cy = y + (i // cols) * (d + gap) + d / 2
        if i < k:
            dot(slide, cx, cy, d, fill=on)
        else:
            dot(slide, cx, cy, d, fill=off, line=line_off, lw=0.75)


def squares(slide, x, y, cols, n, k, s=0.26, gap=0.06, on=DENIM, off=None, line_off=HAIR):
    for i in range(n):
        sx = x + (i % cols) * (s + gap)
        sy = y + (i // cols) * (s + gap)
        if i < k:
            rect(slide, sx, sy, s, s, fill=on)
        else:
            rect(slide, sx, sy, s, s, fill=off, line=line_off, lw=0.75)


def flow(slide, items, x, y, w, h, gap=0.45, label_size=12, text_size=20, colors=None):
    """Horizontal chain of white boxes: items = [(LABEL, text), ...]."""
    n = len(items)
    bw = (w - gap * (n - 1)) / n
    for i, (lab, t) in enumerate(items):
        bx = x + i * (bw + gap)
        col = (colors[i] if colors else INK)
        rect(slide, bx, y, bw, h, fill=WHITE, line=HAIR, lw=0.6)
        mono(slide, bx + 0.18, y + 0.16, bw - 0.36, 0.3, lab, size=label_size, color=(RED if col == RED else INK2),
             bold=True, track=0.8)
        text(slide, bx + 0.18, y + 0.52, bw - 0.36, h - 0.6, t, size=text_size, color=col, spacing=1.08)
        if i < n - 1:
            arrow(slide, bx + bw + 0.06, y + h / 2, bx + bw + gap - 0.06, y + h / 2)
    return bw


def bignum(slide, x, y, w, num, unit="", size=120, color=INK, unit_size=30):
    text(slide, x, y, w, size / 72 * 1.15, [[(num, {}), (unit, {"size": unit_size, "font": BODY, "color": INK2})]],
         size=size, font=HEAD, color=color, spacing=0.9)


def ev(slide, key, x, y, w, h, caption=None, fit="cover", desc=""):
    """Evidence image if captured; otherwise a clearly marked capture slot."""
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        p = A("assets", "authentic", key + ext)
        if os.path.exists(p):
            return evidence_frame(slide, p, x, y, w, h, caption=caption, fit=fit)
    rect(slide, x, y, w, h, fill=(222, 223, 221), line=HAIR, lw=0.6)
    mono(slide, x + 0.2, y + h / 2 - 0.3, w - 0.4, 0.6, "EVIDENCE TO CAPTURE · " + (desc or key), size=11, color=MUTE,
         align="c", anchor="m")
    if caption:
        mono(slide, x - 0.06, y + h + 0.12, w + 0.12, 0.3, caption, size=10, color=INK2, track=0.2)
