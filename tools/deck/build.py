"""Build the deck: python3 tools/deck/build.py [--pdf] [--png]"""
import os, sys, subprocess, glob
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kit import *
import openerart
import s1_intro

SECTIONS = [s1_intro]
for name in ("s2_before", "s3_usage", "s4_after", "s5_concl", "s6_backup"):
    try:
        SECTIONS.append(__import__(name))
    except ModuleNotFoundError:
        pass


def main():
    openerart.render_all()
    import minimaps
    minimaps.render_all()
    prs = new_deck()
    for m in SECTIONS:
        m.build(prs)
    out = A("build", "teach-me-destructed.pptx")
    prs.save(out)
    print("slides:", len(prs.slides), "->", out)
    if "--pdf" in sys.argv or "--png" in sys.argv:
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", A("build"), out],
                       check=True, capture_output=True)
        print("pdf ok")
    if "--png" in sys.argv:
        d = A("build", "preview")
        os.makedirs(d, exist_ok=True)
        for f in glob.glob(os.path.join(d, "*.png")):
            os.remove(f)
        subprocess.run(["pdftoppm", "-png", "-r", "72", A("build", "teach-me-destructed.pdf"), os.path.join(d, "s")],
                       check=True)
        print("png ok")


if __name__ == "__main__":
    main()
