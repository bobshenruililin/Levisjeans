"""Print-ready props: HTML -> PDF (Playwright). Output: assets/props/*.pdf (+ PNG previews in build/props-preview)."""
import os, sys, subprocess, json, base64
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "deck"))
import facts as F

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(ROOT, "assets", "props")
SRC = os.path.join(ROOT, "build", "props-src")
os.makedirs(OUT, exist_ok=True)
os.makedirs(SRC, exist_ok=True)
FONTS = os.path.expanduser("~/.fonts")


def b64(path):
    return base64.b64encode(open(path, "rb").read()).decode()


FONTCSS = f"""
@font-face {{ font-family: 'Newsreader'; src: url(data:font/ttf;base64,{b64(os.path.join(FONTS, 'Newsreader-Static.ttf'))}); }}
@font-face {{ font-family: 'Plex'; font-weight: 400; src: url(data:font/ttf;base64,{b64(os.path.join(FONTS, 'IBMPlexMono-Regular.ttf'))}); }}
@font-face {{ font-family: 'Plex'; font-weight: 600; src: url(data:font/ttf;base64,{b64(os.path.join(FONTS, 'IBMPlexMono-SemiBold.ttf'))}); }}
"""

BASE = FONTCSS + """
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --ink:#16181D; --ink2:#4A5060; --red:#B3242B; --paper:#E8E9E7; --hair:#969CA8; --indigo:#141C2E; --copper:#A8612F; }
html, body { background: #fff; color: var(--ink); }
body { font-family: 'Inter', 'Helvetica Neue', Arial, sans-serif; }
.mono { font-family: 'Plex', monospace; letter-spacing: .06em; }
.serif { font-family: 'Newsreader', Georgia, serif; }
.page { width: 210mm; height: 297mm; position: relative; page-break-after: always; overflow: hidden; }
.crop { position:absolute; width: 6mm; height: 6mm; border-color: #999; border-style: solid; border-width: 0; }
"""

ITEMS = [("LUNGS", "71 of 74 former denim sandblasters had silicosis by 2011", "Akgun et al., Chest 2015",
          "Brand buyers fund dust and fume extraction", "workers who can see the air readings"),
         ("RIVER", "Heavy metals in 17 of 21 water and sediment samples, Xintang & Gurao", "Greenpeace East Asia 2010",
          "Dye houses treat effluent", "inspections with published results"),
         ("WAGE", f"This pair = {F.months_bd:.2f}".rstrip('0') + " months of a Bangladeshi entry garment wage", "ILO 2024; HK Labour Dept 2026",
          "A national employment-injury entitlement", "what households still pay for care"),
         ("DRAINS", "About 4 in 10 garments arriving in Kantamanto leave as waste", "The Or Foundation (advocacy estimate)",
          "Producer fees that reach receiving cities", "tonnes reaching a second wearer")]


def receipt_front(scale=1.0):
    s = scale
    return f"""
<div class="r" style="font-size:{s}em">
  <div class="mono small">ILLUSTRATIVE RECEIPT · NOT A TRANSACTION</div>
  <div class="mono small">GHAD2001 · GROUP 4 · HKU</div>
  <div class="rule"></div>
  <div class="mono big">501® ORIGINAL</div>
  <div class="mono big">TEACH ME DESTRUCTED</div>
  <div class="mono">PC9 005013599 · W32 L32</div>
  <div class="mono">100% COTTON</div>
  <div class="rule"></div>
  <div class="row mono"><span>LIST PRICE</span><span>HK${F.PRICE_LIST:,}</span></div>
  <div class="row mono"><span>MARKDOWN −83%</span><span>−HK${F.PRICE_LIST - F.PRICE_SALE:,}</span></div>
  <div class="row mono total"><span>TOTAL</span><span>HK${F.PRICE_SALE}</span></div>
  <div class="mono small red">SOLD OUT · LEVI.COM.HK · 10 NOV 2026</div>
  <div class="rule dash"></div>
  <div class="row mono"><span>WATER</span><span class="red b">NOT PRICED</span></div>
  <div class="row mono"><span>WORKERS' LUNGS</span><span class="red b">NOT PRICED</span></div>
  <div class="row mono"><span>A FAIR WAGE</span><span class="red b">NOT PRICED</span></div>
  <div class="row mono"><span>THE LAST WEAR</span><span class="red b">NOT PRICED</span></div>
  <div class="rule dash"></div>
  <div class="mono small center">KEEP THIS RECEIPT · TURN IT OVER AT THE END</div>
</div>"""


