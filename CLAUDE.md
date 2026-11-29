# CLAUDE.md

## Standard for all creative work

The bar is **exceptional, human-directed visual design, not generic AI aesthetics.** For any imagery, visual identity, moodboard, storyboard or generated asset, use the project skill **`premium-visual-production`** (`.claude/skills/premium-visual-production/SKILL.md`). It has five phases, done in order:

1. **Research:** the client's identity first; real-world references analysed for composition, type, palette, light, texture and storytelling; only permitted references saved, with their source links.
2. **Art direction:** a design system (tokens, type scale, grid, light and ground), a moodboard, and a storyboard or asset inventory in which **every image has a written narrative purpose**, before any final generation.
3. **Generation:** the OpenAI Images API through the network secret (never handle or commit keys). The model is `gpt-image-2.6-sunburst`, with `quality=max` + `complexity=high` for finals and lower quality for drafts. Pass **real reference images** to `/v1/images/edits`, edit inside masked windows, and composite components in code.
4. **QA:** inspect every image at full size and in 100% crops. Reject generic AI looks, wrong anatomy, inaccurate objects, inconsistent style and artifacts. Compare against the references, fix one weakness at a time with targeted edits, and log every take and its cost.
5. **Implementation:** images support the document; typography, navigation, labels and charts stay native and editable. Keep masters at full resolution and export optimised derivatives. Credit real images, disclose generated ones (in this project: one statement on the credits slide and in the methodology report, decided by Bob on 28 Nov), and protect client material.

**Portability:** the skill folder is self-contained. Copy `.claude/skills/premium-visual-production/` into another repository's `.claude/skills/`, or into `~/.claude/skills/` to use it everywhere.

## This repository: *Teach Me Destructed* (GHAD2001 Group 4, HKU)

A 20-minute talk (Monday 30 Nov 2026) and a 1,500-word methodology report (due 4 Dec) on one product: Levi's 501 Original "Teach Me Destructed", **PC9 005013599**. The concept is **the anatomy of one pair**: one master photograph of the classic 501 (`assets/anatomy/H1-map.png`) is the table of contents, and our pair, "Teach Me Destructed" (`M0.png`), is the special version. The cold open is a 16-second film (`assets/film/hook-film-v2.mp4`, built by `tools/film/edit.py`; plan in `presentation/film-plan.md`): an insect's-eye flight across the pair along the map's route, ending on our ripped pair. Left = Before, right = Usage, bottom = After, the whole pair = Conclusion. A code-drawn red thread joins the parts in talk order.

**Rebuild everything:**
```bash
python3 tools/composite.py        # M0 + detail edits -> assets/anatomy/composite.png (+ paper.json)
python3 tools/deck/build.py --pdf # build/teach-me-destructed.pptx and .pdf
python3 tools/export_notes.py     # speaker notes per member, storyboard, timing
python3 tools/props.py            # print props (receipt, seat copies, care label, map card)
python3 tools/film/edit.py        # hook film v2: cut, grade, sound design, mix -> assets/film/hook-film-v2.mp4
```

**Where things are:**

| Path | What |
| --- | --- |
| `tools/deck/` | The deck, built in code (python-pptx) and fully editable. `kit.py` holds the design tokens and components; `s1_intro.py`…`s6_backup.py` hold the slides and notes; `facts.py` holds the numbers |
| `tools/geometry.py` + `assets/anatomy/anatomy-m0.json` | Part windows and anchors measured on M0. Re-measure if M0 changes |
| `tools/gen.py`, `tools/genbatch.py` | The project's image generation. Every call is logged in `assets/anatomy/manifest.jsonl` (prompt, references, settings, tokens, estimated cost) and `ledger.csv` (kept or rejected, with the reason) |
| `assets/anatomy/prompts/` | `STYLE.txt` (house style) and the stage specs |
| `assets/authentic/` | Real, credited evidence only (`sources.csv`). Never generated |
| `research/claim-ledger.csv` | Every number on a slide, with its source, scale, method, limits and counterpoint |

**Non-negotiables:**
- Every evidence slide carries a scale tag (THIS PAIR / THIS BRAND / THIS SECTOR), set as a quiet small-caps line. Generated images are disclosed once, on the credits slide and in the methodology report, not tagged on each slide.
- Real places, people, news and documents are never generated.
- Headlines state findings.
- Red is reserved for the thread, open questions and harms.
- No cream paper, no accent bars, no italic flourishes.
- Keep secondary labelling minimal: the little photo of the pair with a red dot is the navigation.
