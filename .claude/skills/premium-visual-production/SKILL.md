---
name: premium-visual-production
description: Human-directed, premium visual production for any creative project (decks, sites, print, campaigns). Use whenever a project needs generated or composited imagery, a visual identity, a moodboard, a storyboard or an asset inventory, or when images must be consistent across scenes. Covers research → art direction → reference-driven image generation (OpenAI Images API, GPT Image 2.6 Sunburst) → visual QA → native, editable implementation, with an asset manifest that records prompts, references, settings and cost.
---

# Premium visual production

The standard is **exceptional, human-directed visual design**, never generic AI aesthetics. Every image must earn its place: it has a narrative job, it matches an approved reference, and it survives inspection at full size. Typography, navigation and layout stay **native and editable**. Images support the document; they never replace its structure.

Work in five phases, in order. Don't generate a final asset before Phase 2 is written down.

---

## Phase 1 · Research

1. **Understand the client's identity first.** Read the brief, the audience and the marker or buyer. Find what has already been rejected and why. Write 5–10 lines in `brief/identity.md`: the purpose, the audience, the tone, constraints (legal, ethical, brand), and what "success" looks like.
2. **Find excellent real-world references**: editorial photography, museum and auction catalogues, exhibition design, investigative journalism, brand books, typography specimens. Prefer primary sources (the publisher's or the photographer's page).
3. **Analyse each reference** in `research/references.md` across six axes: composition, typography, palette, lighting, texture and visual storytelling. Note what to borrow (a principle) and what not to copy (a look).
4. **Save permitted references** only: public domain, open licence, or the client's own material, in `assets/references/` with a `sources.csv` (file, URL, licence, date, what it teaches). For copyrighted work, save the link and notes, not the file. Keep private client material out of public repos.

## Phase 2 · Art direction

1. **The visual identity and design system** go in `brief/creative-direction.md`:
   - colour tokens with hex values and the role of each (one accent reserved for meaning, e.g. harm or a call to action);
   - a type pairing and one scale of 4–5 sizes;
   - grids, margins and image frames;
   - the light, the camera and the ground for every photograph (e.g. "cool grey seamless paper RGB 210/210/212, soft top-left key, faint contact shadow");
   - a **bench** of banned clichés: cream paper, gradient blobs, icon grids, italic flourishes, stock-photo people, fake documents, purple-blue glow.
2. **A moodboard**: 6–12 references with one line each on why. A contact sheet is fine.
3. **A storyboard or asset inventory before final generation.** Use `templates/storyboard.md`. Every row gives: the slot, its **narrative purpose** (one sentence: what the image proves or makes the viewer feel), the subject, the reference image(s), the size and ratio of the slot it fills, the text that will sit on or next to it, and the source type (GENERATED / REAL / DIAGRAM).
4. **Keep the categories apart.** Real places, real people, news, documents and data are captured from real sources, never generated. Generated images are tagged GENERATED in the product.

## Phase 3 · Image generation

Use the OpenAI Images API through the configured network secret. **Never read, print, log or commit an API key**; the proxy injects authentication. Use `scripts/imagegen.py` (single job) and `scripts/imagebatch.py` (parallel jobs from a JSON spec). Both write `manifest.jsonl` with the prompt, references, mask, settings, seconds, token usage and estimated cost.

| Setting | Use |
| --- | --- |
| `model` | `gpt-image-2.6-sunburst` for premium production |
| `quality=max` + `complexity=high` | Important final assets: hero images, close-ups, anything shown large or containing text |
| `quality=high` | Masked edits whose window is composited into an approved master; secondary assets |
| `quality=low`/`medium` | Exploratory drafts, composition tests, prompt tuning |
| `size` | Match the slot's ratio (e.g. `2048x3072` for 2:3 masters, `2048x1808` for ~1.13 panels); sizes in multiples of 16 |

**Consistency rules (the most important part):**
1. **An approved master first.** Generate 2–4 takes of the master subject (character, object or product), inspect them, pick one and log why. Nothing downstream starts before approval.
2. **Pass real images, not adjectives.** Use `/v1/images/edits` with references: the approved master, a crop of its texture or paper, the real product photo (for colour and materials only), and a layout guide drawn in code for pose and placement.
3. **Edit inside fixed windows.** For details on the master, send the master plus an RGBA mask (alpha 0 = editable) and say "edit only inside the transparent area; keep everything else identical". Then **composite only the window back in code**, with a feathered edge, so the rest stays pixel-identical.
4. **Generate components separately and composite** when that is more precise: overlays, labels, threads, arrows, dimming and UI are drawn in code, never baked into the photograph.
5. **One house-style paragraph** (light, ground, lens, texture, banned elements) is appended to every prompt. Keep it in `prompts/STYLE.txt`.
6. **Generated text:** use it only for short, exact strings (a tag or a label), quote them verbatim in the prompt, and check every letter in QA. Anything longer, or anything that must be editable, is set natively.

## Phase 4 · Quality assurance

Inspect **every** image at full size, and its key regions at 100% crop. Use `templates/qa-checklist.md`. Reject and regenerate (or make a targeted masked edit) when any of these is true:

- It has a generic AI look: plastic sheen, over-smoothed texture, symmetrical "perfect" arrangement, glow, HDR halos, meaningless bokeh.
- Anatomy is wrong: hands, fingers, wrists, faces (avoid faces altogether unless the brief needs them and they are clearly fictional).
- **The object is inaccurate against the reference.** Check construction details the way an expert would (on jeans: fly type, rivet positions, pocket count, belt loops, stitching).
- Styling is inconsistent with the master: light direction, ground colour, wash or palette, scale or position.
- It has unnecessary embellishment, or artifacts: smeared text, fused objects, repeated textures, seams at mask edges.

For each rejection, log the reason in `ledger.csv` (file, model, prompt_ref, date, decision, reason). **Compare with the reference side by side**, and **refine one weakness at a time** with a masked edit rather than regenerating everything. Total the cost from `manifest.jsonl` (`scripts/cost.py`) and report it.

## Phase 5 · Implementation

- Place approved images in the product. Typography, navigation, labels, charts and interface stay native and editable (PPTX shapes, HTML or CSS), not baked into images.
- Keep the **high-resolution masters** in `assets/` untouched. Export optimised derivatives (JPEG q85 or WebP, at the display size × 2) to `build/` for web or slides.
- Credit real images on the surface where they appear. Tag generated images.
- Protect client artwork and private references: no uploads to third-party services without consent, no secrets in commits, and a `.gitignore` for any private reference folders.
- Finish with a contact sheet of the product. Check the whole system for consistency before handing off.

---

## Quick start

```bash
# single image (generations); add --ref to switch to /v1/images/edits
python3 .claude/skills/premium-visual-production/scripts/imagegen.py out.png "prompt" --size 2048x1808 --quality max --complexity high --ref master.png --manifest assets/manifest.jsonl
# batch from spec (see templates/spec-example.json)
python3 .claude/skills/premium-visual-production/scripts/imagebatch.py spec.json --workers 4 --style prompts/STYLE.txt --manifest assets/manifest.jsonl
python3 .claude/skills/premium-visual-production/scripts/cost.py assets/manifest.jsonl
```

**Portability:** this folder is self-contained (Python 3 + `requests` + Pillow). To use it in another repository, copy `.claude/skills/premium-visual-production/` into that repository's `.claude/skills/`, or into `~/.claude/skills/` for every project.