def receipt_back(scale=1.0, compact=False):
    rows = "".join(f"""
  <div class="item">
    <div class="mono b">{k}</div>
    <div class="serif claim">{v}</div>
    <div class="mono tiny">SOURCE · {src.upper()}</div>
    <div class="mono fix">→ {fix.upper()}</div>
    {"" if compact else f'<div class="mono tiny">MEASURE · {m.upper()}</div>'}
  </div>""" for k, v, src, fix, m in ITEMS)
    return f"""
<div class="r" style="font-size:{scale}em">
  <div class="mono red b head">WHO PAID FOR THE REST?</div>
  <div class="rule"></div>{rows}
  <div class="rule"></div>
  <div class="serif q">If value can travel across borders, why shouldn't responsibility?</div>
  <div class="mono tiny center">GHAD2001 · GROUP 4 · BOB · NETANYA · MEGAN · IAN · SYLVIA · YEWON · HANSON</div>
</div>"""


RCSS = """
.r { width: 100%; height: 100%; background: #fff; padding: 9% 10%; display: flex; flex-direction: column; gap: .55em; }
.r .mono { font-size: 1em; }
.r .small { font-size: .78em; color: var(--ink2); }
.r .tiny { font-size: .62em; color: var(--ink2); }
.r .big { font-size: 1.35em; font-weight: 600; }
.r .b { font-weight: 600; }
.r .red { color: var(--red); }
.r .center { text-align: center; }
.r .row { display: flex; justify-content: space-between; }
.r .total { font-size: 1.5em; font-weight: 600; border-top: 1.5px solid var(--ink); padding-top: .3em; }
.r .rule { border-top: 1px solid var(--hair); margin: .4em 0; }
.r .rule.dash { border-top: 1.5px dashed var(--hair); }
.r .head { font-size: 1.6em; }
.r .item { display: flex; flex-direction: column; gap: .15em; padding: .35em 0; border-bottom: 1px dashed var(--hair); }
.r .claim { font-size: 1.25em; line-height: 1.15; }
.r .fix { font-size: .85em; color: var(--ink); font-weight: 600; }
.r .q { font-size: 1.7em; line-height: 1.1; margin-top: .3em; }
"""


def doc(body, extra_css="", size="A4"):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>@page {{ size: {size}; margin: 0; }} {BASE}{RCSS}{extra_css}</style></head><body>{body}</body></html>"


def write(name, html):
    p = os.path.join(SRC, name + ".html")
    open(p, "w").write(html)
    return p


