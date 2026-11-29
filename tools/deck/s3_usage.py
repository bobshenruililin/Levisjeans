"""III · Usage & consumption · Ian 9:40-12:10 · Sylvia 12:10-14:40"""
import os
from kit import *
from stypes import *
import mapviz as mv
import facts as F

I, SY = "Ian", "Sylvia"
QUESTIONS = ["How is the pair advertised, and to whom?",
             "Is it worn and washed the same way everywhere?",
             "What does it do to the body, and to the budget?"]


def still(prs, key, credit, note, year):
    """Campaign still: full screen, no text but a credit line."""
    s = blank(prs, INDIGO)
    found = False
    for ext in (".jpg", ".png", ".webp", ".jpeg"):
        p = A("assets", "authentic", key + ext)
        if os.path.exists(p):
            cover(s, p)
            found = True
            break
    if not found:
        text(s, MX, 2.2, 11.5, 1.4, year, size=96, font=HEAD, color=WHITE)
        text(s, MX, 3.9, 11.5, 1.0, credit.title().replace("Levi'S", "Levi's"), size=30, font=HEAD, color=FADED)
        mono(s, MX, 6.9, 11, 0.3, "CAMPAIGN STILL: ADD THE OFFICIAL PRESS IMAGE AS assets/authentic/" + key + ".jpg", size=9,
             color=(70, 82, 110))
    else:
        tag(s, MX, 6.88, f"{year} · {credit}", size=10, color=INK)
    notes(s, note)
    return s


