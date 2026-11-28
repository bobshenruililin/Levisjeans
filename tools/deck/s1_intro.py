"""I · Introduction · Bob · 0:00-2:30"""
from kit import *
from stypes import *
import mapviz as mv
import facts as F

SPK = "Bob"


def build(prs):
    # 1 · Cold open -------------------------------------------------------------
    s = closeup(prs, "knee", "", "", note="", ground=INDIGO)
    text(s, MX, 1.9, 4.25, 2.0, ["Teach Me", "Destructed"], size=56, font=HEAD, color=WHITE, spacing=0.92)
    text(s, MX, 3.75, 3.9, 1.2, "The global life of one pair of Levi's 501s", size=BODYPT, color=FADED, spacing=1.1)
    mono(s, MX, 6.35, 4.2, 0.6, "PC9 005013599  ·  GHAD2001  ·  GROUP 4", size=12, color=FADED,
         track=1.0)
    notes(s, """BOB · 0:00–0:25 · slide 1 · about 60 words
[Hold up the demonstration pair: torn knees facing the room.]

You can order a hole by number. These nine digits, zero-zero-five-zero-one, three-five-nine-nine, pick out a pair of Levi's 501s with both knees torn in the factory. The pair in my hand is a demonstration pair, not our code. For the next twenty minutes we follow our pair from cotton to checkout, into a wardrobe and out again.

[CUT ON: "out again."]

Evidence: Levi's Hong Kong listing for PC9 005013599, "Teach Me Destructed", men's 501 Original, distressed finish (checked 10 Nov 2026: sold out). The close-up is a GENERATED illustration of the pair, not a photograph of our item.""")

    # 2 · Label check ----------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, None, part="tag")
    text(s, MX, 1.55, 7.2, 2.4, "If you're wearing jeans, find the label.", size=60, font=HEAD, color=INK, spacing=0.95)
    text(s, MX, 4.25, 6.5, 0.8, "What does it say?", size=H2, font=HEAD, color=RED)
    # the woven label: returns on slide 40
    rect(s, 8.55, 1.75, 3.9, 3.9, fill=WHITE, line=HAIR, lw=0.6)
    for i, (t, sz, col) in enumerate([("100% COTTON", 22, INK2), ("W32 L32", 22, INK2), ("MADE IN", 30, INK),
                                       ("______", 30, RED)]):
        mono(s, 8.55, 2.15 + i * 0.78, 3.9, 0.6, t, size=sz, color=col, align="c", bold=(i >= 2), track=1.5)
    notes(s, """BOB · 0:25–0:40 · slide 2 · about 35 words
If you're wearing jeans, find the label. What does it say?

[Hold three full seconds. Let people look.]

Most of us found a size, a fibre and a country. Keep that answer. We will come back to it at the end.

[This beat returns on slide 40.]""")

    # 3 · The receipt ----------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, "pair", part="wallet", sources="Illustrative receipt. Prices: levi.com.hk listing for PC9 005013599, read 28 Nov 2026.")
    headline(s, "A receipt prices the jeans, not the water, the lungs or the drains.", w=6.9, h=1.6, size=H1)
    text(s, MX, 2.6, 6.4, 1.6, [[("Costs moved onto people outside the sale are ", {}), ("externalities", {"color": RED}),
                                 (". This talk is about who pays them.", {})]], size=BODYPT, color=INK2, spacing=1.15)
    rx, ry, rw = 8.4, 1.2, 4.1
    rect(s, rx, ry, rw, 5.45, fill=WHITE, line=HAIR, lw=0.6)
    lines = [("ILLUSTRATIVE RECEIPT", INK2, 11), ("GHAD2001 · GROUP 4", INK2, 11), ("", INK, 11),
             ("501 ORIGINAL", INK, 16), ("TEACH ME DESTRUCTED", INK, 16), ("PC9 005013599", INK2, 13),
             ("", INK, 11), (f"LIST PRICE   HK${F.PRICE_LIST:,}", INK2, 14), (f"SALE −83%    HK${F.PRICE_SALE}", INK, 18),
             ("SOLD OUT", RED, 12)]
    y = ry + 0.3
    for t, c, sz in lines:
        mono(s, rx + 0.3, y, rw - 0.6, 0.32, t, size=sz, color=c, bold=(sz >= 16), track=0.6)
        y += 0.36 if t else 0.18
    line(s, rx + 0.3, y + 0.12, rx + rw - 0.3, y + 0.12, color=HAIR, dash=True)
    y += 0.32
    for t in ("WATER", "WORKERS' LUNGS", "AFTER LAST WEAR"):
        mono(s, rx + 0.3, y, rw - 0.6, 0.32, t, size=14, color=INK2, track=0.6)
        mono(s, rx + 0.3, y, rw - 0.6, 0.32, "NOT PRICED", size=14, color=RED, align="r", bold=True, track=0.6)
        y += 0.42
    notes(s, """BOB · 0:40–1:05 · slide 3 · about 60 words
[Bring out the oversized receipt.]

Picture the receipt in the pocket. Our pair listed at eleven hundred and ninety-nine Hong Kong dollars and sold out at one hundred and ninety-nine, eighty-three per cent off. The receipt has room for that price. It has no line for the water the cotton drank, the dust a finisher breathed, or the drain a city has to clear. Economists call costs moved onto people outside the sale externalities. Keep this receipt. We will turn it over at the end.

[Pass the receipt to the side of the room; it comes back to Hanson.]

Evidence: the receipt is an illustration, not a transaction. Prices are from the levi.com.hk page for PC9 005013599, read 28 Nov 2026: list HK$1,199, sale HK$199 ("83% OFF"), every size sold out. Screenshot: assets/authentic/levi-hk-005013599-listing.png.""")

    # 4 · The record -----------------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, ["pair", "brand"], part="tag",
          sources="productinfo.levi.com, read 28 Nov 2026 · Levi's HK and US listings · France, AGEC law art. 13 (decree 2022-748)")
    headline(s, "A stage-by-stage record exists only where a law demands one.", w=8.8, h=1.3)
    stages = ["Fabric", "Weaving", "Dyeing", "Printing", "Cut & sew", "Processing", "Wash / laundry"]
    x0, y0 = MX, 2.3
    cw = [2.2, 2.75, 3.6]
    mono(s, x0 + cw[0], y0, cw[1], 0.3, "OUR PAIR · HONG KONG", size=12, color=INK, bold=True)
    mono(s, x0 + cw[0], y0 + 0.24, cw[1], 0.3, "PC9 00501-3599", size=12, color=INK2)
    mono(s, x0 + cw[0] + cw[1], y0, cw[2], 0.3, "SISTER CODE · SOLD IN FRANCE", size=12, color=INK, bold=True)
    mono(s, x0 + cw[0] + cw[1], y0 + 0.24, cw[2], 0.3, "PC9 00501-0162", size=12, color=INK2)
    for i, st in enumerate(stages):
        y = y0 + 0.66 + i * 0.47
        line(s, x0, y - 0.04, x0 + sum(cw), y - 0.04, color=HAIR, lw=0.5)
        text(s, x0, y + 0.02, cw[0], 0.4, st, size=20, color=INK2)
        mono(s, x0 + cw[0], y + 0.03, cw[1], 0.4, "no record", size=16, color=RED)
        mono(s, x0 + cw[0] + cw[1], y + 0.03, cw[2], 0.4, "Türkiye", size=16, color=INK, bold=True)
    evidence_frame(s, A("assets", "authentic", "productinfo-00501-0162.png"), 9.55, 1.55, 3.15, 4.4,
                   caption="productinfo.levi.com · PO 1000568530 · 28 Nov 2026", fit="cover")
    notes(s, """BOB · 1:05–1:40 · slide 4 · about 85 words
So we looked for the record. For jeans sold in France, Levi's publishes a page for every purchase order, with the country of each stage. A sister 501, code 0162: fabric, weaving, dyeing, sewing, finishing and laundry, all in Türkiye. Our code has no page. The US listing says "Made in China", and no listing names a factory. The difference is a law: France has required this record since 2023. Hong Kong shoppers get "Made in" and a blank. One honest limit: our pair sold out on the tenth of November. We never held it.

[Point to the red "no record" column, then to the screenshot.]

Evidence: productinfo.levi.com/products/00501-0162 lists 7 stages, all "Turkiye", for each purchase order (we counted about 246 PO records on 28 Nov 2026). productinfo.levi.com/products/00501-3599 returns "No product information found". The France record names countries, not factories. Legal basis: France's anti-waste and circular economy law (AGEC, 2020), art. 13-I, decree no. 2022-748: country of weaving, dyeing/printing and making-up, for textiles placed on the French market from 1 Jan 2023. The EU's textile Digital Product Passport is still being drafted (target 2027).""")

    # 5a · The map: our table of contents -----------------------------------------
    map_slide(prs, "m-overview", lit="all", upto=0, labels="sections", note="""BOB · 1:40–2:05 · slide 5 · about 60 words
So the pair itself is our map. [Touch each part of the demonstration pair as you name it.] The swing tag is the record. The left side, the cotton, the worn knee and a worker's hand, is before consumption. The right side, the rivet, the look, the care label and the wallet, is usage. The hems are after. The red thread joins them in the order we speak.

[The thread starts at the tag. Every map that returns shows it a little longer.]""")

    # 5b · Thesis, test and scale ---------------------------------------------------
    s = blank(prs, PAPER)
    frame(s, "intro", SPK, None, part="none")
    headline(s, "The jeans travel easily, as a price, a look and an idea. The wear is paid for in lungs, wages and drains, where the record stops.",
             w=11.6, h=2.0, size=H1)
    mono(s, MX, 3.35, 4, 0.3, "OUR TEST, AT EVERY STAGE", size=12, color=RED, bold=True, track=1.0)
    text(s, MX, 3.7, 6.6, 1.8, "Does the person who bears the health cost have a record of, or a say in, the decision that caused it?",
         size=28, font=HEAD, color=INK, spacing=1.05)
    mono(s, 7.9, 3.35, 4.8, 0.3, "EVERY SLIDE SAYS WHOSE EVIDENCE IT IS", size=12, color=INK2, bold=True, track=1.0)
    for i, (t, d) in enumerate([("THIS PAIR", "our code, its listings, its record"),
                                ("THIS BRAND", "Levi Strauss & Co. documents"),
                                ("THIS SECTOR", "denim and garment studies elsewhere")]):
        y = 3.75 + i * 0.72
        tag(s, 7.9, y, t, color=INK)
        text(s, 9.95, y + 0.02, 3.0, 0.5, d, size=18, color=INK2)
    text(s, 7.9, 5.95, 4.9, 0.6, "Sector evidence shows what can happen, not what happened to our pair.", size=18,
         color=INK2, spacing=1.1)
    notes(s, """BOB · 2:05–2:30 · slide 6 · about 70 words
Our argument in one sentence: the jeans travel easily, as a price, a look and an idea, and the wear is paid for in lungs, wages and drains, exactly where the record stops. Our test at every stage: does the person who bears the health cost have a record of, or a say in, the decision that caused it? Each slide tells you whether we are talking about this pair, this brand or the whole sector. Netanya starts where the blue cloth was still a crop.

[Silent handoff: Netanya steps forward as the opener appears.]""")
