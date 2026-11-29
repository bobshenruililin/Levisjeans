"""I · Introduction · Bob · 0:00-2:40 (v3: film, hook, live search, the classic 501)"""
import os
from pptx.util import Inches
from kit import *
from stypes import *
import mapviz as mv
import facts as F

SPK = "Bob"
FILM = A("assets", "film", "hook-film-v2.mp4")
POSTER = A("assets", "film", "hook-v2-poster.jpg")
CLASSIC = A("assets", "authentic", "levi-501-classic")


def _crop(src, box, out):
    from PIL import Image
    p = A("build", "deriv", out)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if not os.path.exists(p) or os.path.getmtime(p) < os.path.getmtime(src):
        im = Image.open(src).convert("RGB")
        W, H = im.size
        im.crop((int(box[0] * W), int(box[1] * H), int(box[2] * W), int(box[3] * H))).save(p, quality=92)
    return p


AUTOPLAY = """<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst>
<p:par><p:cTn id="3" fill="hold"><p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="4" fill="hold"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect"><p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst>
<p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="16083" fill="hold"/><p:tgtEl><p:spTgt spid="SPID"/></p:tgtEl></p:cBhvr></p:cmd>
</p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par>
</p:childTnLst></p:cTn><p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst><p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
<p:video><p:cMediaNode vol="100000"><p:cTn id="7" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn><p:tgtEl><p:spTgt spid="SPID"/></p:tgtEl></p:cMediaNode></p:video>
</p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""


def _autoplay(slide, spid):
    """Start the film automatically when the slide appears (PowerPoint 'Start: Automatically')."""
    from lxml import etree
    sld = slide._element
    old = sld.find(qn("p:timing"))
    if old is not None:
        sld.remove(old)
    new = etree.fromstring(AUTOPLAY.replace("SPID", str(spid)).replace("\n", ""))
    ext = sld.find(qn("p:extLst"))
    if ext is not None:
        ext.addprevious(new)
    else:
        sld.append(new)


def build(prs):
    # 1 · The film ----------------------------------------------------------------
    s = blank(prs, (205, 205, 207))
    if os.path.exists(FILM):
        mv_ = s.shapes.add_movie(FILM, 0, 0, Inches(SW), Inches(SH), poster_frame_image=POSTER, mime_type="video/mp4")
        _autoplay(s, mv_.shape_id)
    else:
        cover(s, POSTER, 0, 0, SW, SH)
    notes(s, """BOB · 0:00–0:16 · the film · no words
[The film starts by itself, with sound. Sixteen seconds. Say nothing. Let the silence after the music land.]

[When the ripped pair appears and the piano note rings, click to the title.]

