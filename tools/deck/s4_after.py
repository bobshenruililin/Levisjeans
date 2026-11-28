"""IV · After consumption · Yewon 14:40-17:20"""
import os
from kit import *
from stypes import *
import mapviz as mv
import facts as F

Y = "Yewon"
QUESTIONS = ["Is the pair resold, recycled or thrown away?",
             "Where do the mid- and long-term health costs fall?",
             "Who lives with the environmental and social effects?"]


def build(prs):
    opener(prs, "after", "04", "After consumption", QUESTIONS, "YEWON", note="""YEWON · 14:40–14:48 · opener · about 15 words
After consumption: where the pair goes when we are done with it, and who lives with it.""")
    map_slide(prs, "m-after-hems", lit="after", upto=10, current="hems", labels="part", section="after", speaker=Y,
              question="Does circularity remove harm, or move it?", note="""YEWON · 14:48–14:56 · map · about 15 words
[Touch both hems of the demonstration pair.]
The thread drops to the hems. Does circularity remove harm, or move it?""")
    closeup(prs, "hems", "Two hems, two futures.", "04 · THE HEMS · YEWON",
            sub="One repaired for a second wearer. One fraying into waste.", note="""YEWON · 14:56–15:06 · close-up · about 20 words
Two hems, two futures. One is repaired and ready for a second wearer. The other is fraying into waste.

Evidence: GENERATED close-up.""")

    # ---------------------------------------------------------------- the bin
    s = blank(prs, PAPER)
    frame(s, "after", Y, ["sector", "pair"], part="hems",
          sources="HK EPD, Monitoring of Solid Waste in Hong Kong: Waste Statistics for 2024 (Dec 2025), Tables 2.x, Plates 3.3 and 3.6")
    headline(s, "Hong Kong buries 400 tonnes of textiles a day and exports most of what it recovers.", w=11.6, h=1.3)
    genimg(s, "S-bag", MX, 1.95, 4.3, 4.4)
    x = 5.3
    bignum(s, x, 1.85, 3.6, "400", "", size=96)
    text(s, x, 3.35, 3.3, 1.0, "tonnes of textiles a day to landfill, 2024 (3.8% of waste)", size=17, color=INK2, spacing=1.05)
    rows = [("25,100 t", "recovered in the year"), ("66%", "of it “delivered outside Hong Kong”"),
            ("HK$1,458", "declared per tonne: under HK$1 for our pair")]
    for i, (n, d) in enumerate(rows):
        y = 1.95 + i * 1.02
        line(s, 8.95, y - 0.08, 12.73, y - 0.08, color=HAIR, lw=0.5)
        text(s, 8.95, y, 3.8, 0.55, n, size=28, font=HEAD, color=(RED if i == 2 else INK))
        text(s, 8.95, y + 0.5, 3.8, 0.5, d, size=15, color=INK2)
    text(s, x, 5.2, 7.4, 1.2, [[("A declaration is not proof of processing: ", {"color": RED}),
                                ("only a receiving facility's records show what happened next.", {})]],
         size=20, color=INK, spacing=1.1)
    notes(s, """YEWON · 15:06–15:40 · slide · about 75 words
Putting jeans in a collection bin takes seconds. In 2024 Hong Kong sent four hundred tonnes of textiles to landfill every day. It recovered about twenty-five thousand tonnes in the whole year, and two thirds of that was recorded as "delivered outside Hong Kong for recycling". Those exports were declared at fourteen hundred and fifty-eight dollars a tonne. Our pair listed at eleven hundred and ninety-nine; it would leave Hong Kong worth less than a dollar. And a declaration is not proof of processing.

Evidence: EPD (2024 statistics, published 22 Dec 2025): textiles disposed 400 tpd (3.8% of MSW; domestic 236, C&I 164). Recovered textiles 25.1 kt: 16.6 kt delivered outside HK for recycling (66%), 8.5 kt recycled locally. Plate 3.6: textiles exported for recycling, 16.6 kt valued HK$24.166m = HK$1,458/tonne (C&SD trade statistics). A men's 501 weighs roughly 0.6–0.7 kg → ≈ HK$0.9–1.0 (our estimate). Figures cover all textiles, not only clothing. Scale: SECTOR (city data), PAIR (price comparison).""")

    # ---------------------------------------------------------------- the first border
    s = blank(prs, PAPER)
    frame(s, "after", Y, "sector", part="hems",
          sources="European Environment Agency, Circularity Metrics Lab: EU export of used textiles (modified 14 Apr 2026), data to 2025")
    headline(s, "An export records the first border a bale crosses, not whether anyone wears it.", w=11.6, h=1.3)
    for i in range(100):
        sx = MX + (i % 10) * 0.36
        sy = 2.25 + (i // 10) * 0.36
        if i < 48:
            rect(s, sx, sy, 0.3, 0.3, fill=DENIM)
        elif i < 91:
            rect(s, sx, sy, 0.3, 0.3, fill=FADED)
        else:
            rect(s, sx, sy, 0.3, 0.3, line=HAIR, lw=0.75)
    for lab, col, yy in [("ASIA 48%", INK, 2.25), ("AFRICA 43%", INK, 2.25 + 5 * 0.36), ("OTHER 9%", INK2, 2.25 + 9 * 0.36)]:
        mono(s, MX + 3.75, yy + 0.05, 2.2, 0.3, lab, size=12, color=col, bold=True)
    mono(s, MX, 5.95, 5, 0.3, "1 SQUARE = 1% OF EXPORT WEIGHT", size=10, color=INK2)
    text(s, 7.0, 2.2, 5.7, 1.2, [[(">1.44", {"font": HEAD, "size": 60}), (" million tonnes", {"color": INK2})]],
         size=BODYPT, color=INK)
    text(s, 7.0, 3.35, 5.7, 1.4, "of used textiles left the EU in 2025, mostly to Pakistan and the United Arab Emirates first.",
         size=22, color=INK, spacing=1.1)
    text(s, 7.0, 4.75, 5.7, 1.4, "Customs counts tonnes and destinations. Nobody counts second wears.", size=22,
         color=RED, spacing=1.1)
    notes(s, """YEWON · 15:40–16:05 · slide · about 55 words
Europe shows the same gap at scale. In 2025 more than one point four million tonnes of used textiles left the EU, nearly half to Asia and forty-three per cent to Africa. A bale can be sorted and sold on again across another border. Customs records tonnes and the first destination. Nobody records whether a pair found a second wearer.

Evidence: EEA Circularity Metrics Lab (published 27 Feb 2025, modified 14 Apr 2026): >1.44 Mt in 2025 (3.2 kg per person); Asia 48%, Africa 43%; Pakistan and the UAE imported by far the most over 2005–2025. "Available evidence suggests that exported textiles to Africa are mostly reused while textiles exported to Asia are mostly recycled or re-exported, but for both regions some end up in dumps or burned." Scale: SECTOR.""")

    # ---------------------------------------------------------------- Accra
    s = blank(prs, PAPER)
    frame(s, "after", Y, "sector", part="hems",
          sources="The Or Foundation (advocacy) Kantamanto estimates · Atmos (2022) · Accra Metropolitan Assembly · WHO solid waste and health · Brooks (2015) Clothing Poverty")
    headline(s, "In Accra, about four in ten second-hand garments leave the market as waste.", w=11.6, h=1.3)
    if os.path.exists(A("assets", "authentic", "kantamanto-photo.jpg")):
        ev(s, "kantamanto-photo", MX, 2.2, 5.2, 3.9, caption="KANTAMANTO MARKET, ACCRA")
    else:
        genimg(s, "S-bale", MX, 2.0, 5.2, 4.3)
        mono(s, MX, 6.42, 4.2, 0.25, "A BALE LIKE THOSE SOLD AT KANTAMANTO", size=9, color=INK2, track=0.6)
    mono(s, 6.35, 2.2, 6.3, 0.3, "THE OR FOUNDATION (ADVOCACY GROUP) ESTIMATES", size=11, color=INK2, bold=True, track=0.6)
    text(s, 6.35, 2.55, 6.4, 0.9, "≈ 15 million garments a week arrive; ≈ 40% leave as waste.", size=22, color=INK,
         spacing=1.08)
    for i, (k, v) in enumerate([("MONTHS", "Cloth in drains → floods → contaminated water, cholera risk."),
                                ("MONTHS", "Open burning → fine particles and fumes."),
                                ("DAILY", "Porters, mostly young women, carry the bales on their heads."),
                                ("YEARS", "Dyes and fibres in dumps and on the shore.")]):
        y = 3.6 + i * 0.62
        mono(s, 6.35, y + 0.04, 1.2, 0.3, k, size=11, color=RED, bold=True)
        text(s, 7.55, y, 5.2, 0.6, v, size=18, color=INK, spacing=1.05)
    notes(s, """YEWON · 16:05–16:45 · slide · about 85 words
In Accra, Kantamanto market employs thousands of traders who repair and resell Europe's and Asia's clothes; they make a living from it. But The Or Foundation, an advocacy group, estimates that about fifteen million garments arrive each week, and four in ten leave as waste. Within months, cloth blocks drains, floods spread contaminated water and cholera risk, and burning releases fine particles. Every day, young women porters carry the bales on their heads. Over years, dyes and fibres stay in dumps and on the shore. Brooks calls this the hidden world of second-hand clothing.

Evidence: The Or Foundation estimates (~15 million items/week; ~40% leave as waste) are local advocacy estimates, not a global waste rate. Atmos (2022) on kayayei porters; peer-reviewed: Frontiers in Public Health (2024) on female head porters' work conditions. Accra Metropolitan Assembly on textiles in drains. WHO compendium on solid waste and health (flooding, vector breeding, open burning). Brooks, A. (2015) Clothing Poverty: The Hidden World of Fast Fashion and Second-Hand Clothes. These are exposure pathways, not diagnosed illness per bale. Scale: SECTOR.""")

    # ---------------------------------------------------------------- sorting table
    s = blank(prs, PAPER)
    frame(s, "after", Y, ["sector", "brand"], part="hems",
          sources="Directive (EU) 2025/1892, Art. 22a–22d (in force 16 Oct 2025) · Circle Economy / Apparel Recovery Coalition, 29 Sept 2026 · LS&Co. 2025 metrics")
    headline(s, "Europe's producer fees stop at Europe's border; Accra's costs do not.", w=11.6, h=1.0)
    genimg(s, "S-sorting", MX, 1.85, 12.13, 2.75)
    for i, (k, v) in enumerate([("REUSE", "Needs another wearer and local demand."), ("FIBRE", "Needs a suitable textile and a processor."),
                                ("SAFE DISPOSAL", "Needs someone to pay for the residue.")]):
        x = MX + 0.9 + i * 3.95
        mono(s, x, 4.78, 3.6, 0.3, k, size=12, color=(RED if i == 2 else INK), bold=True, track=1.0)
        text(s, x, 5.08, 3.6, 0.6, v, size=16, color=INK2, spacing=1.05)
    for i, (k, v, col) in enumerate([("EU · BY 17 APRIL 2028", "Every member state must run a textile producer-responsibility scheme. Fees stay in Europe.", INK),
                                      ("ACCRA · 29 SEPT 2026", "Four brands launch a voluntary Apparel Recovery Coalition with The Or Foundation. Levi's is not one of them.", INK)]):
        x = MX + i * 6.15
        mono(s, x, 5.72, 5.9, 0.3, k, size=11, color=INK2, bold=True, track=0.8)
        text(s, x, 6.0, 5.8, 0.9, v, size=16, color=col, spacing=1.08)
    notes(s, """YEWON · 16:45–17:20 · slide · about 75 words
At the sorting table a garment has three futures: another wearer, usable fibre, or disposal that somebody has to pay for. Europe now makes producers pay for textile collection: every member state must run a scheme by April 2028. But those fees stay in Europe. In September, four brands launched a voluntary coalition in Accra to test paying across the border. Levi's is not one of them. Hanson brings the thread home.

[Handoff: Hanson steps forward as the opener appears.]

Evidence: Directive (EU) 2025/1892 amending the Waste Framework Directive: EPR schemes for textiles and footwear within 30 months of entry into force (16 Oct 2025 → 17 Apr 2028); no automatic transfer of fees to destination countries. Apparel Recovery Coalition launched at Kantamanto on 29 Sept 2026: H&M Group, Inditex, BESTSELLER, adidas, with The Or Foundation; Circle Economy facilitates; voluntary contributions 2026–27. Levi's FY2025 US figures: ~21,000 units reclaimed or extended and ~8,000 resold (categories are not a conversion rate). Scale: SECTOR, BRAND.""")
