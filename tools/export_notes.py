"""Export speaker notes per member, a storyboard and a timing table from the built deck.

Spoken words = notes text before 'Evidence:' with [stage directions] removed.
Pace: 135 words per minute (the draft's measured pace was 130-140).
"""
import re, os, collections
from pptx import Presentation

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
WPM = 135
ORDER = ["Bob", "Netanya", "Megan", "Ian", "Sylvia", "Yewon", "Hanson"]
# v3 run-of-show (target 19:30 including ~50 s of live pauses: film, stand-up, hands-up beats)
WINDOWS = {"Bob": (0, 190), "Netanya": (190, 420), "Megan": (420, 610), "Ian": (610, 745), "Sylvia": (745, 900),
           "Yewon": (900, 1050), "Hanson": (1050, 1180)}


def mmss(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main():
    prs = Presentation(os.path.join(ROOT, "build", "teach-me-destructed.pptx"))
    rows = []
    for i, sl in enumerate(prs.slides, 1):
        n = sl.notes_slide.notes_text_frame.text if sl.has_notes_slide else ""
        first = n.strip().split("·")[0].strip().title() if n.strip() else ""
        speaker = first if first in ORDER else ""
        spoken = n.split("Evidence:")[0]
        lines = spoken.split("\n")[1:] if speaker else []
        spoken = re.sub(r"\[[^\]]*\]", "", "\n".join(lines))
        words = len(re.findall(r"[A-Za-z0-9'’\-]+", spoken))
        texts = []
        for sh in sl.shapes:
            if sh.has_text_frame and sh.text_frame.text.strip():
                texts.append(sh.text_frame.text.strip().replace("\n", " "))
        head = max(texts, key=len)[:110] if texts else ""
        rows.append(dict(n=i, speaker=speaker, words=words, notes=n, head=head, spoken=spoken.strip()))

    # per-speaker files
    d = os.path.join(ROOT, "presentation", "speaker-notes")
    os.makedirs(d, exist_ok=True)
    by = collections.defaultdict(list)
    for r in rows:
        if r["speaker"]:
            by[r["speaker"]].append(r)
    summary = []
    t = 0
    for sp in ORDER:
        rs = by[sp]
        w = sum(r["words"] for r in rs)
        secs = w / WPM * 60
        a, b = WINDOWS[sp]
        summary.append((sp, len(rs), w, secs, b - a, a, b))
        with open(os.path.join(d, f"{ORDER.index(sp) + 1}-{sp.lower()}.md"), "w") as f:
            f.write(f"# {sp}: speaker notes\n\n")
            f.write(f"Target window **{mmss(a)}–{mmss(b)}** ({b - a} s). Script: **{w} words ≈ {mmss(secs)}** at {WPM} wpm.\n\n")
            f.write("Read the spoken part aloud with a stopwatch. Keep the content; change the wording to your own voice. "
                    "Square brackets are actions, not words to say. The *Evidence* paragraph is for Q&A and is not read out.\n\n")
            for r in rs:
                f.write(f"## Slide {r['n']}\n\n")
                body = r["notes"].split("\n", 1)[1] if "\n" in r["notes"] else r["notes"]
                body = body.replace("Evidence:", "\n*Evidence:*")
                f.write(f"> {r['notes'].splitlines()[0]}\n\n{body.strip()}\n\n")
    # storyboard
    with open(os.path.join(ROOT, "presentation", "storyboard.md"), "w") as f:
        f.write("# Storyboard (generated from the deck)\n\n| # | Speaker | Words | On screen (longest text) |\n| --- | --- | --- | --- |\n")
        for r in rows:
            f.write(f"| {r['n']} | {r['speaker'] or '-'} | {r['words'] or ''} | {r['head'].replace('|', '/')} |\n")
    # timing
    with open(os.path.join(ROOT, "presentation", "rehearsal.md"), "w") as f:
        f.write("# Rehearsal and timing\n\n")
        f.write(f"Estimated at {WPM} words per minute. Handoffs are silent (the next speaker steps forward as the slide changes).\n\n")
        f.write("| Speaker | Slides | Words | Estimate | Window | Budget |\n| --- | --- | --- | --- | --- | --- |\n")
        tot = 0
        for sp, n, w, secs, budget, a, b in summary:
            tot += secs
            f.write(f"| {sp} | {n} | {w} | {mmss(secs)} | {mmss(a)}–{mmss(b)} | {mmss(budget)} |\n")
        f.write(f"| **Total** | | | **{mmss(tot)}** | | 20:00 (±2:00) |\n\n")
        f.write("""## Run-throughs

1. **Sunday morning, run 1.** One stopwatch per speaker; write the real split next to each window above. Anyone more than 15 s over cuts from their own slide notes, never the qualification ("not shown", "not established").
2. **Sunday evening, run 2 (target 19:30, never above 21:00).** Full run with the film, the stand-up beat and the demonstration pair.
3. **Bumpers are 5 seconds.** Openers, maps, close-ups and campaign stills get one sentence each. Ian's four campaign stills: about 5 seconds each, talking straight across the clicks, then land on the audience slide.
4. **If the talk runs long, cut in this order:** the mills slide (Netanya), the detail on the harbour slide (Megan), the "invited in" slide text (Ian), the first-border slide (Yewon). Never cut a whole section.
5. **One clicker.** Bob runs the clicker throughout and follows each speaker's cue word, so nobody passes a device.

## Handoff bridges (say the next name; the next speaker is already standing)

| From → to | Bridge line (last sentence) |
| --- | --- |
| Bob → Netanya | "Netanya starts where the cloth was a crop." |
| Netanya → Megan | "Megan follows the hands that sew." |
| Megan → Ian | "Ian takes it from the shop window." |
| Ian → Sylvia | "Sylvia follows the pair home." |
| Sylvia → Yewon | "Yewon follows the pair out of the wardrobe." |
| Yewon → Hanson | "Hanson brings the thread home." |

## Live beats

| Slide | Who | Beat |
| --- | --- | --- |
| 1 | Bob | The 16-second film plays by itself, with sound: check the laptop audio goes to the room speakers before the class. Say nothing until the piano note on the ripped pair, then click |
| 3 | Bob | "Stand up if you're wearing jeans. Stay standing if you know which country made them." Three seconds, then sit |
| Before opener | Netanya | Hands up: 100, 1,000 or 3,700 litres? |
| Usage opener | Ian | "Feel the corner of your front pocket." Two seconds |
| After opener | Yewon | "Where did your last pair go?" Two seconds |
| Last slide | Hanson | Callback to who stayed standing; two seconds of silence; "Thank you." |

## Q&A: jump straight to a backup slide

Type the slide number and press Enter (PowerPoint and Google Slides both support this).

| Likely question | Slide |
| --- | --- |
BACKUP_ROWS
""")
    # backup map for Q&A
    rp = os.path.join(ROOT, "presentation", "rehearsal.md")
    txt = open(rp).read()
    rows_b = []
    for n, sl in enumerate(prs.slides, 1):
        for sh in sl.shapes:
            if sh.has_text_frame and sh.text_frame.text.upper().startswith("BACKUP · "):
                rows_b.append(f"| {sh.text_frame.text.split('·', 1)[1].strip().capitalize()} | **{n}** |")
    open(rp, "w").write(txt.replace("BACKUP_ROWS", "\n".join(rows_b)))
    for sp, n, w, secs, budget, a, b in summary:
        print(f"{sp:8s} slides {n:2d} words {w:4d} est {mmss(secs)} budget {mmss(budget)}")
    print("total", mmss(sum(x[3] for x in summary)))


if __name__ == "__main__":
    main()