Evidence: a 16-second film made by our group. We fly across a pair of Levi's 501s at insect height along the route of our map: the twill becomes a cotton field, a seam becomes a road to the needle, a laser fades the cloth and opens the rip, a rivet becomes four real moments of the 501's culture, and the frayed hem becomes the real Jamestown beach in Accra. Generated shots: Higgsfield (GPT Image 2.6 frames from our real references; Seedance 2.5 video). Original music: ElevenLabs Music v2.5. Real images, never altered: US Patent 139,121 (1873); Levi's "Launderette" (BBH, 1985); Levi's REIIMAGINE with Beyoncé (2024); ROSÉ × Levi's (2026); Jamestown beach, Accra (Bella Webb / Vogue Business, 2025). Disclosed on the credits slide.""")


    # 2 · Title + the hook question -------------------------------------------------
    s = blank(prs, PAPER)
    image(s, _crop(A("assets", "film", "frames", "last-M0-16x9.jpg"), (0.27, 0, 0.73, 1), "hook-m0.jpg"), 0.15, 0, h=SH)
    x = 6.75
    kicker(s, x, 0.95, 6.0, "Teach Me Destructed  ·  GHAD2001 Group 4")
    text(s, x, 1.45, 6.0, 3.2, [[("We wear clothes to cover ourselves.", {})], [("So why do we pay for holes?", {"color": RED})]],
         size=46, font=HEAD, color=INK, spacing=0.98)
    text(s, x, 4.85, 5.6, 1.0, "The global life of one pair of Levi's 501s, from cotton field to landfill.", size=20, color=INK2,
         spacing=1.15)
    text(s, x, 6.6, 6.2, 0.3, "Bob · Netanya · Megan · Ian · Sylvia · Yewon · Hanson", size=13, color=INK, bold=True)
    notes(s, """BOB · 0:12–0:30 · title · about 45 words
We wear clothes to cover ourselves. So why do we pay for holes?

I'm Bob, and this is Group 4. For twenty minutes we follow one pair of Levi's 501s, our pair, from a cotton field to a landfill, and ask who really paid for that hole.

Evidence: the pair is "Teach Me Destructed", PC9 005013599, levi.com.hk. The image is our studio illustration of it (disclosed on the credits slide).""")

    # 3 · Stand up ------------------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, None, part="none")
    text(s, MX, 1.55, 6.6, 1.8, "Stand up if you're wearing jeans.", size=54, font=HEAD, color=INK, spacing=0.95)
    text(s, MX, 3.75, 6.4, 1.8, "Stay standing if you know which country made them.", size=36, font=HEAD, color=RED, spacing=1.0)
    genimg(s, "L-madein", 7.55, 1.6, 5.18, 3.45)
    notes(s, """BOB · 0:30–0:50 · stand up · about 40 words
Stand up if you're wearing jeans.

[Wait. About half the room stands.]

Stay standing if you know which country made them. You can check the label.

[Three seconds. Most people sit.]

Remember who is still standing. We'll come back to you at the end. Please sit down.

Evidence: participation beat; the result is whatever happens in the room. The woven label is a studio illustration (disclosed on the credits slide).""")

    # 4 · Levi's Hong Kong, live: "destructed" ----------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, "pair", part="none",
          sources="levi.com.hk: search \"destructed\", 28 Nov 2026 · our pair: PC9 005013599 listing, read 28 Nov 2026")
    kicker(s, MX, 0.62, 6.3, "Levi's HK · search “destructed” · 28 Nov")
    headline(s, "The holes are the product. And they don't hold their price.", y=0.98, w=6.2, h=1.6, size=36)
    for i, (big, small) in enumerate([("HK$199", "a ripped 501 '54 today: 82% off HK$1,099"),
                                       (f"HK${F.PRICE_SALE}", f"our pair, “Teach Me Destructed”: 83% off HK${F.PRICE_LIST:,}, sold out")]):
        y = 3.05 + i * 1.45
        text(s, MX, y, 2.9, 1.0, big, size=50, font=HEAD, color=INK)
        text(s, MX + 2.95, y + 0.18, 3.1, 1.0, small, size=17, color=INK2, spacing=1.12)
    evidence_frame(s, A("assets", "authentic", "levi-hk-destructed-search-2026-11-28.png"), 7.05, 0.62, 5.68, 4.16, fit="cover")
    notes(s, """BOB · 0:50–1:20 · live search · about 70 words
Here is Levi's Hong Kong this week. Search "destructed". The top result is a 501 with both knees torn open: one hundred and ninety-nine dollars, eighty-two per cent off. Our pair, "Teach Me Destructed", listed at eleven hundred and ninety-nine and sold out at one hundred and ninety-nine. We pay for the holes, then the holes go on sale. So who paid for the rest?

Evidence: screenshot of levi.com.hk search results for "destructed", 28 Nov 2026: Levi's Men's 501 '54 Jeans, HK$199, was HK$1,099, "82% Off Sale". Our pair: levi.com.hk listing for PC9 005013599, list HK$1,199, sale HK$199 ("83% OFF"), every size sold out (read 28 Nov 2026). Clearance prices show a markdown, not a typical price paid. Scale: THIS PAIR.""")

    # 5 · What a 501 is ------------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, "brand", part="none",
          sources="Levi's Vintage Clothing 1954 501 (style 501540110), product photograph, levi.com.hk · US Patent 139,121 (1873)")
    headline(s, "Five parts make a 501 a 501. None of them is a hole.", y=0.62, w=10.5, h=0.7, size=32)
    front = _crop(A("assets", "anatomy", "H1-map.png"), (0.17, 0.075, 0.83, 0.38), "classic-front.jpg")
    back = _crop(A(CLASSIC, "lvc1954-501-D1.jpg"), (0.12, 0.04, 0.92, 0.61), "classic-back.jpg")
    fx, fy, fw, fh = MX, 1.55, 6.05, 6.05 * 0.693
    bx, by, bw, bh = 6.85, 1.55, 5.88, 5.88 * 0.57 / 0.8
    image(s, front, fx, fy, w=fw, h=fh)
    image(s, back, bx, by, w=bw, h=bh)
    pf = lambda u, v: (fx + u * fw, fy + v * fh)
    pb = lambda u, v: (bx + (u - 0.12) / 0.8 * bw, by + (v - 0.04) / 0.57 * bh)
    parts = [(pf(0.282, 0.212), "Copper rivets, patented 1873"), (pf(0.505, 0.094), "Button fly"),
             (pb(0.60, 0.13), "Leather patch: two horses"), (pb(0.41, 0.345), "Red Tab"),
             (pb(0.665, 0.405), "Arcuate stitching")]
    lx = [MX, 3.85, 5.55, 8.6, 10.05]
    for k, ((ax, ay), lab) in enumerate(parts):
        n = str(k + 1)
        dot(s, ax, ay, 0.34, fill=COPPER, line=WHITE, lw=1.25)
        text(s, ax - 0.17, ay - 0.17, 0.34, 0.34, n, size=13, color=WHITE, bold=True, align="c", anchor="m")
        dot(s, lx[k] + 0.13, 6.32, 0.26, fill=COPPER)
        text(s, lx[k], 6.19, 0.26, 0.26, n, size=10, color=WHITE, bold=True, align="c", anchor="m")
        text(s, lx[k] + 0.36, 6.17, 3.2, 0.32, lab, size=14, color=INK)
    notes(s, """BOB · 1:20–1:45 · the classic 501 · about 60 words
This is what a Levi's 501 is: copper rivets, a button fly, a leather patch with two horses, the Red Tab and the curved stitching on the pocket. In 1873 Levi's patented a rivet so that work trousers would not tear. Today we pay extra for the tear. None of these five parts is a hole.

Evidence: back view is Levi's own product photograph of the Levi's Vintage Clothing 1954 501 (style 501540110), levi.com.hk, credited. The front waist is our studio image of a classic 501 (disclosed on the credits slide). Rivet: US Patent 139,121, J. W. Davis and Levi Strauss & Co., 20 May 1873. Scale: THIS BRAND.""")

    # 6 · The record -----------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, ["pair", "brand"], part="tag",
          sources="productinfo.levi.com, read 28 Nov 2026 · Levi's HK and US listings · France, AGEC law art. 13 (decree 2022-748)")
    headline(s, "In France, shoppers can see where each stage of a 501 was made. In Hong Kong, they can't.", w=8.8, h=1.3,
             size=32)
    stages = ["Fabric", "Weaving", "Dyeing", "Printing", "Cut & sew", "Processing", "Wash / laundry"]
    x0, y0 = MX, 2.3
    cw = [2.2, 2.75, 3.6]
    kicker(s, x0 + cw[0], y0, cw[1], "Our pair · Hong Kong", color=INK, size=11)
    code(s, x0 + cw[0], y0 + 0.26, cw[1], 0.3, "PC9 00501-3599", size=12, color=INK2)
    kicker(s, x0 + cw[0] + cw[1], y0, cw[2], "Sister code · France", color=INK, size=11)
    code(s, x0 + cw[0] + cw[1], y0 + 0.26, cw[2], 0.3, "PC9 00501-0162", size=12, color=INK2)
    for i, st in enumerate(stages):
        y = y0 + 0.66 + i * 0.47
        line(s, x0, y - 0.04, x0 + sum(cw), y - 0.04, color=HAIR, lw=0.5)
        text(s, x0, y + 0.02, cw[0], 0.4, st, size=20, color=INK2)
        text(s, x0 + cw[0], y + 0.03, cw[1], 0.4, "no record", size=18, color=RED)
        text(s, x0 + cw[0] + cw[1], y + 0.03, cw[2], 0.4, "Türkiye", size=18, color=INK, bold=True)
    evidence_frame(s, A("assets", "authentic", "productinfo-00501-0162.png"), 9.55, 1.75, 3.15, 4.2,
                   caption="productinfo.levi.com · PO 1000568530 · 28 Nov 2026", fit="cover")
    notes(s, """BOB · 1:45–2:15 · the record · about 75 words
So where was ours made? For jeans sold in France, Levi's publishes the country of every stage. A sister 501: all in Türkiye. Our code has no record, and no Hong Kong listing names a country. The difference is a law: France has required this since 2023. Our own limit: the pair sold out on the tenth of November, so we never held it.

[Point to the red "no record" column, then to the screenshot.]

Evidence: productinfo.levi.com/products/00501-0162 lists 7 stages, all "Turkiye", for each purchase order (about 246 PO records on 28 Nov 2026). productinfo.levi.com/products/00501-3599 returns "No product information found". The France record names countries, not factories. Legal basis: France's AGEC law (2020), art. 13-I, decree no. 2022-748: country of weaving, dyeing/printing and making-up, for textiles placed on the French market from 1 Jan 2023. The group's 10 Nov record of the US listing said "Made in China". The EU's textile Digital Product Passport is still being drafted (target 2027).""")

    # 7 · The map: our table of contents -----------------------------------------
    map_slide(prs, "m-overview", lit="all", upto=0, labels="sections", note="""BOB · 2:15–2:30 · the map · about 45 words
So the pair is our map. [Touch each part of the demonstration pair.] The left leg is before we buy it: cotton, the worn knee, a worker's hand. The right side is while we own it. The hems are after. The red thread joins them in the order we speak.""")

    # 8 · Argument and test ---------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, None, part="none")
    kicker(s, MX, 0.85, 8, "Our argument")
    headline(s, "The jeans cross borders easily, as a price, a look and an idea. The harm is paid in lungs, wages and drains, where the record stops.",
             y=1.25, w=11.6, h=2.0, size=34)
    kicker(s, MX, 3.6, 6, "Our test, at every stage", color=RED)
    text(s, MX, 3.98, 6.6, 1.8, "Does the person who bears the health cost have a record of, or a say in, the decision that caused it?",
         size=26, font=HEAD, color=INK, spacing=1.05)
    kicker(s, 7.9, 3.6, 4.8, "Every slide says whose evidence it is")
    for i, (t, d) in enumerate([("This pair", "our code, listings, record"),
                                ("This brand", "Levi's own documents"),
                                ("This sector", "garment studies elsewhere")]):
        y = 4.0 + i * 0.52
        kicker(s, 7.9, y + 0.04, 1.9, t, color=INK, size=11)
        text(s, 9.65, y, 3.1, 0.5, d, size=16, color=INK2)
    text(s, 7.9, 5.7, 4.0, 0.7, "Sector evidence shows what can happen, not what happened to our pair.", size=16,
         color=INK2, spacing=1.1)
    notes(s, """BOB · 2:30–2:50 · argument · about 55 words
Our argument: the jeans cross borders easily, as a price, a look and an idea; the harm is paid in lungs, wages and drains, where the record stops. Our test at every stage: does the person who pays the health cost have a record, or a say? Netanya starts where the cloth was a crop.

[Netanya steps forward as the next slide appears.]""")
