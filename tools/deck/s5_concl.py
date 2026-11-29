"""V · Conclusion & suggestions · Hanson 17:20-20:00"""
from kit import *
from stypes import *
import mapviz as mv
import facts as F

H = "Hanson"
QUESTIONS = ["What role does globalisation play in this pair?",
             "What is its global impact on health and society?",
             "What should change, who pays, and how would we know?"]


def build(prs):
    opener(prs, "concl", "05", "Conclusion & suggestions", QUESTIONS, "Hanson",
           question="The thread has joined every part. It ends where it began: at the record.",
           mapargs=dict(name="m-concl-all", lit="all", upto=11),
           note="""HANSON · 17:20–17:35 · opener · about 35 words
To conclude: what globalisation does to this pair, and what should change. [Hold up the whole demonstration pair.] The red thread has joined every part, and it ends where it began: at the tag, the record, with the people who make decisions.""")

    # ---------------------------------------------------------------- the paradox
    s = blank(prs, PAPER)
    frame(s, "concl", H, None, part="all")
    headline(s, "Globalisation moved the value of this pair easily, and its costs almost without a record.", w=11.6, h=1.3)
    for i, (k, items, col) in enumerate([("TRAVELLED EASILY", ["the price", "the look", "the jobs", "the ideas"], INK),
                                         ("DID NOT TRAVEL", ["the record", "the say", "the fees"], RED)]):
        x = MX + i * 3.6
        mono(s, x, 2.25, 3.3, 0.3, k, size=12, color=col, bold=True, track=1.0)
        for j, it in enumerate(items):
            text(s, x, 2.65 + j * 0.58, 3.3, 0.55, it, size=28, font=HEAD, color=col)
    mono(s, 8.05, 2.25, 4.7, 0.3, "THE COURSE'S FLOWS THIS PAIR CROSSES", size=12, color=INK2, bold=True, track=0.8)
    flows = [("PATHOGENS", "TB raised by silica; cholera"), ("IDEAS", "the rivet, the look, the ads"),
             ("HEALTH KNOWLEDGE", "a study with no row for lungs"), ("ACCOUNTABILITY", "records, accords, signatures"),
             ("POLLUTION", "river metals, ship fuel, waste"), ("MIGRATION", "Busan trainees; Accra porters")]
    for j, (k, v) in enumerate(flows):
        y = 2.62 + j * 0.5
        tag(s, 8.05, y, k, size=10, color=INK)
        text(s, 10.3, y + 0.03, 2.5, 0.5, v, size=12, color=INK2, spacing=1.0)
    text(s, 8.05, 5.68, 4.7, 0.4, "Food: not crossed. We did not force it.", size=13, color=MUTE)
    notes(s, """HANSON · 17:40–18:25 · slide · about 90 words
Think of two people whose lives changed because a company could order abroad: a girl near Dhaka who stayed in school, and a Hong Kong buyer who built a career organising production. Those gains are real. The same order drew water from dry places, put dust in lungs and left cloth in Accra's drains. The price, the look, the jobs and the ideas travel easily. The record, the say and the fees do not.

Evidence: synthesis of the case studies above; locations explain mechanisms and do not reconstruct one itinerary for style 005013599.""")

    # ---------------------------------------------------------------- three decisions
    s = blank(prs, PAPER)
    frame(s, "concl", H, None, part="all",
          sources="EC textile Digital Product Passport (target 2027) · ILO guidance note (2025): national EIS by 2027 · Directive (EU) 2025/1892 · Apparel Recovery Coalition")
    headline(s, "Three decisions, each with someone who pays, someone who checks and a number.", w=11.6, h=1.3)
    cols = ["DECISION", "WHO PAYS", "WHO CHECKS", "THE MEASURE"]
    cw = [4.1, 2.35, 2.6, 3.05]
    rows = [["Link each style code to its sites; fund extraction and wastewater treatment.", "Brand buyers",
             "EU product passport; workers who can see the readings", "Styles with a site record; air and effluent readings published"],
            ["Make injury insurance a national right in Bangladesh, with binding inspections.", "Employers and brands",
             "The Accord's inspectors; the ILO", "What households still pay out of pocket"],
            ["Make producer schemes pay the cities that receive used clothes.", "Producers, through EPR fees",
             "Receiving cities with traders' associations", "Tonnes reaching a second wearer; residue safely handled"]]
    x = MX
    for j, c in enumerate(cols):
        mono(s, x, 2.1, cw[j] - 0.15, 0.3, c, size=11, color=(RED if j == 3 else INK2), bold=True, track=0.8)
        x += cw[j]
    for i, r in enumerate(rows):
        y = 2.5 + i * 1.3
        line(s, MX, y - 0.06, MX + sum(cw), y - 0.06, color=HAIR, lw=0.5)
        x = MX
        for j, cell in enumerate(r):
            text(s, x, y + 0.04, cw[j] - 0.2, 1.2, cell, size=(17 if j == 0 else 14), color=(INK if j in (0, 3) else INK2),
                 spacing=1.05, font=(HEAD if j == 0 else BODY))
            x += cw[j]
    notes(s, """HANSON · 18:25–19:20 · slide · about 115 words
So, three decisions, each with somebody who pays, somebody who checks and a number. First: brands pay to link every style code to its factories, and pay for extraction and wastewater treatment; Europe's product passport can carry the record, and workers should see the readings. Second: Bangladesh makes injury insurance a national right, with binding inspections; measure what households still pay. Third: producer fees reach the cities that receive our clothes; count the pairs that reach a second wearer.

Evidence: EC indicative timetable for the textile Digital Product Passport delegated act (target 2027); dates of application depend on the rule. ILO guidance note (2025) and ILO–BEPZA commitment: national Employment Injury Scheme planned July 2027. Directive (EU) 2025/1892 EPR by 17 Apr 2028 with no destination-country transfer. ARC (Sept 2026) shows a voluntary pilot exists. These are recommendations; costs not estimated.""")

    # ---------------------------------------------------------------- turn it over
    s = blank(prs, PAPER)
    frame(s, "concl", H, "sector", part="all", sources="Akgun et al. 2015 · Greenpeace 2010 · ILO 2024 / HK Labour Dept 2026 · The Or Foundation (advocacy) estimate")
    headline(s, "The price tag paid for the jeans. Who paid for the rest?", w=6.3, h=2.0, size=40)
    text(s, MX, 2.75, 6.1, 2.0, "Each harm in this talk now has a record someone could question, and someone who should answer it.",
         size=BODYPT, color=INK2, spacing=1.12)
    import receipt
    receipt.draw(s, "back", 6.95, 0.85, 5.6, 5.45)
    notes(s, """HANSON · 19:20–19:45 · slide · about 55 words
The price tag paid for the jeans. Who paid for the rest? The lungs, the river, the wage and the drains, and next to each, who should fix it: the three decisions you just heard. Each harm now has a record someone could question, and someone who should answer it.

[Optional prop: hold up the printed receipt and turn it over.]""")

    # ---------------------------------------------------------------- the last line
    s = blank(prs, INDIGO)
    genimg(s, "L-madein", 8.6, 1.35, 4.13, 2.75, label=False)
    text(s, MX, 1.35, 7.9, 4.0, "If value can travel across borders, why shouldn't responsibility?", size=54,
         font=HEAD, color=WHITE, spacing=1.0)
    mono(s, MX, 6.7, 8, 0.3, "GHAD2001 · GROUP 4 · BOB · NETANYA · MEGAN · IAN · SYLVIA · YEWON · HANSON", size=11,
         color=FADED, track=0.8)
    notes(s, """HANSON · 19:45–20:00 · close · about 30 words
At the start, Bob asked who knew which country made their jeans. Almost nobody stayed standing. That is the problem in one room: the label says "Made in", and almost nothing else. If value can travel across borders, why shouldn't responsibility?

[Stop. Hold the silence. Then: "Thank you."]""")