def main():
    jobs = []
    # 1. Oversized receipt: 140 x 297 mm strip on A4, duplex (flip on long edge)
    strip = "position:absolute; left:35mm; top:0; width:140mm; height:297mm; outline: .3pt dashed #bbb;"
    body = f"<div class='page'><div style='{strip}'>{receipt_front(1.38)}</div></div><div class='page'><div style='{strip}'>{receipt_back(1.18)}</div></div>"
    jobs.append(("receipt-oversized-duplex", write("receipt", doc(body))))
    # 2. Seat copies: 4-up A6, front page then back page (columns swapped for long-edge duplex)
    def grid(cells):
        return "<div class='page' style='display:grid;grid-template-columns:105mm 105mm;grid-template-rows:148.5mm 148.5mm;'>" + "".join(
            f"<div style='outline:.3pt dashed #bbb'>{c}</div>" for c in cells) + "</div>"
    f, b = receipt_front(0.62), receipt_back(0.6, compact=True)
    body = grid([f, f, f, f]) + grid([b, b, b, b])
    jobs.append(("receipt-seat-copies-4up-duplex", write("seats", doc(body))))
    # 3. Impossible care label (conceptual), A4 landscape, duplex
    care_front = """
<div class='page' style='width:297mm;height:210mm;display:flex;align-items:center;justify-content:center;background:#fff'>
 <div style='width:150mm;height:180mm;border:1px solid #969CA8;padding:14mm;display:flex;flex-direction:column;gap:7mm;align-items:center'>
  <div class='mono' style='font-size:11pt;color:#4A5060'>CONCEPTUAL CARE LABEL · GHAD2001 GROUP 4</div>
  <div class='mono' style='font-size:22pt;font-weight:600'>100% COTTON</div>
  <svg width='120mm' height='28mm' viewBox='0 0 480 112' fill='none' stroke='#16181D' stroke-width='5'>
   <path d='M10 30 L22 92 H88 L100 30'/><path d='M10 30 Q30 18 55 30 T100 30'/><text x='38' y='75' font-size='26' fill='#16181D' stroke='none' font-family='Plex'>30</text>
   <path d='M140 92 L180 22 L220 92 Z'/><path d='M150 30 L212 90 M212 30 L150 90'/>
   <rect x='250' y='26' width='66' height='66'/><circle cx='283' cy='59' r='24'/><circle cx='283' cy='59' r='4' fill='#16181D'/>
   <path d='M350 82 H460 L452 50 Q420 36 380 44 L350 82 Z'/><circle cx='400' cy='64' r='4' fill='#16181D'/><circle cx='416' cy='64' r='4' fill='#16181D'/>
  </svg>
  <div class='mono' style='font-size:14pt;text-align:center;line-height:1.6'>MACHINE WASH COLD · DO NOT BLEACH<br>TUMBLE DRY MEDIUM · HOT IRON IF NEEDED</div>
  <div class='mono' style='font-size:11pt;color:#4A5060;text-align:center'>AS PRINTED ON THE LEVI.COM.HK PAGE FOR PC9 005013599</div>
  <div class='mono' style='font-size:26pt;font-weight:600;margin-top:auto'>MADE IN ______</div>
 </div></div>"""
    care_back = """
<div class='page' style='width:297mm;height:210mm;display:flex;align-items:center;justify-content:center;background:#fff'>
 <div style='width:150mm;height:180mm;border:1px solid #969CA8;padding:14mm;display:flex;flex-direction:column;gap:6mm'>
  <div class='mono' style='font-size:11pt;color:#B3242B;font-weight:600'>CARE INSTRUCTIONS NOT PRINTED</div>
  <div class='serif' style='font-size:22pt;line-height:1.15'>Who washed the dye out of the river?</div>
  <div class='serif' style='font-size:22pt;line-height:1.15'>Who breathed the dust that made the tear?</div>
  <div class='serif' style='font-size:22pt;line-height:1.15'>Who pays when a worker is injured?</div>
  <div class='serif' style='font-size:22pt;line-height:1.15'>Who clears the drain after the last wear?</div>
  <div class='mono' style='font-size:10pt;color:#4A5060;margin-top:auto'>CONCEPTUAL PROP · NOT A REAL LABEL · NO BRAND AFFILIATION</div>
 </div></div>"""
    jobs.append(("impossible-care-label-duplex", write("care", doc(care_front + care_back, size="A4 landscape"))))
    # 4. Map card for Dr Park: A5 landscape
    mm_img = os.path.join(ROOT, "assets", "anatomy", "guide", "opener", "concl.png")
    img64 = b64(mm_img) if os.path.exists(mm_img) else ""
    card = f"""
<div class='page' style='width:210mm;height:148mm;background:#141C2E;color:#fff;padding:12mm;display:grid;grid-template-columns:1fr 62mm;gap:8mm'>
 <div style='display:flex;flex-direction:column;gap:4mm'>
  <div class='mono' style='font-size:8.5pt;color:#9DB0C8'>GHAD2001 · GROUP 4 · TEACH ME DESTRUCTED · PC9 005013599</div>
  <div class='serif' style='font-size:18pt;line-height:1.12'>The jeans travel easily, as a price, a look and an idea. The wear is paid for in lungs, wages and drains, where the record stops.</div>
  <div class='mono' style='font-size:8.5pt;color:#B3242B;font-weight:600;margin-top:2mm'>OUR TEST</div>
  <div style='font-size:11pt;line-height:1.35;color:#E8E9E7'>Does the person who bears the health cost have a record of, or a say in, the decision that caused it?</div>
  <div class='mono' style='font-size:8.5pt;line-height:1.9;color:#E8E9E7;margin-top:auto'>
   01 INTRODUCTION · THE TAG · BOB<br>02 BEFORE · COTTON, THE KNEE, A HAND · NETANYA, MEGAN<br>
   03 USAGE · RIVET, LOOK, CARE LABEL, WALLET · IAN, SYLVIA<br>04 AFTER · THE HEMS · YEWON<br>05 CONCLUSION · THE WHOLE PAIR · HANSON</div>
 </div>
 <div style='display:flex;align-items:center;justify-content:center'>{f"<img src='data:image/png;base64,{img64}' style='max-height:120mm;max-width:62mm'>" if img64 else ""}</div>
</div>"""
    jobs.append(("map-card-A5", write("card", doc(card, size="A5 landscape"))))

    js = os.path.join(SRC, "render.js")
    open(js, "w").write("""
const { chromium } = require('playwright');
(async () => {
  const jobs = JSON.parse(process.argv[2]);
  const b = await chromium.launch();
  const p = await b.newPage();
  for (const [name, html, out, prev] of jobs) {
    await p.goto('file://' + html, { waitUntil: 'load' });
    await p.waitForTimeout(300);
    await p.pdf({ path: out, preferCSSPageSize: true, printBackground: true });
  }
  await b.close();
})();
""")
    arg = json.dumps([[n, h, os.path.join(OUT, n + ".pdf"), ""] for n, h in jobs])
    subprocess.run(["node", js, arg], check=True)
    prev = os.path.join(ROOT, "build", "props-preview")
    os.makedirs(prev, exist_ok=True)
    for n, _ in jobs:
        subprocess.run(["pdftoppm", "-png", "-r", "40", os.path.join(OUT, n + ".pdf"), os.path.join(prev, n)], check=True)
    print("props:", [n for n, _ in jobs])


if __name__ == "__main__":
    main()
