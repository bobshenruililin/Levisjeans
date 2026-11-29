"""Sources and backup slides (after the closing line)."""
from kit import *
from stypes import *
from sources import SOURCES


def build(prs):
    # ---------------------------------------------------------------- sources
    from sources import AI_DISCLOSURE
    srcs = sorted(SOURCES, key=lambda r: r[1].lstrip("'\"").lower())
    per = 18
    chunks = [srcs[i:i + per] for i in range(0, len(srcs), per)]
    for n, ch in enumerate(chunks, 1):
        s = blank(prs, PAPER)
        kicker(s, MX, 0.4, 8, f"Sources and credits  ·  {n} / {len(chunks)}")
        top = 0.85
        if n == 1:
            text(s, MX, top, 12.1, 1.1, AI_DISCLOSURE, size=10, color=INK, spacing=1.06)
            top = 2.05
        half = (len(ch) + 1) // 2
        for c, col in enumerate([ch[:half], ch[half:]]):
            paras = []
            for code, cit, url, *_ in col:
                paras.append([(cit, {})])
                paras.append([(url, {"size": 7.5, "color": INK2})])
            text(s, MX + c * 6.15, top, 5.95, 7.2 - top, paras, size=9.5, color=INK, spacing=1.02, para_space=2)
        notes(s, "Sources. Full bibliography with URLs and access dates: research/bibliography.md. Every on-slide number: research/claim-ledger.csv.")

    # ---------------------------------------------------------------- backup
    def backup(title, head, body_rows, note, scale=None, sources=""):
        s = blank(prs, PAPER)
        mono(s, MX, 0.4, 8, 0.3, "BACKUP · " + title, size=12, color=INK2, bold=True, track=1.0)
        if scale:
            scale_tag(s, scale)
        headline(s, head, w=11.6, h=1.3)
        for i, (k, v) in enumerate(body_rows):
            y = 2.25 + i * 0.95
            line(s, MX, y - 0.08, 12.73, y - 0.08, color=HAIR, lw=0.5)
            mono(s, MX, y, 3.0, 0.4, k, size=12, color=INK, bold=True, track=0.6)
            text(s, 3.8, y - 0.03, 8.9, 0.9, v, size=19, color=INK, spacing=1.08)
        if sources:
            mono(s, MX, 6.9, 12, 0.35, sources, size=10, color=INK2, track=0.2)
        notes(s, note)

    backup("WHY LEVI'S?", "We chose a brand that discloses more than most, so the gaps are its own.",
           [("SUPPLIER MAP", "500+ Tier 1 facilities named; 2021 coverage 99.5% Tier 1, 94% Tier 2 (different denominators)."),
            ("LIFE-CYCLE STUDY", "A public, ISO-conforming LCA of the 501 (2015)."),
            ("FRANCE RECORDS", "Country of each stage per purchase order, because French law requires it."),
            ("STILL MISSING", "No link from our code to a factory; no health indicator; no shipment trace.")],
           "If asked why not a fast-fashion brand: Levi's is a best case for disclosure, so what is missing here is likely missing elsewhere too. FY2025 10-K: ~32 sourcing countries.",
           scale="brand", sources="LS&Co. supplier map and 2021 disclosure · LCA 2015 · productinfo.levi.com · FY2025 Form 10-K")
    backup("IS SECOND-HAND TRADE GOOD FOR GHANA?", "Yes, for livelihoods. Our question is who pays for the residue.",
           [("LIVELIHOODS", "Traders, tailors and washers at Kantamanto earn by repairing and reselling imported clothes."),
            ("AFFORDABILITY", "Used clothing is cheaper than new for many households."),
            ("THE RESIDUE", "≈ 40% leaves as waste (The Or Foundation, advocacy estimate); the city pays to clear it."),
            ("LOCAL AGENCY", "Traders' association KOBA took part in the ARC launch (2 Oct 2026).")],
           "Brooks (2015): the trade is neither simply charity nor dumping. Our recommendation is fees that follow the export, not a ban on exports.",
           scale="sector", sources="The Or Foundation · Brooks (2015) Clothing Poverty · GNA / B&FT reports on the ARC launch, Oct 2026")
    backup("WHERE WAS OUR PAIR MADE?", "We know a country, not a factory, and we say so on every slide.",
           [("THIS PAIR", "HK listing: no origin. US listing (10 Nov 2026): Made in China. No EU/France record for 00501-3599."),
            ("THIS BRAND", "Supplier map, LCA, France records for other codes (e.g. 00501-0162: all stages Türkiye)."),
            ("THIS SECTOR", "Studies of comparable workers and places: Türkiye, Bangladesh, Guangdong, Accra."),
            ("WHAT WE DID NOT DO", "Hold the pair, test it, or trace its shipment. It sold out on 10 Nov 2026.")],
           "Use if challenged on generalising from sector evidence to our pair.", scale=["pair", "brand", "sector"],
           sources="levi.com.hk · levi.com (group record) · productinfo.levi.com, 28 Nov 2026")
    backup("COTTON AND FORCED LABOUR", "Uzbekistan ended systemic forced labour in its harvest; abuse of farmers persists.",
           [("2021 HARVEST", "ILO monitoring: free of systemic and systematic forced labour."),
            ("MARCH 2022", "The Cotton Campaign lifts its boycott."),
            ("2026", "Human Rights Watch reports coercion of cotton and wheat farmers under state targets."),
            ("FOR OUR PAIR", "Cotton origin unknown; sector context only.")],
           "Use if asked about the Aral Sea region today.", scale="sector",
           sources="ILO (2022) · Human Rights Watch (2026) 'Farmers have no freedom'")
    backup("LIFE-CYCLE DETAIL", "Climate impact peaks at home and in the mill; water peaks in the field.",
           [("CLIMATE 33.4 KG CO₂e", "care 12.5 · fabric 9.0 · transport/retail 3.8 · fibre 2.9 · cut/sew/finish 2.6 · sundries 1.7 · end of life 0.9"),
            ("WATER 3,781 L", "fibre 2,565 (68%) · care ≈ 23% · other ≈ 9%"),
            ("CARE SAVINGS", "Washing every 10 wears instead of 2 cuts care energy, water and climate impact by up to ≈ 80% (company model)."),
            ("LIMITS", "Modelled medium-stonewash 501 with historical sourcing; not our code.")],
           "Company LCA (with Industrial Ecology Consultants), ISO 14040/44. Verify exact figures against the PDF before quoting beyond the slide.",
           scale="brand", sources="Levi Strauss & Co. (2015) The Life Cycle of a Jean")
