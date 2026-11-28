"""Slide types: opener, map, close-up, statement. Evidence slides compose kit parts."""
import os
from PIL import Image
from kit import *
import mapviz as mv
import geometry as g

PLACE_DIR = A("build", "placeholders")
os.makedirs(PLACE_DIR, exist_ok=True)

CLOSEUP_FILES = {"cotton": "C1-cotton", "hand": "C2-hand", "knee": "C3-knee", "tag": "C4-tag", "rivet": "C5-rivet",
                 "culture": "C6-culture", "care": "C7-carelabel", "wallet": "C8-wallet", "hems": "C9-hems",
                 "materials": "C10-materials"}


def closeup_path(part):
    f = CLOSEUP_FILES[part]
    for ext in (".png", ".jpg", ".webp"):
        p = A("assets", "anatomy", f + ext)
        if os.path.exists(p):
            return p, False
    # placeholder: magnified crop of the current map photo around the part
    src = Image.open(mv.photo_path()).convert("RGB")
    sw, sh = src.size
    k = sw / g.W
    if part == "materials":
        ax, ay = g.CX, g.y_at(20)
    else:
        ax, ay = g.PART[part]["anchor"]
    cw = g.cm(30)
    ch = cw * 9 / 16
    box = [int((ax - cw * 0.35) * k), int((ay - ch / 2) * k), int((ax + cw * 0.65) * k), int((ay + ch / 2) * k)]
    im = src.crop(box).resize((1920, 1080), Image.LANCZOS)
    p = os.path.join(PLACE_DIR, f + ".png")
    im.save(p)
    return p, True


# ---------------------------------------------------------------- opener (deep indigo)
TAGS = {"intro": "T01-tag", "before": "T02-tag", "usage": "T03-tag", "after": "T04-tag", "concl": "T05-tag"}


def opener(prs, section, number, name, questions, speakers, note, question=None, mapargs=None):
    """v3 opener = section divider + map, on the paper ground (no cut-outs: the classic 501 is
    photographed on the slide's own grey). Left: kicker, the section's re-hook question, the brief's
    questions in one quiet block, the speakers. Right: the pair, the thread grown to this section."""
    s = blank(prs, PAPER)
    px0 = SW - mv.PW - 0.3
    if mapargs:
        ov = mv.render_overlay(**mapargs)
        mv.place_photo(s, ov, px0=px0)
    w = px0 - MX - 0.45
    kicker(s, MX, 0.85, w, f"{number}  ·  {name}")
    if question:
        text(s, MX, 1.3, w, 3.1, question, size=46, font=HEAD, color=INK, spacing=0.98)
    text(s, MX, 4.55, w - 0.4, 1.9, [[(q, {})] for q in questions], size=15, color=INK2, spacing=1.12, para_space=4)
    kicker(s, MX, 6.75, w, speakers, color=INK, size=12)
    notes(s, note)
    return s


# ---------------------------------------------------------------- map slides
def map_slide(prs, name, note, lit="all", upto=None, current=None, frame_part=None, labels="sections",
              section=None, question=None, speaker=None, dim_soft=None, extra=None):
    s = blank(prs, PAPER)
    ov = mv.render_overlay(name, lit=lit, upto=upto, current=current, frame_part=frame_part, dim_soft=dim_soft)
    mv.place_photo(s, ov)
    if labels == "sections":
        mv.section_labels(s, lit=(lit if isinstance(lit, str) and lit in mv.LABEL_POS else None))
    elif labels == "part" and current:
        mv.part_label(s, current)
    if question:
        ax, _ = mv.to_slide(*g.PART[current]["anchor"]) if current else (0, 0)
        right = (ax < SW / 2)
        x = (mv.PX0 + mv.PW + 0.3) if right else MX
        w = SW - MX - x if right else (mv.PX0 - 0.3 - MX)
        text(s, x, 2.6, w, 2.6, question, size=H2, font=HEAD, color=INK, spacing=1.0)
    if extra:
        extra(s)
    notes(s, note)
    return s


# ---------------------------------------------------------------- close-up
COL = 4.85   # text column width on close-ups


def closeup(prs, part, head, kicker, note, sub=None, ground=PAPER, color=INK, scale=None, head_size=40):
    """Editorial split: a text column on paper (or indigo), the macro photograph on the right."""
    s = blank(prs, ground)
    p, placeholder = closeup_path(part)
    cover(s, p, x=COL, y=0, w=SW - COL, h=SH)
    if head:
        hs = head_size if len(head) < 45 else 34
        text(s, MX, 0.95, COL - MX - 0.35, 3.6, head, size=hs, font=HEAD, color=color, spacing=0.98)
    if sub:
        text(s, MX, 4.55, COL - MX - 0.4, 2.0, sub, size=BODYPT, color=(FADED if ground == INDIGO else INK2), spacing=1.12)
    notes(s, note)
    return s


# ---------------------------------------------------------------- statement (paper, one sentence)
def statement(prs, section, speaker, line1, line2=None, note="", part=None, scale=None, size=60, red_line2=False,
              sources=""):
    s = blank(prs, PAPER)
    frame(s, section, speaker, scale, part=part, sources=sources)
    text(s, MX, 1.9, 11.5, 3.0, line1, size=size, font=HEAD, color=INK, spacing=0.96)
    if line2:
        text(s, MX, 4.75, 11.0, 1.6, line2, size=H2, font=HEAD, color=(RED if red_line2 else INK2), spacing=1.0)
    notes(s, note)
    return s
