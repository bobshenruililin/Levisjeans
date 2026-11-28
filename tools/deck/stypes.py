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
def opener(prs, section, number, name, questions, speakers, note):
    s = blank(prs, INDIGO)
    mono(s, MX, 0.5, 6, 0.3, f"{number} / 05", size=LABEL, color=FADED, track=1.0)
    text(s, MX, 1.15, 8.2, 2.2, name, size=64, font=HEAD, color=WHITE, spacing=0.95)
    paras = [[(q, {})] for q in questions]
    text(s, MX, 3.75, 7.4, 2.6, paras, size=BODYPT, color=FADED, spacing=1.12, para_space=8)
    mono(s, MX, 6.75, 6, 0.3, speakers, size=LABEL, color=COPPER, track=1.0, bold=True)
    mm = A("assets", "anatomy", "guide", "opener", f"{section}.png")
    if os.path.exists(mm):
        image(s, mm, 9.15, 0.55, h=6.4)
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
        if section:
            mono(s, x, 2.35, w, 0.3, SECTION_FULL[section] + (f"  ·  {speaker.upper()}" if speaker else ""), size=12,
                 color=INK2)
        text(s, x, 2.75, w, 2.6, question, size=H2, font=HEAD, color=INK, spacing=1.0)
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
    if kicker:
        mono(s, MX, 0.5, COL - MX - 0.3, 0.3, kicker, size=12, color=(FADED if ground == INDIGO else INK2), track=1.0)
    if head:
        text(s, MX, 0.95, COL - MX - 0.35, 3.6, head, size=head_size, font=HEAD, color=color, spacing=0.98)
    if sub:
        text(s, MX, 4.55, COL - MX - 0.4, 2.0, sub, size=BODYPT, color=(FADED if ground == INDIGO else INK2), spacing=1.12)
    lab = "GENERATED" if not placeholder else "PLACEHOLDER"
    tag(s, SW - 0.35 - 1.55, 6.92, lab, size=10, color=RED, w=1.55, hole=True)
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