def build(prs):
    opener(prs, "usage", "03", "Usage & consumption", QUESTIONS, "Ian  ·  Sylvia",
           question="Feel the corner of your front pocket.",
           mapargs=dict(name="m-usage-rivet", lit="rivet", dim_soft="usage", upto=5, current="rivet"),
           note="""IAN · 9:40–9:55 · opener · about 35 words
Usage and consumption: how the pair is sold, to whom, and what it does once it is ours. If you have jeans on, feel the corner of your front pocket. That small piece of copper is where an idea begins.

[Pause two seconds while people find it.]""")
    closeup(prs, "rivet", "How does an idea become a global commodity?", "03 · THE RIVET · IAN",
            sub="US Patent 139,121, granted 20 May 1873.", note="""IAN · 9:58–10:08 · close-up · about 20 words
[Unfold the printed patent.]
This is the patent for that rivet, granted in 1873. How does one tailor's idea become a global commodity?

Evidence: GENERATED close-up. Patent: US 139,121, J. W. Davis and Levi Strauss & Co., 20 May 1873 (public domain).""")

    # ---------------------------------------------------------------- how an idea travels
    s = blank(prs, PAPER)
    frame(s, "usage", I, ["brand", "sector"], part="rivet",
          sources="US Patent 139,121 (1873) · US National Archives (2010) · Europeana, Denim and jeans · BASF archive (1897) · levi.com.hk, 28 Nov 2026")
    headline(s, "A rivet made to stop tears became a look that sells them.", w=12.1, h=1.0, size=32)
    steps = [("1 · INVENTION", "us-patent-139121", "1871–73: a Reno tailor rivets a labourer's pockets; the patent follows."),
             ("2 · DIFFUSION", None, "1890: the patent expires. The idea becomes everyone's."),
             ("3 · REINTERPRETATION", "japan-denim", "Okayama selvedge, K-pop, Bollywood: one garment, recombined local meanings."),
             ("4 · INVERSION", "levi-hk-005013599-listing", "Wear is now made in the factory: HK$1,199, cleared at HK$199.")]
    pw, gap = 2.85, 0.233
    for i, (lab, key, cap) in enumerate(steps):
        x = MX + i * (pw + gap)
        mono(s, x, 2.1, pw, 0.3, lab, size=12, color=(RED if i == 3 else INK), bold=True, track=0.8)
        if key == "japan-denim" and not os.path.exists(A("assets", "authentic", "japan-denim.jpg")):
            genimg(s, "C6-culture", x, 2.5, pw, 2.3)
        elif key:
            ev(s, key, x, 2.5, pw, 2.3, desc=key, fit=("contain" if key.startswith("us-patent") else "cover"))
        else:
            rect(s, x, 2.5, pw, 2.3, fill=WHITE, line=HAIR, lw=0.6)
            for j, (w, o) in enumerate([("jean", "← Gênes, Genoa"), ("denim", "← de Nîmes"), ("indigo", "← India; synthetic, Germany 1897")]):
                text(s, x + 0.2, 2.62 + j * 0.72, pw - 0.3, 0.4, w, size=24, font=HEAD, color=INK)
                mono(s, x + 0.2, 2.98 + j * 0.72, pw - 0.3, 0.3, o, size=10, color=INK2)
        text(s, x, 5.0, pw, 1.6, cap, size=18, color=INK, spacing=1.1)
    notes(s, """IAN · 10:08–10:53 · slide · about 95 words
In 1871 a Reno tailor, Jacob Davis, riveted the pockets of a labourer who kept tearing them. Levi Strauss helped pay for the 1873 patent; when it expired, the rivet became everyone's. Even the words travelled: jean from Genoa, denim from Nîmes, indigo from India. Japan, K-pop and Bollywood each gave the jeans new meanings. Then the inversion: a garment made to resist wear now sells its own damage.

Evidence: US National Archives (2010) Prologue blog, "Forever in Blue Jeans… and in Court": Davis's account of the Reno customer "sick with dropsy"; patent 139,121 granted 20 May 1873 to Davis and Levi Strauss & Co.; it expired in 1890 (17-year term). We do NOT claim expiry alone spread denim worldwide. Etymologies are conventional accounts (Europeana). BASF launched synthetic indigo in 1897. Okayama/Kojima selvedge as an example of reinterpretation. Price: levi.com.hk, 28 Nov 2026.""")

    # ---------------------------------------------------------------- the health link
    s = blank(prs, PAPER)
    frame(s, "usage", I, "sector", part="knee", sources="Callback to slide 'Former sandblasters…': Akgun et al. (2015) Chest")
    text(s, MX, 1.6, 7.4, 3.0, "A look we like can cost someone else their lungs.", size=50,
         font=HEAD, color=INK, spacing=0.98)
    dotgrid(s, 8.75, 1.75, 10, 74, 71, d=0.3, gap=0.1)
    mono(s, 8.75, 5.0, 4, 0.3, "71 OF 74 · FORMER SANDBLASTERS", size=12, color=RED, bold=True)
    text(s, MX, 5.0, 7.4, 1.2, "The look is designed in a studio, sold in a shop and made in a lung.", size=BODYPT,
         color=INK2, spacing=1.1)
    notes(s, """IAN · 10:53–11:08 · slide · about 35 words
That is why a rivet matters to health. A preference for worn-looking denim cannot be touched. Its consequence can: it is in the lungs Netanya showed you. The look is designed in a studio and made in a lung.

Evidence: callback to Akgun et al. (2015). Interpretive link: demand for distressed finishes created the sandblasting market (Clean Clothes Campaign 2012); not a measured effect of any campaign.""")

    # ---------------------------------------------------------------- campaign sequence
    still(prs, "campaign-launderette-1985", "LEVI'S 501 'LAUNDERETTE' · BBH · VIA GOOGLE ARTS & CULTURE / SUNSPEL", year="1985", note="""IAN · 11:08–11:12 · still · about 8 words
1985: a man undresses in a launderette.

Evidence: Levi's 501 "Launderette" (BBH, 1985). The often-quoted 800% sales rise is a trade-press estimate (Marketing Week 2020), not audited; say "reportedly" if asked.""")
    still(prs, "campaign-beyonce-2024", "LEVI'S 'REIIMAGINE' · BEYONCÉ · LEVI STRAUSS & CO. VIA HYPEBEAST", year="2024", note="""IAN · 11:12–11:16 · still · about 10 words
2024: Beyoncé takes over the same scene, for women.

Evidence: Levi Strauss & Co. press release, 29 Sept 2024, REIIMAGINE campaign.""")
    still(prs, "campaign-rose-2026", "ROSÉ × LEVI'S · LEVI STRAUSS & CO. VIA ELLE SINGAPORE", year="2026", note="""IAN · 11:16–11:20 · still · about 10 words
2026: Rosé, with Red Tab photocards in Hong Kong.

Evidence: ROSÉ x Levi's multi-year partnership (Mar 2026) and Behind Every Original (Feb 2026); Red Tab member photocard sets in Asia-Pacific (Marketing-Interactive, 2026). Image: Levi Strauss & Co. via ELLE Singapore.""")
    still(prs, "campaign-alia-bhatt", "ALIA BHATT · LEVI STRAUSS & CO. VIA PR NEWSWIRE", year="2025", note="""IAN · 11:20–11:24 · still · about 8 words
And in India, Alia Bhatt, in loose fits.

Evidence: Levi's brand release (PR Newswire APAC, 2025): Alia Bhatt as global brand ambassador.""")

    # ---------------------------------------------------------------- who gets invited in
    s = blank(prs, PAPER)
    frame(s, "usage", I, "brand", part="culture",
          sources="LS&Co. campaign releases 2024–26 · Marketing-Interactive (2026) · WHO (2023) Commercial determinants of health · Gilmore et al. (2023) Lancet series")
    headline(s, "Each campaign invites a different audience into the same pair.", w=11.6, h=1.0)
    quad = [("GENDER", "Beyoncé recasts a men's ad for the women's denim market."),
            ("FANDOM", "Rosé photocards reward Red Tab sign-ups across Asia."),
            ("GEOGRAPHY", "Alia Bhatt brings loose fits to young South Asian buyers."),
            ("AGE", "Gen Z fits and fan networks, sold through phones.")]
    for i, (k, v) in enumerate(quad):
        x = MX + (i % 2) * 4.0
        y = 2.3 + (i // 2) * 1.6
        mono(s, x, y, 3.7, 0.3, k, size=12, color=INK2, bold=True, track=1.0)
        text(s, x, y + 0.33, 3.7, 1.2, v, size=20, color=INK, spacing=1.1)
    mono(s, 8.9, 2.3, 3.8, 0.3, "COMMERCIAL DETERMINANT OF HEALTH", size=12, color=RED, bold=True, track=0.8)
    text(s, 8.9, 2.67, 3.8, 2.2, "Business decisions that shape what people buy, use and throw away.", size=22,
         color=INK, spacing=1.1)
    text(s, 8.9, 4.05, 3.8, 1.4, "Here: selling the ripped look sets the finishing orders upstream, and faster turnover feeds the waste downstream.", size=17,
         color=INK2, spacing=1.1)
    text(s, MX, 5.65, 12.1, 0.7, "The jeans travelled. So did the desire to wear them.", size=H2, font=HEAD, color=INK)
    notes(s, """IAN · 11:24–12:10 · slide · about 95 words
Each campaign invites a different audience into the same pair. Beyoncé turned a men's advert into a women's one. In Hong Kong, a Red Tab sign-up earned a Rosé photocard. In India, Alia Bhatt sells looser fits. The WHO calls this a commercial determinant of health: business decisions that shape what we buy, use and throw away. Here it works twice: selling the ripped look creates the finishing orders Netanya showed, and faster turnover feeds the waste Yewon will show. Sylvia follows the pair home.

[Handoff: Sylvia steps forward on the map.]

Evidence: LS&Co. releases: REIIMAGINE (2024), Behind Every Original (2026); Alia Bhatt ambassador (2025). Red Tab photocards: Marketing-Interactive (2026): APAC Red Tab members can opt into a ROSÉ photocard set; Hong Kong pop-ups (Times Square HK, Sept 2026). Audiences are marketing interpretations, not measured demographic outcomes. WHO (2023) fact sheet; Gilmore et al. (2023) Lancet series on commercial determinants. FY2025 10-K: revenue highest in the Americas, then Europe, then Asia (revenue is not pairs). Scale: THIS BRAND.""")

    # ================================================================ SYLVIA
    map_slide(prs, "m-usage-care", lit="care", dim_soft="usage", upto=7, current="care", labels="part",
              section="usage", speaker=SY, question="Where could you dry a soaking pair tonight?", note="""SYLVIA · 12:10–12:20 · map · about 20 words
[Touch the waistband label.]
The thread runs past the look to the care label. Where could you dry a soaking pair of jeans tonight?

[Pause two seconds.]""")
    s = closeup(prs, "care", "The care text on our pair says two things.", "03 · THE CARE LABEL · SYLVIA", note="""SYLVIA · 12:20–12:35 · close-up · about 35 words
The Hong Kong page for our pair says two things. "Wash your jeans once every ten wears at most." And, a few words later: "Tumble dry medium." The green advice and the dryer sit on the same label.

Evidence: levi.com.hk listing for PC9 005013599, Composition & Care, read 28 Nov 2026: "Wash your jeans once every 10 wears at most; this increases their lifespan and saves natural resources. Machine wash cold, Do not bleach, Tumble dry medium, Hot iron if needed…". Close-up is GENERATED.""")
    for i, (q, col) in enumerate([("“Wash your jeans once every 10 wears at most.”", INK),
                                  ("“Tumble dry medium.”", RED)]):
        text(s, MX, 3.15 + i * 1.25, 4.0, 1.2, q, size=26, font=HEAD, color=col, spacing=1.05)
    mono(s, MX, 5.75, 4.1, 0.5, "LEVI.COM.HK · PC9 005013599 · READ 28 NOV 2026", size=10, color=INK2)

    # ---------------------------------------------------------------- drying
    s = blank(prs, PAPER)
    frame(s, "usage", SY, ["brand", "sector"], part="care",
          sources="LS&Co. (2015) Life Cycle of a Jean, consumer survey · HK Observatory normals 1991–2020 · 2021 Census · WHO (2009) Dampness and mould")
    headline(s, "Levi's says \u201cwash less, line-dry\u201d. A small, humid Hong Kong flat makes that hard.", w=11.6, h=1.3, size=34)
    mono(s, MX, 2.15, 6.0, 0.3, "LINE-DRYING, LEVI'S CONSUMER SURVEY", size=12, color=INK2, bold=True, track=0.8)
    for i, (c, lab, col) in enumerate([("United States", "fewer than 1 in 5", INK), ("UK and France", "most people", INK),
                                       ("China", "most people", INK)]):
        y = 2.55 + i * 0.6
        line(s, MX, y - 0.06, 6.6, y - 0.06, color=HAIR, lw=0.5)
        text(s, MX, y, 3.0, 0.5, c, size=22, color=INK)
        text(s, 3.7, y, 2.9, 0.5, lab, size=22, color=col, align="r")
    text(s, MX, 4.4, 6.4, 0.6, "Hong Kong was not surveyed:", size=BODYPT, color=RED)
    for i, (n, d) in enumerate([("78%", "mean relative humidity"), ("16 m²", "median living space per person")]):
        x = MX + i * 3.3
        text(s, x, 4.9, 1.9, 0.8, n, size=36, font=HEAD, color=INK)
        text(s, x, 5.55, 3.1, 0.6, d, size=16, color=INK2, spacing=1.05)
    genimg(s, "S-drying", 7.35, 1.95, 5.38, 4.4)
    text(s, MX, 6.3, 6.4, 0.4, "Indoors → damp → mould → wheeze (WHO 2009).", size=16, color=RED)
    notes(s, """SYLVIA · 12:35–13:10 · slide · about 70 words
In Levi's own survey, fewer than one in five Americans line-dried their jeans; in Britain, France and China most people did. Hong Kong wasn't surveyed. Here the air averages seventy-eight per cent humidity, and the median person has sixteen square metres of home. Hang heavy denim indoors and the room stays damp. Persistent damp grows mould, and the WHO links that to wheeze and asthma. Green advice depends on housing, climate and floor space.

Evidence: LCA 2015 consumer survey (US, UK/France, China). The draft lists US 18%; UK/France and China 68% and 88% (VERIFY which is which in the PDF before stating exact figures; slide says "most"). HKO 1991–2020 normal: annual mean RH ≈ 78%. 2021 Census: median per-capita floor area ≈ 16 m². WHO (2009) Guidelines for indoor air quality: dampness and mould → respiratory symptoms, asthma. Scale: BRAND (survey), SECTOR (housing and health).""")

    # ---------------------------------------------------------------- closest to the body
    s = blank(prs, PAPER)
    frame(s, "usage", SY, "sector", part="care",
          sources="Suneja, Flanagan & Glaser (2007) Dermatitis 18(4):208–211 · Athey et al. (2020) Environ Sci Technol Lett 7(11):840–847")
    headline(s, "Jeans touch your skin and your drains: some buttons release nickel; every wash sheds fibres.", w=11.6, h=1.3, size=34)
    for i, (n, unit, d, lim, col) in enumerate([
            ("16%", "of 62", "had buttons releasing nickel, the commonest cause of contact rash.", "ESTABLISHED: contact dermatitis in sensitised skin", INK),
            ("50,000", "fibres", "shed per wash (about); indigo denim was about a fifth of microfibres in Arctic sediment.", "NOT ESTABLISHED: any effect on human health", RED)]):
        x = MX + i * 8.3
        text(s, x, 2.35, 4.1, 1.1, [[(n, {}), (" " + unit, {"size": 22, "font": BODY, "color": INK2})]], size=50,
             font=HEAD, color=INK)
        text(s, x, 3.45, 3.85, 1.9, d, size=20, color=INK, spacing=1.1)
        mono(s, x, 5.45, 3.85, 0.6, lim, size=11, color=col, bold=True, track=0.4)
    genimg(s, "S-button", 4.75, 2.2, 3.85, 4.2)
    notes(s, """SYLVIA · 13:10–13:35 · slide · about 50 words
The most immediate health effect sits against the skin. In one study, buttons on sixteen per cent of jeans released nickel, the commonest cause of allergic rash. Each wash also sheds tens of thousands of fibres. Indigo denim made up a fifth of the microfibres found in Arctic sediment. Whether that harms anyone's health is not established.

Evidence: Suneja et al. (2007): 16% of 62 pairs (10 of 62) nickel-positive by dimethylglyoxime test (some studies report ~10%). Athey et al. (2020): ~50,000 microfibres per wash of a new pair; indigo denim ≈ 20% of microfibres in sediments from the Great Lakes region and up to the Canadian Arctic Archipelago (Arctic samples). No health effect measured. Scale: SECTOR.""")

    # ---------------------------------------------------------------- wallet + cost per wear
    map_slide(prs, "m-usage-wallet", lit="wallet", dim_soft="usage", upto=8, current="wallet", labels="part",
              section="usage", speaker=SY, question="Who can afford to consume “sustainably”?", note="""SYLVIA · 13:35–13:42 · map · about 15 words
[Touch the front pocket where a wallet sits.]
The thread ends this side at the wallet. Who can afford to consume sustainably?""")
    s = blank(prs, PAPER)
    frame(s, "usage", SY, "pair", part="wallet", sources="levi.com.hk listing for PC9 005013599, read 28 Nov 2026 · cost per wear = list price ÷ wears")
    headline(s, f"A pair worn 100 times costs HK${F.cpw100:.0f} a wear, but you pay all HK${F.PRICE_LIST:,} on day one.", w=11.6, h=1.3, size=34)
    for i, (n, lab) in enumerate([(f"HK${F.cpw30:.0f}", "per wear after 30 wears"), (f"HK${F.cpw100:.0f}", "per wear after 100 wears")]):
        x = MX + i * 3.4
        text(s, x, 2.35, 3.2, 1.0, n, size=60, font=HEAD, color=INK)
        mono(s, x, 3.4, 3.2, 0.3, lab.upper(), size=11, color=INK2, bold=True)
    text(s, MX, 4.0, 6.8, 1.0, [[(f"HK${F.PRICE_LIST:,}", {"color": RED, "font": HEAD, "size": 44}), ("  list price, due today", {"color": INK2})]],
         size=24, color=INK)
    text(s, MX, 5.1, 6.6, 1.5, "For a student juggling fares, lunch and rent, durability is a saving only if you can pay up front. Repair, swaps and second-hand lower the entry price.",
         size=19, color=INK2, spacing=1.12)
    genimg(s, "C8-wallet", 7.6, 1.95, 5.13, 4.45)
    notes(s, """SYLVIA · 13:42–14:05 · slide · about 50 words
Take the full list price, before the clearance sale: eleven hundred and ninety-nine dollars. Wear it a hundred times and each wear costs twelve dollars. But the till wants all of it today. For a student juggling fares, lunch and rent, a durable pair is a saving only if you can pay up front. When friends keep posting new looks, the next purchase comes sooner.

Evidence: list price HK$1,199 (levi.com.hk, 28 Nov 2026; cleared at HK$199, 83% off, sold out). HK$1,199/30 ≈ HK$40; /100 ≈ HK$12. Excludes laundering, repair and resale value. Scale: THIS PAIR.""")

    # ---------------------------------------------------------------- one price, two pay packets
    s = blank(prs, PAPER)
    frame(s, "usage", SY, "sector", part="wallet",
          sources="HK Labour Dept: SMW HK$43.1/h from 1 May 2026 · Bangladesh garment minimum Tk12,500/month (Dec 2023) at Dec 2023 exchange rate · WHO SDG 3.8.2")
    headline(s, "One pair at full price: 28 hours of work in Hong Kong, over a month in a Bangladeshi factory.", w=11.6, h=1.3, size=32)
    kicker(s, MX, 0.42, 6, f"At full list price · HK${F.PRICE_LIST:,}", color=INK)
    mono(s, MX, 1.95, 5.8, 0.3, "HONG KONG · MINIMUM WAGE HK$43.1/H", size=12, color=INK2, bold=True, track=0.8)
    squares(s, MX, 2.35, 10, 28, 28, s=0.3, gap=0.07, on=DENIM)
    text(s, MX, 3.6, 5.8, 1.0, [[(f"{F.hours_hk:.0f} hours", {"font": HEAD, "size": 40}), ("  ≈ 3½ shifts", {"color": INK2})]],
         size=BODYPT, color=INK)
    mono(s, MX, 4.5, 5.8, 0.3, "1 SQUARE = 1 HOUR", size=10, color=INK2)
    mono(s, 6.95, 1.95, 5.8, 0.3, "BANGLADESH · ENTRY GARMENT WAGE TK12,500/MONTH", size=12, color=INK2, bold=True, track=0.8)
    squares(s, 6.95, 2.35, 15, 41, 41, s=0.3, gap=0.07, on=RED)
    text(s, 6.95, 3.6, 5.8, 1.0, [[(f"{F.months_bd:.2f}".rstrip("0") + " months", {"font": HEAD, "size": 40}),
                                   ("  of pay", {"color": INK2})]], size=BODYPT, color=INK)
    mono(s, 6.95, 4.5, 5.8, 0.3, "1 SQUARE = 1 DAY'S PAY (30-DAY MONTH)", size=10, color=INK2)
    text(s, MX, 5.15, 12.1, 1.2, [[("Catastrophic health spending ", {"color": RED}),
                                   ("is measured against the household budget. Where a pair costs over a month's pay, a prescription can mean borrowing.", {})]],
         size=22, color=INK, spacing=1.1)
    notes(s, """SYLVIA · 14:05–14:40 · slide · about 70 words
Keep the price and change the pay packet. At Hong Kong's minimum wage, eleven hundred and ninety-nine dollars is twenty-eight hours of work. At Bangladesh's entry garment wage, it is about a month and a third. Remember Megan's medical bill: health spending becomes catastrophic when it swallows the household budget. Where a pair costs more than a month's pay, one prescription can mean borrowing. Yewon follows the pair out of the wardrobe.

[Handoff: Yewon steps forward as the opener appears.]

Evidence: HK SMW HK$43.1/h effective 1 May 2026 (Labour Dept; Gazette notice 2026). HK$1,199 / 43.1 = 27.8 h ≈ 3.5 eight-hour shifts. Bangladesh grade-7 entry minimum Tk12,500/month effective Dec 2023 (ILO GB.352). Dec 2023 ≈ Tk14.1 per HK$ → HK$1,199 ≈ Tk16,900 ≈ 1.35 months. At late-2026 rates (≈ Tk15.9/HK$) it is ≈ 1.5 months; wage-board talks were under way in Nov 2026 (Reuters). Even at the HK$199 clearance price: 4.6 h vs ≈ 0.22 month. WHO SDG 3.8.2 financial hardship. Scale: SECTOR.""")
