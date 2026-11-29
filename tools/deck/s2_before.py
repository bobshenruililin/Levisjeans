"""II · Before consumption · Netanya 2:30-6:10 · Megan 6:10-9:40"""
from kit import *
from stypes import *
import mapviz as mv
import facts as F

N, M = "Netanya", "Megan"
QUESTIONS = ["What is the pair made from, and where do its parts come from?",
             "How is it assembled, finished and shipped?",
             "What do those processes do to health and society?"]


def build(prs):
    # ---------------------------------------------------------------- opener
    opener(prs, "before", "02", "Before consumption", QUESTIONS, "Netanya  ·  Megan",
           question="How much water does one pair of jeans use: 100, 1,000 or 3,700 litres?",
           mapargs=dict(name="m-before-cotton", lit="cotton", dim_soft="before", upto=1, current="cotton"),
           note="""NETANYA · 2:50–3:05 · opener · about 35 words
Before consumption: what the pair is made from, where, and who pays for it. The red thread leaves the tag for the cotton. Hands up: how much water does one pair use? A hundred litres? A thousand? Three thousand seven hundred?

[Three seconds for hands. The answer is on the next-but-one slide.]""")

    s = closeup(prs, "cotton", "A pair of jeans begins as a crop.", "02 · COTTON · NETANYA", note="""NETANYA · 2:48–3:05 · close-up · about 40 words
A pair of jeans begins as a crop. At each stage we ask five questions: what moves, by which route, who controls it, what conditions shape it, and who bears the harm. For cotton, what moves is water.

Evidence: illustration (GENERATED). The five questions are the course's flow framework.""")
    for i, (k, v) in enumerate([("WHAT MOVES", "fibre, water"), ("ROUTE", "field → gin → mill"),
                                ("WHO CONTROLS", "traders, mills, buyers"), ("CONDITIONS", "local scarcity"),
                                ("WHO BEARS HARM", "people downstream")]):
        tag(s, MX, 3.3 + i * 0.6, f"{k} · {v}", size=11, color=INK)

    # ---------------------------------------------------------------- water
    s = blank(prs, PAPER)
    frame(s, "before", N, "brand", part="cotton",
          sources="Levi Strauss & Co. (2015) The Life Cycle of a Jean, modelled 501 · HK Water Supplies Dept, Annual Report 2024/25")
    headline(s, "Most of a pair's water is used in the cotton field, before anyone sees the jeans.")
    bignum(s, MX, 2.1, 6.5, "2,565", " litres", size=110)
    text(s, MX, 3.72, 6.3, 0.75, "of the 3,781 litres one modelled pair uses in its life. The cotton alone is 19 days of a Hong Kong resident's household water.", size=18,
         color=INK, spacing=1.08)
    bx, by, bw, bh = MX, 4.72, 6.3, 0.5
    for f, c in [(0.68, DENIM), (0.23, FADED), (0.09, (190, 196, 206))]:
        rect(s, bx, by, bw * f, bh, fill=c)
        bx += bw * f
    mono(s, MX, by + bh + 0.08, 3.0, 0.3, "FIBRE 68%", size=11, color=INK2, bold=True)
    mono(s, MX + 3.0, by + bh + 0.08, 3.3, 0.3, "HOME CARE 23% · OTHER 9%", size=11, color=INK2, bold=True, align="r")
    text(s, MX, 5.75, 6.4, 0.9, [[("Volume is not harm: ", {"color": RED}),
                                  ("a rain-fed litre is not a litre taken from a shrinking river.", {})]],
         size=20, color=INK2, spacing=1.1)
    genimg(s, "S-water", 7.35, 1.95, 5.38, 4.4)
    notes(s, """NETANYA · 3:20–3:50 · slide · about 65 words
The answer: about three thousand seven hundred and eighty litres, in Levi's own life-cycle study of one modelled 501. Two thirds of it is used growing the cotton: nineteen days of a Hong Kong resident's household water. But litres mislead. A litre of rain in a wet field is not a litre taken from a river a town drinks from. What matters is local scarcity.

Evidence: LCA 2015 (Levi Strauss & Co. with Industrial Ecology Consultants; ISO 14040/44): fibre 2,565 of 3,781 L (68%); consumer care 23%; other stages about 9%. Modelled medium-stonewash 501 with historical sourcing assumptions, not our code. HK household fresh water ≈ 133.8 L per person per day (WSD 2024/25): cotton 2,565 / 133.8 ≈ 19 days; whole life 3,781 / 133.8 ≈ 28 days. Company-reported (FY2021): 95% of Levi's cotton was Better Cotton, organic or recycled; that is a sourcing programme, not a measured outcome for water. Scale: THIS BRAND.""")

    # ---------------------------------------------------------------- Aral
    s = blank(prs, PAPER)
    frame(s, "before", N, "sector", part="cotton",
          sources="NASA Earth Observatory, World of Change: Shrinking Aral Sea (Terra/MODIS) · Crighton et al. (2011) Int J Public Health 56:125–138")
    headline(s, "Irrigated cotton drained the Aral Sea; the harm documented in children there is anaemia.",
             w=11.8, h=1.5, size=36)
    ev(s, "nasa-aral-2000", MX, 2.35, 3.5, 3.1, caption="NASA · TERRA/MODIS · AUG 2000", desc="NASA Aral Sea 2000")
    ev(s, "nasa-aral-2018", 4.35, 2.35, 3.5, 3.1, caption="NASA · TERRA/MODIS · AUG 2018", desc="NASA Aral Sea 2018")
    mono(s, 8.4, 2.4, 4.3, 0.3, "DOCUMENTED", size=12, color=INK, bold=True, track=1.0)
    text(s, 8.4, 2.75, 4.3, 1.3, "Anaemia, diarrhoeal disease and contaminant burdens in children.", size=BODYPT,
         color=INK, spacing=1.08)
    mono(s, 8.4, 4.15, 4.3, 0.3, "NOT SHOWN", size=12, color=RED, bold=True, track=1.0)
    text(s, 8.4, 4.5, 4.3, 1.3, "A clear link from wind-blown dust to children's lung function.", size=BODYPT,
         color=INK, spacing=1.08)
    notes(s, """NETANYA · 3:35–4:00 · slide · about 55 words
Where water is scarce, cotton can take a sea. Soviet irrigation for cotton diverted the rivers that fed the Aral Sea. A review of twenty-six studies documents anaemia, diarrhoeal disease and toxic contaminants in children there. It found no clear evidence that the dust harmed their lungs. Poverty and diet matter too. We cannot attribute a child's illness to one pair.

Evidence: Crighton, Barwin, Small & Upshur (2011), systematic review: 26 peer-reviewed articles and 4 reports, 1994–2008. "No clear evidence for the link between dust exposure and respiratory function was identified." The draft's "driving paediatric anaemia" overclaimed causation; the review lists anaemia among significant problems with direct and indirect pathways. NASA images are public domain. Scale: THIS SECTOR (no link to our pair's cotton). Today Uzbekistan's harvest was certified free of systemic forced labour in 2021 (ILO, 2022); not shown.""")

    # ---------------------------------------------------------------- no row for lungs
    s = blank(prs, PAPER)
    frame(s, "before", N, "brand", part="cotton",
          sources="Levi Strauss & Co. (2015) The Life Cycle of a Jean: indicators reported · ISO 14040/14044")
    headline(s, "Levi's measured the water and carbon in a pair of jeans, but not the workers' health.", w=11.6, h=1.3, size=34)
    rows = [("Climate change", "33.4 kg CO₂e", INK), ("Water consumption", "3,781 litres", INK),
            ("Eutrophication", "reported", INK), ("Land use", "reported", INK), ("Human health", "no indicator", RED)]
    for i, (k, v, c) in enumerate(rows):
        y = 2.2 + i * 0.66
        line(s, MX, y - 0.08, 7.6, y - 0.08, color=HAIR, lw=0.5)
        text(s, MX, y, 4.0, 0.5, k, size=BODYPT, color=(RED if c == RED else INK))
        mono(s, 4.6, y + 0.05, 3.0, 0.5, v, size=18, color=c, bold=(c == RED), align="r")
    line(s, MX, 2.2 + 5 * 0.66 - 0.08, 7.6, 2.2 + 5 * 0.66 - 0.08, color=HAIR, lw=0.5)
    mono(s, 8.4, 2.25, 4.3, 0.3, "SCIENTIFIC MYOPIA", size=12, color=RED, bold=True, track=1.0)
    text(s, 8.4, 2.65, 4.3, 2.0, "The part measured well; the whole left out.", size=H2, font=HEAD, color=INK,
         spacing=1.02)
    text(s, 8.4, 4.15, 4.3, 1.6, "That gap sent us to occupational-health and financial-protection research.",
         size=BODYPT, color=INK2, spacing=1.1)
    notes(s, """NETANYA · 4:00–4:20 · slide · about 45 words
Notice what the company measured. Its study counts carbon, water, fertiliser run-off and land. There is no row for the health of the people who grow, dye or finish the cloth. That is scientific myopia: the part measured well, the whole left out. That gap shaped our research.

Evidence: the 2015 LCA reports four indicators (climate change, water consumption, eutrophication, land use) and non-renewable energy by stage; it follows ISO 14040/44 and the SAC product category rules. No human toxicity or occupational health indicator. Scale: THIS BRAND.""")

    # ---------------------------------------------------------------- mills, trims, assembly
    s = blank(prs, PAPER)
    frame(s, "before", N, ["pair", "brand", "sector"], part="cotton", generated=True,
          sources="Levi's US listing (group record, 10 Nov 2026) · LS&Co. factory & mill list · USGS mineral summaries · Cotton Incorporated")
    headline(s, "\"100% cotton\" leaves out the copper, the dye and the chemistry.", w=8.6, h=1.0)
    genimg(s, "C10-materials", 7.6, 2.05, 5.13, 3.5)
    cols = [("THIS PAIR", "Made in China, says the US listing. No factory is named.", INK),
            ("THIS BRAND", "Denim from Tier 2 mills, e.g. in China, Pakistan and Mexico.", INK),
            ("THIS SECTOR", "Rivets from mined copper and zinc; indigo is a petrochemical dye.", INK)]
    for i, (t, d, c) in enumerate(cols):
        y = 2.2 + i * 1.08
        tag(s, MX, y, t, color=INK)
        text(s, MX + 2.05, y - 0.02, 4.75, 1.0, d, size=21, color=INK, spacing=1.05)
    text(s, MX, 5.75, 12, 0.6, "Cut and sew, then finish: stones, enzymes, bleach, spray or laser decide the look.",
         size=22, color=INK2)
    notes(s, """NETANYA · 4:20–4:40 · slide · about 45 words
The fibre label says one hundred per cent cotton. It leaves out copper and zinc for the rivets and a petrochemical dye. A mill weaves the twill; a factory cuts, sews and sets the hardware; then finishing makes the look. For our code we know only "Made in China".

Evidence: "Made in China" is the group's record of the US listing for 005013599 on 10 Nov 2026 (the US site blocked automated re-checks on 28 Nov). Levi's factory and mill list names Tier 2 denim mills including in China, Pakistan and Mexico (brand level, not linked to our code). Copper and zinc origins are sector examples (USGS); YKK or China/Bangladesh cut-and-sew are NOT verified for this pair. Indigo: synthetic since BASF 1897. Image: GENERATED still life.""")

    # ---------------------------------------------------------------- knee
    map_slide(prs, "m-before-knee", lit="knee", dim_soft="before", upto=2, current="knee", labels="part",
              section="before", speaker=N, question="Our pair is the special version: the same 501, ripped at the factory.", note="""NETANYA · 4:40–4:48 · map · about 20 words
[Touch the torn knee of the demonstration pair.]
The thread drops to the knee. Our pair is the special version: the same 501, ripped at the factory.""")
    closeup(prs, "knee", "Every rip on a new pair was made by a worker, not by wear.", "02 · THE WORN KNEE · NETANYA",
            sub="Scraped, sprayed or burned in before anyone wore it.", note="""NETANYA · 4:48–5:00 · close-up · about 30 words
Every rip on a new pair was made by a worker, not by wear. Before anyone wore these jeans, someone scraped, sprayed or burned this tear into them. The cheapest way was sandblasting.

Evidence: GENERATED close-up. The finishing method for our code is not disclosed.""")

    # ---------------------------------------------------------------- silicosis
    s = blank(prs, PAPER)
    frame(s, "before", N, "sector", part="knee",
          sources="Akgun et al. (2015) Chest 148(3):647–654 · former denim sandblasters, Türkiye · NIOSH silica")
    headline(s, "Former sandblasters kept getting sicker after the work stopped.", w=9.6, h=1.0)
    for j, (yr, k) in enumerate([("2007", 41), ("2011", 71)]):
        x0 = MX + j * 5.0
        mono(s, x0, 2.15, 2, 0.3, yr, size=LABEL, color=INK, bold=True)
        dotgrid(s, x0, 2.6, 10, 74, k, d=0.27, gap=0.1)
        text(s, x0, 5.6, 4.5, 0.5, [[(f"{k}", {"color": RED, "font": HEAD, "size": 36}),
                                     (" of 74 with silicosis", {})]], size=BODYPT, color=INK)
    mono(s, 10.4, 2.6, 2.3, 0.3, "ALSO", size=12, color=INK2, bold=True)
    text(s, 10.4, 2.95, 2.3, 2.6, "9 of the original 145 had died. Silica scarring raises tuberculosis risk.",
         size=22, color=INK, spacing=1.1)
    notes(s, """NETANYA · 4:58–5:25 · slide · about 60 words
In Turkey, doctors followed former denim sandblasters. In 2007, forty-one of seventy-four had silicosis. Four years later, seventy-one did, even though the sandblasting had stopped. Silica dust scars the lung, and the scarring keeps progressing. It also raises the risk of tuberculosis. Nine of the original hundred and forty-five had died.

Evidence: Akgun et al. (2015), 4-year follow-up: 74 of an original 145 former sandblasters re-examined; radiological silicosis 41/74 (55%) at baseline → 71/74 (96%) at follow-up; 9 deaths known in the original cohort. Attrition limits generalisation. Türkiye; no link to Levi's. Scale: THIS SECTOR. Carry-over film R-B-silicosis.mp4 can replace this slide.""")

    # ---------------------------------------------------------------- each fix moved the problem
    s = blank(prs, PAPER)
    frame(s, "before", N, ["brand", "sector"], part="knee",
          sources="Clean Clothes Campaign (2012) Deadly Denim; (2019) Bleached Denim · LS&Co. (2010) ban; (2018) Project F.L.X. · OSHA laser hazards")
    headline(s, "Banning sandblasting didn't remove the danger. It moved it to other countries and chemicals.", w=11.6, h=1.5, size=34)
    cols = [("S-sand", "2009 · TÜRKIYE BANS IT", "Sandblasting moves to less regulated workshops abroad."),
            ("S-spray", "2010 · LEVI'S BANS IT", "Hand-sanding and permanganate spray take its place."),
            ("S-laser", "2018 · LEVI'S LASERS", "≈ 90 seconds a pair. New risks: fumes, beams, maintenance.")]
    cw, gap = 3.85, 0.27
    for i, (img, lab, t) in enumerate(cols):
        x = MX + i * (cw + gap)
        genimg(s, img, x, 2.05, cw, 2.45, label=(i == 2))
        if i < 2:
            arrow(s, x + cw + 0.03, 3.28, x + cw + gap - 0.03, 3.28, color=INK)
        mono(s, x, 4.72, cw, 0.3, lab, size=12, color=INK, bold=True, track=0.8)
        text(s, x, 5.05, cw, 0.9, t, size=17, color=INK, spacing=1.05)
    text(s, MX, 6.15, 11.0, 0.6, [[("What protects lungs is not the ban but the controls: ", {}),
                                 ("enclose, extract, guard, inspect.", {"color": RED})]], size=19, color=INK)
    notes(s, """NETANYA · 5:25–5:45 · slide · about 50 words
Turkey banned sandblasting in 2009, and campaigners found the work moving to Bangladesh. Levi's banned it in 2010; hand-sanding and chemical sprays took over. In 2018 Levi's introduced lasers, about ninety seconds a pair. Each fix moved the hazard. What protects a lung is enclosure, extraction and inspection.

Evidence: Türkiye ban 2009; Clean Clothes Campaign (2012) documented sandblasting in Bangladesh; CCC Turkey (2019) on potassium permanganate spraying (small study, ~8 factories); Levi's 2010 global ban; Project F.L.X. (2018) laser finishing, company figure ~90 s per pair vs 2–3 pairs an hour by hand. A ban can move a hazard geographically or swap one risk for another. Scale: BRAND (Levi's decisions) and SECTOR (displacement).""")

    # ---------------------------------------------------------------- Xintang
    s = blank(prs, PAPER)
    frame(s, "before", N, "sector", part="knee",
          sources="Greenpeace East Asia (2010) Dirty Laundry / Xintang & Gurao sampling · Shen et al. (2019) on pollution relocation in Guangdong")
    headline(s, "Near Hong Kong, in China's \u201cjeans capital\u201d, heavy metals were found in 17 of 21 river samples.", w=11.6, h=1.5,
             size=34)
    ev(s, "greenpeace-2010-photo", MX, 2.35, 3.3, 1.6, desc="Greenpeace photo", fit="cover")
    ev(s, "greenpeace-2010-title", MX, 4.15, 3.3, 0.3, fit="contain")
    ev(s, "greenpeace-2010-keyline", MX, 4.6, 3.3, 0.35, fit="contain",
       caption="GREENPEACE (2010) SUMMARY, REPRINT · KEY LINE HIGHLIGHTED")
    flow(s, [("DISCHARGE", "Dye and wash houses release metals."), ("TRANSPORT", "Rivers carry them downstream."),
             ("EXPOSURE", "Fish, crops, drinking water."), ("POSSIBLE OUTCOME", "Not measured here.")],
         4.45, 2.35, 8.28, 2.3, gap=0.3, text_size=17, label_size=11, colors=[INK, INK, INK, RED])
    text(s, 4.45, 5.0, 8.2, 1.0, "The samples show discharge, not dose: nobody's exposure was measured.",
         size=BODYPT, color=INK2, spacing=1.1)
    notes(s, """NETANYA · 5:45–6:10 · slide · about 55 words
Dyeing happens closer than we think. Xintang, upriver in the Pearl River Delta, once made hundreds of millions of jeans a year. Greenpeace found heavy metals, including cadmium, lead and mercury, in seventeen of twenty-one water and sediment samples there and in Gurao. That shows discharge, not anyone's dose. Megan follows the hands that sew.

[Handoff: Megan steps forward on the map.]

Evidence: Greenpeace East Asia (2010), 'The Dirty Secret behind Jeans and Bras', sampling Apr–Oct 2010 in Xintang and Gurao, Guangdong: 'five heavy metals (cadmium, chromium, mercury, lead, and copper) in 17 out of 21 water and sediment samples'; one sample's cadmium exceeded China's national limit 128-fold. Xintang: 'over 260 million pairs of jeans a year' (Greenpeace summary). The 21 covers both towns. Advocacy sampling; no exposure or disease measured; no Levi's link. Shen et al. (2019) document pollution-intensive industry relocating within Guangdong. Scale: THIS SECTOR.""")

    # ================================================================ MEGAN
    map_slide(prs, "m-before-hand", lit="hand", dim_soft="before", upto=3, current="hand", labels="part",
              section="before", speaker=M, question="Who benefits from the factory job, and who bears its risk?", note="""MEGAN · 6:10–6:18 · map · about 18 words
[Touch the front pocket of the demonstration pair.]
The thread climbs to the pocket, and to a worker's hand. Who benefits from the factory job, and who bears its risk?""")
    closeup(prs, "hand", "Every pocket was guided under a needle by a hand.", "02 · A WORKER'S HAND · MEGAN", note="""MEGAN · 6:18–6:26 · close-up · about 15 words
Every pocket on this pair was guided under a needle by someone's hand.

Evidence: GENERATED illustration; no face, no real person. Not a photograph of a worker in our pair's factory.""")

    # ---------------------------------------------------------------- Rana Plaza
    s = blank(prs, PAPER)
    frame(s, "before", M, ["sector", "brand"], part="hand",
          sources="ILO, Rana Plaza Arrangement (1,134 deaths) · Clean Clothes Campaign, 16 Oct 2024 · just-style, Oct 2024")
    headline(s, "After Rana Plaza, brands signed a binding safety accord. Levi's joined in 2024, and only for Pakistan.",
             w=11.6, h=1.5, size=34)
    bignum(s, MX, 2.15, 5.0, "1,134", "", size=120, color=RED)
    text(s, MX, 3.95, 5.2, 1.0, "people killed at Rana Plaza, Bangladesh, 24 April 2013.", size=BODYPT, color=INK,
         spacing=1.1)
    ev(s, "rana-plaza-news", 6.35, 2.2, 6.38, 3.75, caption="BBC NEWS · 10 MAY 2013 · HEADER, UNALTERED", desc="Rana Plaza news page (real)", fit="cover")
    mono(s, MX, 5.0, 5.4, 0.3, "OCTOBER 2024", size=12, color=INK, bold=True, track=1.0)
    text(s, MX, 5.32, 5.6, 1.3, "Levi's signs the International Accord and its Pakistan programme (not Bangladesh's), after almost 70,000 petition signatures.",
         size=19, color=INK, spacing=1.1)
    notes(s, """MEGAN · 6:26–6:55 · slide · about 60 words
In 2013 the Rana Plaza building in Bangladesh collapsed on garment workers. One thousand one hundred and thirty-four people died. Brands then signed a binding accord: independent inspections, and unions able to demand repairs. Levi's stayed outside it for eleven years. It signed the International Accord in October 2024, after almost seventy thousand people signed a petition, but only its Pakistan programme. Not Bangladesh.

Evidence: ILO compensation arrangement uses 1,134 deaths. Clean Clothes Campaign (Oct 2024): Levi's signed the International Accord and the Pakistan Accord after years of campaigning; petition almost 70,000 signatures. Reports describe a fatal explosion at Combined Fabrics, a Levi's supplier in Pakistan, days before the announcement (one worker killed, four injured: just-style/CCC). The draft's "four deaths" is NOT supported; do not say it. CCC and partners continued to urge Levi's to sign the Bangladesh programme (reports to late 2024); Levi's points to the non-binding Nirapon initiative instead. Scale: SECTOR (collapse), BRAND (signing).""")

    # ---------------------------------------------------------------- Fahim
    s = blank(prs, PAPER)
    frame(s, "before", M, "sector", part="hand",
          sources="ILO (2026) Bangladesh's Employment Injury Scheme: rebuilding a life · photograph © EIS Pilot Special Unit · eis-pilot-bd.org brands")
    headline(s, "Fahim went back to work because four institutions each did one job.", w=11.0, h=1.0)
    ev(s, "ilo-fahim", MX, 2.2, 4.2, 4.2, caption="FAHIM HOSSAIN · © EIS PILOT SPECIAL UNIT / ILO", desc="ILO Fahim photo")
    steps = [("CENTRAL FUND", "a one-off payment"), ("INJURY SCHEME PILOT", "a monthly pension, a referral"),
             ("REHABILITATION CENTRE", "a prosthetic leg"), ("EMPLOYER", "his job kept open")]
    for i, (k, v) in enumerate(steps):
        y = 2.25 + i * 0.9
        dot(s, 5.35, y + 0.2, 0.16, fill=COPPER)
        if i < 3:
            line(s, 5.35, y + 0.3, 5.35, y + 0.9 + 0.1, color=HAIR)
        mono(s, 5.6, y, 7.0, 0.3, k, size=12, color=INK2, bold=True, track=0.8)
        text(s, 5.6, y + 0.3, 7.0, 0.5, v, size=BODYPT, color=INK)
    text(s, 5.6, 6.05, 7.1, 0.5, "Levi's is one of 92 brands funding the pilot. National cover is planned for 2027.",
         size=18, color=INK2)
    notes(s, """MEGAN · 6:55–7:25 · slide · about 60 words
This is Fahim. In February 2024 he lost his leg above the knee in a road accident on a factory errand. A government fund paid once. A garment-sector injury scheme paid a monthly pension and referred him for rehabilitation. A rehabilitation centre fitted a prosthetic leg. His employer kept his job. Levi's is one of ninety-two brands funding that pilot.

Evidence: ILO (2026) feature; photo © EIS Pilot Special Unit, used with credit as published by the ILO. Bangladesh's Employment Injury Scheme pilot began June 2022; ILO reports 92 contributing brands and a national scheme planned for July 2027. No product-level link between his factory and our pair. Scale: SECTOR.""")

    # ---------------------------------------------------------------- the bill
    s = blank(prs, PAPER)
    frame(s, "before", M, "sector", part="hand",
          sources="Ahmed et al. (2020) BMJ Open 10:e030298 · case–control, seven garment factories, Bangladesh · WHO SDG 3.8.2")
    headline(s, "Insurance got workers to trained doctors. It did not significantly cut what they paid.", w=11.6, h=1.3, size=34)
    for i, (num, lab, verdict, col) in enumerate([("+26", "percentage points: use of medically trained providers, insured vs uninsured", "p < 0.01", INK),
                                                   ("\u2212Tk 3,700", "out-of-pocket spending at trained providers", "not statistically significant", RED)]):
        x = MX + i * 6.2
        kicker(s, x, 2.3, 5.6, "Trained-provider use" if i == 0 else "Out-of-pocket spending", color=INK2)
        text(s, x, 2.62, 5.8, 1.2, num, size=72, font=HEAD, color=col)
        text(s, x, 3.82, 5.4, 0.8, lab, size=18, color=INK2, spacing=1.1)
        kicker(s, x, 4.55, 5.6, verdict, color=col, size=11)
    text(s, MX, 5.4, 12, 0.8, [[("Access is not financial protection. ", {"color": RED}),
                                ("A household still decides whether it can pay for the medicine.", {})]],
         size=BODYPT, color=INK)
    notes(s, """MEGAN · 7:25–7:50 · slide · about 50 words
But one scheme is not protection. A study in seven Bangladeshi garment factories found that insured workers went to trained doctors more often. What they paid out of pocket did not fall significantly. Seeing a doctor is access. Being able to pay for the medicine afterwards is financial protection.

Evidence: Ahmed et al. (2020) BMJ Open 10:e030298, case–control with pre/post surveys, 1,924 workers in seven factories (Gazipur), one-year employer-sponsored pilot. Difference-in-differences: utilisation of medically trained providers +26.1 points (p<0.01; smaller, about 18 points, once covariates are adjusted); out-of-pocket spending −Tk 3,700 at trained providers and −Tk 1,100 at any provider, neither statistically significant. Non-randomised, so "not significant" is not proof of no effect. WHO SDG 3.8.2 defines financial hardship from health spending. Scale: SECTOR.""")

    # ---------------------------------------------------------------- why not boycott
    s = blank(prs, PAPER)
    frame(s, "before", M, "sector", part="hand",
          sources="WTO, Agreement on Textiles and Clothing / MFA (1974) · World Bank, Desh–Daewoo (1979) · Heath & Mobarak (2015) J Dev Econ 115:1–15")
    headline(s, "Why not boycott? Because the same factory jobs kept girls in school.", w=11.6, h=1.0)
    flow(s, [("1974 · QUOTAS", "Import quotas cap exports from Hong Kong and Korea."),
             ("1979 · DESH–DAEWOO", "130 Bangladeshi trainees learn the trade in Busan."),
             ("1980s ON · VILLAGES", "Near factories, girls stay in school and marry later.")],
         MX, 2.3, 12.1, 2.1, text_size=21)
    text(s, MX, 4.85, 12, 1.2, [[("A double-edged determinant of health: ", {"color": RED}),
                                 ("income and schooling up, occupational risk up. The answer is safer work, not less work.", {})]],
         size=BODYPT, color=INK, spacing=1.1)
    notes(s, """MEGAN · 7:50–8:25 · slide · about 70 words
So why not just boycott? Quotas from 1974 capped exports from Hong Kong and Korea. In 1979, Daewoo trained a hundred and thirty Bangladeshis in Busan, and they built an industry. Heath and Mobarak found that near garment factories, girls stayed in school and married later. A boycott takes away the school fees as well as the dust. The answer is safer work, not less work.

Evidence: Multi-Fibre Arrangement (1974) bilateral quotas; Spinanger (1998): Hong Kong supplied nearly 80% of developing-country clothing exports in the early 1960s. Desh–Daewoo partnership: ~130 trainees in Busan (Pusan), 1979 (World Bank). Heath & Mobarak (2015): village-level variation in access to garment jobs → younger girls' schooling up, older girls' paid work up, marriage and first births delayed. They estimate life events, not mortality. Scale: SECTOR.""")

    # ---------------------------------------------------------------- who pays for the extraction fan
    s = blank(prs, PAPER)
    frame(s, "before", M, "brand", part="hand",
          sources="IFC (2021) IFC and Levi Strauss & Co. deepen partnership · International Accord (2026) · OECD (2018) due diligence guidance, garment sector")
    headline(s, "Making a factory safe costs money. Today the supplier borrows it.", w=11.6, h=1.0, size=34)
    for i, (k, v, col) in enumerate([("BUYER TERMS", "Price and deadline.", INK), ("FACTORY CONTROLS", "Ventilation, safe hours.", INK),
                                      ("WORKER EXPOSURE", "What a worker breathes.", RED)]):
        y = 2.25 + i * 0.62
        mono(s, MX, y + 0.06, 2.6, 0.3, k, size=12, color=(RED if col == RED else INK2), bold=True, track=0.8)
        text(s, MX + 2.7, y, 4.0, 0.5, v, size=21, color=col)
        if i < 2:
            arrow(s, MX + 0.2, y + 0.36, MX + 0.2, y + 0.6, color=INK2)
    for i, (k, v) in enumerate([("SUPPLIER FINANCE · IFC–LEVI'S 2021", "Cheaper loans for suppliers that improve. The supplier still carries the debt."),
                                ("BINDING WORKER VOICE · THE ACCORD", "Complaints, independent inspection, verified repairs. Workers can trigger it.")]):
        y = 4.3 + i * 1.15
        mono(s, MX, y, 6.6, 0.3, k, size=12, color=INK2, bold=True, track=0.8)
        text(s, MX, y + 0.33, 6.6, 0.9, v, size=20, color=INK, spacing=1.08)
    genimg(s, "S-fan", 7.75, 2.2, 4.98, 4.25)
    notes(s, """MEGAN · 8:25–8:55 · slide · about 60 words
Prevention costs money. A buyer's price and deadline set what a factory can spend on ventilation, and that sets what a worker breathes. Levi's answer includes cheaper loans with the World Bank's private-sector arm; the supplier still carries the debt. The Accord gives workers a binding voice: complaints, inspections and repairs that are checked. Which one passes our test? The one that gives the worker a say.

Evidence: IFC (2021) performance-linked supplier finance with LS&Co. (lower interest for eligible suppliers; financing stays on the supplier's balance sheet). International Accord: complaints mechanism, independent inspections, remediation verification. OECD (2018) on purchasing practices. Scale: THIS BRAND.""")

    # ---------------------------------------------------------------- the harbour
    def harbour_extra(s):
        x = MX
        genimg(s, "S-container", x, 0.55, 3.2, 2.7)
        text(s, x, 3.55, 3.25, 1.9, "A city can clean its harbour. The sea lane needs a global rule.", size=26, font=HEAD,
             color=INK, spacing=1.02)
        text(s, x, 5.25, 3.2, 1.0, "Our pair's own shipment was not traced.", size=20, color=RED, spacing=1.1)
        x2 = mv.PX0 + mv.PW + 0.3
        for i, (k, v) in enumerate([("ROUTE", "factory → ocean container → regional hub → Hong Kong door"),
                                    ("WHO CONTROLS", "Hong Kong sourcing firms, e.g. Crystal International (founded 1970)"),
                                    ("HEALTH", "ship fuel → SO₂, NOₓ, PM2.5 → lungs and hearts in port cities"),
                                    ("RULES", "Hong Kong at-berth fuel switch (2015); IMO 0.50% sulphur cap (2020)")]):
            y = 1.15 + i * 1.42
            mono(s, x2, y, 3.6, 0.3, k, size=12, color=INK2, bold=True, track=0.8)
            text(s, x2, y + 0.32, 3.6, 1.1, v, size=18, color=INK, spacing=1.08)
    def harbour_all(s):
        harbour_extra(s)
        scale_tag(s, "sector")
        mono(s, MX, 6.62, 3.3, 0.7, "Crystal International (HKEX) · HK EPD Fuel at Berth Regulation (2015) · IMO 0.50% sulphur cap (2020) · LCA 2015",
             size=9, color=INK2, track=0.1)
    map_slide(prs, "m-harbour", lit="intro", upto=4, current="tag", labels=None, extra=harbour_all, note="""MEGAN · 8:55–9:40 · map · about 85 words
[Touch the swing tag again.]
The thread comes back to the tag, because shipping is organised from here: Hong Kong firms such as Crystal International coordinate production across Asia. Ship fuel releases sulphur and fine particles that harm lungs in port cities. Hong Kong made ships switch fuel at berth in 2015; the world capped sulphur in 2020. A city can clean its harbour; the sea lane needs a global rule. Ian takes it from the shop window.

[Handoff: Ian steps forward as the usage opener appears.]

Evidence: Crystal International HKEX profile (founded Hong Kong 1970; Levi Strauss historically among customers). Levi's FY2025 10-K: ~32 sourcing countries. HK EPD Air Pollution Control (Ocean Going Vessels)(Fuel at Berth) Regulation 2015; IMO 2020 global 0.50% sulphur cap. LCA 2015: transport, logistics and retail = 3.8 kg CO2e (11%) per modelled pair. Shipment of our pair not traced. Scale: BRAND/SECTOR.""")
