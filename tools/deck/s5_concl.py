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
    opener(prs, "concl", "05", "Conclusion & suggestions", QUESTIONS, "HANSON", note="""HANSON · 17:20–17:27 · opener · about 15 words
To conclude: what globalisation does to this pair, and what should change.""")

    # ---------------------------------------------------------------- the whole pair returns
    map_slide(prs, "m-concl-all", lit="all", upto=11, labels="sections", note="""HANSON · 17:27–17:40 · map · about 30 words
[Hold up the whole demonstration pair.]
Here is the whole pair again. The red thread has joined every part, and it ends where it began: at the tag, the record, with the people who make decisions.""")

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
    flows = [("PATHOGENS", "silica and TB; cholera from blocked drains"), ("IDEAS", "the rivet, the look, the campaigns"),
             ("HEALTH KNOWLEDGE", "a study with no row for lungs"), ("ACCOUNTABILITY", "records, accords, signatures"),
             ("POLLUTION", "river metals, ship fuel, waste"), ("MIGRATION", "trainees to Busan; porters in Accra")]
    for j, (k, v) in enumerate(flows):
        y = 2.62 + j * 0.5
        tag(s, 8.05, y, k, size=10, color=INK)
        text(s, 10.35, y + 0.02, 2.5, 0.5, v, size=13, color=INK2, spacing=1.0)
    text(s, 8.05, 5.68, 4.7, 0.4, "Food: not crossed. We did not force it.", size=13, color=MUTE)
    notes(s, """HANSON · 17:40–18:25 · slide · about 90 words
Think of two people whose lives changed because a company could place an order abroad. A girl near Dhaka stayed in school because literacy got her a factory job. A buyer in Hong Kong built a career organising production far beyond the harbour. Those gains are real. The same order drew water from dry places, put dust in someone's lungs and left cloth in Accra's drains. That is the paradox in these jeans. The price, the look, the jobs and the ideas travel easily. The record, the say and the fees do not. The pair crosses six of the course's seven flows. It does not cross food, and we did not force it.

Evidence: synthesis of the case studies above; locations explain mechanisms and do not reconstruct one itinerary for style 005013599.""")

    # ---------------------------------------------------------------- three decisions
    s = blank(prs, PAPER)
    frame(s, "concl", H, None, part="all",
          sources="EC textile Digital Product Passport (target 2027) · ILO technical brief, national EIS (July 2027) · Directive (EU) 2025/1892 · Apparel Recovery Coalition")
    headline(s, "Three decisions, each with someone who pays, someone who checks and a number.", w=11.6, h=1.3)
    cols = ["DECISION", "WHO PAYS", "WHO CHECKS", "THE MEASURE"]
    cw = [4.1, 2.35, 2.6, 3.05]
    rows = [["Link every style code to its production sites, and fund dust and fume extraction.", "Brand buyers",
             "EU product passport; workers who can see the air readings", "Share of styles with a site record; exposure readings published"],
            ["Make injury insurance a national right in Bangladesh, with binding inspections.", "Employers and brands, by contribution",
             "The Accord's inspectors; the ILO", "What households still pay out of pocket"],
            ["Make producer schemes pay the cities that receive used clothes.", "Producers, through EPR fees",
             "Receiving cities with traders' associations", "Tonnes reaching a second wearer; residue safely handled"]]
    x = MX
    for j, c in enumerate(cols):
        mono(s, x, 2.1, cw[j] - 0.15, 0.3, c, size=11, color=(RED if j == 3 else INK2), bold=True, track=0.8)
        x += cw[j]
    for i, r in enumerate(rows):
        y = 2.5 + i * 1.22
        line(s, MX, y - 0.06, MX + sum(cw), y - 0.06, color=HAIR, lw=0.5)
        x = MX
        for j, cell in enumerate(r):
            text(s, x, y + 0.04, cw[j] - 0.2, 1.15, cell, size=(18 if j == 0 else 15), color=(INK if j in (0, 3) else INK2),
                 spacing=1.05, font=(HEAD if j == 0 else BODY))
            x += cw[j]
    notes(s, """HANSON · 18:25–19:20 · slide · about 115 words
So, three decisions, and for each one somebody who pays, somebody who checks and a number. First: brands should pay to link every style code to the sites that made it, and pay for extraction on finishing machines. Europe's planned product passports can carry that record, and workers should see the air readings after the installer leaves. Second: Bangladesh can make injury insurance a national right, alongside binding inspections. Measure what households still pay for care. Third: producer fees should reach the cities that receive our clothes. Count how many pairs actually reach a second wearer, and what happens to the rest. A sorter in Accra should be able to trace a payment as easily as we trace a parcel.

Evidence: EC indicative timetable for the textile Digital Product Passport delegated act (target 2027); dates of application depend on the rule. ILO technical brief: national Employment Injury Scheme planned July 2027. Directive (EU) 2025/1892 EPR by 17 Apr 2028 with no destination-country transfer. ARC (Sept 2026) shows a voluntary pilot exists. These are recommendations; costs not estimated.""")

    # ---------------------------------------------------------------- turn it over
    s = blank(prs, PAPER)
    frame(s, "concl", H, "sector", part="all", sources="Back of the illustrative receipt: Akgun et al. 2015 · Greenpeace 2010 · ILO 2024 / HK Labour Dept 2026 · The Or Foundation (advocacy) estimate")
    headline(s, "Turn the receipt over.", w=6.5, h=1.0, size=44)
    text(s, MX, 1.95, 6.3, 2.0, "Each person in this talk now has a record they could question, and someone who should answer.",
         size=BODYPT, color=INK2, spacing=1.12)
    rx, ry, rw, rh = 7.15, 0.95, 5.6, 5.75
    rect(s, rx, ry, rw, rh, fill=WHITE, line=HAIR, lw=0.6)
    mono(s, rx + 0.35, ry + 0.3, rw - 0.7, 0.4, "WHO PAID FOR THE REST?", size=18, color=RED, bold=True, track=1.0)
    items = [("LUNGS", "71 of 74 former sandblasters", "Buyers fund extraction"),
             ("RIVER", "metals in 17 of 21 samples", "Dye houses treat, inspected"),
             ("WAGE", "the pair = 1⅓ months' pay", "National injury insurance"),
             ("DRAINS", "4 in 10 garments → waste", "Producer fees reach Accra")]
    for i, (k, v, fix) in enumerate(items):
        y = ry + 1.0 + i * 1.12
        line(s, rx + 0.35, y - 0.12, rx + rw - 0.35, y - 0.12, color=HAIR, lw=0.5, dash=True)
        mono(s, rx + 0.35, y, 1.4, 0.3, k, size=13, color=INK, bold=True)
        text(s, rx + 1.65, y - 0.03, rw - 2.0, 0.4, v, size=17, color=INK)
        mono(s, rx + 1.65, y + 0.4, rw - 2.0, 0.3, "→ " + fix.upper(), size=11, color=INK2, bold=True)
    notes(s, """HANSON · 19:20–19:45 · slide · about 55 words
[Take Bob's receipt and turn it over to the room.]
Turn the receipt over. On the back is everything the front could not price: the lungs, the river, the wage and the drains, and next to each, who should fix it. Each person in this talk now has a record they could question, and someone who should answer.

[If seat receipts were handed out: "Turn yours over too."]""")

    # ---------------------------------------------------------------- the last line
    s = blank(prs, INDIGO)
    rect(s, 9.0, 1.2, 3.3, 3.3, fill=None, line=FADED, lw=0.75)
    mono(s, 9.0, 2.1, 3.3, 0.5, "MADE IN", size=24, color=FADED, align="c", bold=True, track=1.5)
    mono(s, 9.0, 2.85, 3.3, 0.5, "______", size=24, color=RED, align="c", bold=True, track=1.5)
    text(s, MX, 1.35, 7.9, 4.0, "If value can travel across borders, why shouldn't responsibility?", size=54,
         font=HEAD, color=WHITE, spacing=1.0)
    mono(s, MX, 6.7, 8, 0.3, "GHAD2001 · GROUP 4 · BOB · NETANYA · MEGAN · IAN · SYLVIA · YEWON · HANSON", size=11,
         color=FADED, track=0.8)
    notes(s, """HANSON · 19:45–20:00 · close · about 30 words
At the start Bob asked you to read your label. It said "Made in", and almost nothing else. If value can travel across borders, why shouldn't responsibility?

[Stop. Hold the silence. Then: "Thank you."]""")
