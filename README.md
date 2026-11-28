# Teach Me Destructed: the anatomy of one pair

GHAD2001 Globalisation and Health (HKU) · Group 4 · Levi's 501 Original "Teach Me Destructed" (PC9 005013599).
The talk is on Monday 30 November 2026. The methodology report is due Friday 4 December, 23:59.

| Folder | What's in it |
| --- | --- |
| `brief/` | The rubric, the creative direction and the decision log |
| `assets/anatomy/` | The master garment (M0), detail edits, close-ups, the take ledger and **IMAGE-HANDOFF.md** (for Astra) |
| `assets/authentic/` | Real, credited evidence: screenshots, archive images, news. Never generated |
| `research/` | The claim ledger, the research brief (for ChatGPT), the bibliography, lecture links and limits |
| `presentation/` | The storyboard, speaker notes per member, rehearsal plan, backup slides |
| `methodology/` | The research log, the contribution log and the report draft |
| `tools/` | Geometry of the pair, the guide renderer, the composite and the deck builder |
| `build/` | The generated deck (PPTX/PDF) and previews |

## When Astra's images land (one command each)

```bash
python3 tools/composite.py              # M0 + D1..D9 -> composite.png, paper.json (auto-fits the pair to the guide)
python3 tools/deck/build.py --pdf       # rebuilds build/teach-me-destructed.pptx and .pdf (close-ups C1..C10 are picked up automatically)
python3 tools/export_notes.py           # refreshes presentation/speaker-notes/, storyboard.md and rehearsal.md timings
python3 tools/props.py                  # re-renders the print props if any number changed
```

Real evidence goes in `assets/authentic/`, named as listed in `assets/authentic/CAPTURE-LIST.md`. Numbers live in `tools/deck/facts.py` and `research/claim-ledger.csv`.
