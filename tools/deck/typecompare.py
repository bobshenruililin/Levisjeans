"""Type-direction comparison: the same three slides set in three type systems.

python3 tools/deck/typecompare.py  ->  build/typecompare/typecompare.pptx, .pdf, sheet.jpg

Only the type changes between rows, so the comparison is fair:
  A  Editorial serif (Vogue Business): serif headline, sans text, small-caps kicker
  B  Apple sans: one sans family, heavy and tightly tracked headline, quiet text
  C  Anthropic mix: sans headline, serif reading text
"""
import os, sys, subprocess, glob
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from PIL import Image, ImageDraw, ImageFont
from kit import *
import facts as F

OUT = A("build", "typecompare")
INTER_SB = subprocess.run(["fc-match", "-f", "%{file}", "Inter:semibold"], capture_output=True, text=True).stdout
os.makedirs(OUT, exist_ok=True)

THEMES = {
    "A": dict(name="A · Editorial serif (Vogue Business)",
              head="Newsreader", head_bold=False, head_track=-0.5, head_size=40,
              body=BODY, body_size=20, body_color=INK2,
              num="Newsreader", num_bold=False, kick=BODY),
    "B": dict(name="B · Apple sans",
              head="Inter", head_bold=True, head_track=-1.6, head_size=42,
              body="Inter", body_size=20, body_color=INK2,
              num="Inter", num_bold=True, kick="Inter"),
    "C": dict(name="C · Anthropic mix",
              head="Inter", head_bold=False, head_track=-0.8, head_size=40,
              body="Newsreader", body_size=23, body_color=INK2,
              num="Newsreader", num_bold=False, kick="Inter"),
}


def kicker(s, T, x, y, w, txt, color=INK2):
    text(s, x, y, w, 0.3, txt, size=12, font=T["kick"], color=color, bold=True, track=2.0, caps=True)


def head(s, T, x, y, w, h, txt, size=None, color=INK):
    text(s, x, y, w, h, txt, size=size or T["head_size"], font=T["head"], bold=T["head_bold"],
         track=T["head_track"], color=color, spacing=1.0)


def body(s, T, x, y, w, h, txt, color=None):
    text(s, x, y, w, h, txt, size=T["body_size"], font=T["body"], color=color or T["body_color"], spacing=1.15)


def hero_crop():
    """The classic 501 cut from the film's first frame (its paper already matches the slide)."""
    p = os.path.join(OUT, "hero-crop.jpg")
    if not os.path.exists(p):
        im = Image.open(A("assets", "film", "frames", "first-H1-16x9.jpg"))
        im.crop((1020, 0, 2820, 2160)).save(p, quality=90)
    return p


def slide_hook(prs, T):
    s = blank(prs)
    image(s, hero_crop(), 0.1, 0, h=SH)
    x = 6.9
    kicker(s, T, x, 1.3, 5.6, "Introduction")
    head(s, T, x, 1.68, 6.0, 3.0, ["We wear clothes to cover ourselves.", "So why do we pay for holes?"],
         size=T["head_size"] + 4)
    body(s, T, x, 4.95, 5.4, 1.2, "A Levi's 501, 1873 to today: the same pattern, now sold pre-ripped.")
    minimap(s, "knee")


def slide_evidence(prs, T):
    s = blank(prs)
    cover(s, A("assets", "anatomy", "S-laser.png"), 7.0, 0, SW - 7.0, SH)
    x = MX
    kicker(s, T, x, 1.0, 6.0, "Before · Sector evidence · Türkiye, 2007–11")
    head(s, T, x, 1.4, 6.0, 2.2, "Every rip on a new pair was made by a worker, not by wear.")
    text(s, x, 3.75, 3.9, 1.4, "71/74", size=88, font=T["num"], bold=T["num_bold"], color=RED,
         track=-2 if T["num_bold"] else -1)
    body(s, T, x + 3.85, 3.98, 2.4, 1.6,
         "former denim sandblasters had silicosis by 2011 (41 in 2007).")
    mono(s, x, 6.9, 6.0, 0.3, "Akgun et al. 2015, Chest 148(3)", size=10, color=INK2, track=0.2)
    minimap(s, "knee")


def slide_data(prs, T):
    s = blank(prs)
    x = MX
    kicker(s, T, x, 0.62, 8, "Usage · This pair")
    head(s, T, x, 0.98, 11.2, 1.5,
         f"A pair worn 100 times costs HK${F.cpw100:.0f} a wear, but you pay all HK${F.PRICE_LIST:,} on day one.")
    rows = [("Worn once", F.PRICE_LIST), ("Worn 30 times", F.cpw30), ("Worn 100 times", F.cpw100)]
    y0, bh, gap, x0, wmax = 3.05, 0.62, 0.42, 3.4, 6.9
    for i, (lab, v) in enumerate(rows):
        y = y0 + i * (bh + gap)
        body(s, T, x, y + 0.1, 2.7, bh, lab, color=INK)
        w = max(0.06, wmax * v / F.PRICE_LIST)
        rect(s, x0, y, w, bh, fill=(DENIM if i else INK))
        text(s, x0 + w + 0.18, y + 0.02, 2.6, bh, f"HK${v:,.0f}", size=30, font=T["num"], bold=T["num_bold"],
             color=INK, anchor="m")
    mono(s, x, 6.9, 8, 0.3, "levi.com.hk, PC9 005013599, list price, read 28 Nov 2026", size=10, color=INK2, track=0.2)
    minimap(s, "wallet")


def main():
    prs = new_deck()
    for k in "ABC":
        T = THEMES[k]
        for f in (slide_hook, slide_evidence, slide_data):
            f(prs, T)
    out = os.path.join(OUT, "typecompare.pptx")
    prs.save(out)
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", OUT, out], check=True, capture_output=True)
    for f in glob.glob(os.path.join(OUT, "p-*.png")):
        os.remove(f)
    subprocess.run(["pdftoppm", "-png", "-r", "96", os.path.join(OUT, "typecompare.pdf"), os.path.join(OUT, "p")], check=True)
    pages = sorted(glob.glob(os.path.join(OUT, "p-*.png")))
    tw, th = 960, 540
    pad, lab = 24, 64
    sheet = Image.new("RGB", (pad + 3 * (tw + pad), lab + 3 * (th + lab)), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    try:
        fnt = ImageFont.truetype(INTER_SB, 30)
    except OSError:
        fnt = ImageFont.load_default()
    for r, k in enumerate("ABC"):
        y = r * (th + lab)
        d.text((pad, y + 16), THEMES[k]["name"], fill=(22, 24, 29), font=fnt)
        for c in range(3):
            im = Image.open(pages[r * 3 + c]).convert("RGB").resize((tw, th), Image.LANCZOS)
            sheet.paste(im, (pad + c * (tw + pad), y + lab))
    sheet.save(os.path.join(OUT, "sheet.jpg"), quality=88)
    print("ok", len(pages), "pages ->", os.path.join(OUT, "sheet.jpg"))


if __name__ == "__main__":
    main()
