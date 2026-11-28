# Image handoff for Astra (ChatGPT image generation)

**Project:** *Teach Me Destructed*, the anatomy of one pair of Levi's 501s (GHAD2001, Group 4, HKU). Presented Monday 30 November 2026.
**Branch:** `claude/exciting-cerf-k4zt5u`. Commit images to `assets/anatomy/` only. Don't edit anything else.
**Tools:** ChatGPT image generation. Kling (gpt-image-2) only as a fallback. **Never Higgsfield.**

## How the images are used

The talk is built on one photograph of one pair of jeans: an overhead, museum-catalogue flat lay. Each physical detail of the pair (tag, cotton, knee, hand, rivet, culture panel, care label, wallet, hems) opens one part of the talk.

The deck code draws the red thread, labels, leader lines and dimming on top of the photo, so **the images must contain no text, no lines and no labels.**

The code assumes the pair is always in the same place. If the pair moves, grows, shrinks or changes wash between images, the map breaks. Consistency matters more than beauty.

## Order of work (each step needs the previous one approved)

| Step | File(s) | Gate |
| --- | --- | --- |
| 1 | `M0.png` | **Bob approves M0 before any detail edit.** Post it and wait. |
| 2 | `D1`…`D9` (edits of M0) | Each one is checked against the rejection rule below |
| 3 | `C1`…`C9` (close-ups) | Same light and wash as M0 |
| 4 | `C10-materials.png` (optional) | Only if time allows |

The composite, crops and final view are made **in code** by Claude from M0 + D1–D9. You don't make them.

## Step 1 · M0, the master garment

**Attach** `assets/anatomy/guide/G0-layout-reference.png` as the composition reference. It fixes the pose, placement and scale: waistband at the top, both hems at the bottom, the pair centred, about 82% of the image height. Match its outline as closely as the model allows: same position, same leg spread, same proportions. Don't copy its flat colours. It's a diagram, not a style.

**Size:** portrait. Use 2:3 (1024×1536) or larger if available (the highest resolution offered). 3:4 is fine too. Claude pads the paper background to fit either.

**Prompt (paste verbatim):**

> Create the master visual asset for a university presentation, *Teach Me Destructed: The Global Life of One Pair of Levi's 501s*. Aesthetic: luxury fashion editorial meets investigative documentary meets museum artifact photography. Subject: one pair of light-blue, heavily bleached and abraded, straight-leg, 100% cotton jeans with a factory-made "destroyed" finish: large rips across both knees and the lower thighs, crisp white weft threads bridging the holes, frayed edges, copper rivets and a button fly, photographed **directly overhead, front-facing, fully visible from waistband to both hems**, centred, with generous empty space on all sides for annotations. Photorealistic cotton twill with visible diagonal weave, believable stitching, natural small folds, tactile and photographed, never plastic CGI. Soft, broad, neutral studio light, slight top-left key, a faint natural contact shadow. Background: seamless pale neutral-grey studio paper, evenly lit (and a transparent-background version if supported). No text, labels, logos, brand marks, tabs, patches with writing, watermarks or typography anywhere. 3:4 portrait, highest resolution available. This image is the fixed reference for every later image: proportions, wash, light, camera angle and scale must never change.

Add this line after the prompt: *"Match the attached layout reference exactly for pose, placement and scale: the waistband top at about 9% of the image height, the hems at about 91%, legs straight and slightly apart, five belt loops visible across the front, a coin pocket on the left side of the image."*

**Match the real pair's wash.** Our product code is a light, bleached, heavily destroyed wash (see `assets/authentic/levi-hk-005013599-listing.png`, Levi's Hong Kong listing). Use that screenshot **only** as a reference for the wash colour and the character of the rips. Don't copy the model, the pose, the photo or any logo, patch or printed text. The guide's flat dark blue is a placeholder colour, not the wash. Keep the rips mainly on the knees and lower thighs, so the left front pocket panel and the right thigh stay intact cloth for the D2 and D6 edits.

**Background colour.** It must be a cool or neutral light grey (around RGB 228–236, with no yellow cast). **Not cream, not ivory, not white.** The slide background is sampled from this paper, so a warm cast ruins every slide.

Make 3–4 takes and pick the one with the cleanest silhouette, the most believable twill and the most even background. Save it as `M0.png`. Save the others as `M0-take2.png` and so on, and log them all.

## Step 2 · Detail edits D1–D9 (each one edits M0, inside one window only)

**Method A (preferred):** in ChatGPT, upload `M0.png`, use the **select/brush edit tool** to paint *only* the window shown in `guide/G1-regions-annotated.png`, then paste the prompt.
**Method B:** upload `M0.png` and the matching mask from `guide/masks/<file>.png` (white = the editable window) and say "edit only the white area of the mask".

Begin every edit prompt with: *"Edit this photograph inside the selected area only. Keep the jeans' position, scale, wash, lighting and the paper background identical everywhere else. No text, logos or labels."*

Claude pastes only the window back onto M0 with a feathered edge, so small drift outside the window doesn't matter. **Inside the window, the garment's seams, pocket lines and edges must still line up with M0.** If they don't, redo the edit.

| File | Window (audience view) | Edit prompt (after the standard opening) |
| --- | --- | --- |
| `D1-cotton.png` | Upper-left waistband and coin pocket | The denim here gradually loosens into soft white cotton fibres and spun yarn, as if the fabric is returning to its raw material; a single open cotton boll rests at the coin pocket. Photographic, delicate, no glow. |
| `D2-hand.png` | Left front pocket panel, below the pocket opening | A rectangular cutaway window in the denim, like a museum cross-section, through which we see a weathered adult working hand guiding denim under a sewing-machine presser foot, fingertips faintly indigo-stained. The window has clean, cut denim edges. No face, no jewellery, no branding. It must read as a view through a window, never a severed hand: show the wrist continuing out of frame. |
| `D3-knee.png` | Left knee | Sharpen the existing factory rip on the left knee: crisp white horizontal weft threads bridging the hole, a few frayed blue warp ends, and a trace of pale grey mineral dust caught in the fibres. |
| `D4-tag.png` | Belt loop at top centre-left | A blank, plain kraft-paper swing tag hangs from the belt loop on thin natural cotton string and lies flat on the denim, angled slightly. No printing on the tag. |
| `D5-rivet.png` | Right front pocket, outer corner | Make the copper rivet at the corner of the pocket a clear focal point: slightly burnished, warm copper with fine wear, the surrounding stitches crisp. No lettering on the rivet. |
| `D6-culture.png` | Right thigh | An editorial patchwork panel set into the thigh, sewn in as if real: four to six contrasting denim textures (rigid selvedge, bleached light blue, black denim, a heavily distressed patch, a fine-wale panel) joined with visible stitching. No logos and no prints with writing. |
| `D7-carelabel.png` | Just above the right side of the waistband | A blank white woven care label, sewn inside the waistband, folded out over the top edge so it lies on the paper. No symbols or text on it. |
| `D8-wallet.png` | Right front pocket opening | A worn brown leather wallet partly emerging from the front pocket opening, with a folded blank white till receipt tucked beside it. No text on the receipt, no logos on the wallet. |
| `D9-hems.png` | Both hems and the paper below them | Left hem: a neat, visible repair in copper-coloured thread (a darned patch with small, careful running stitches), wearable and clean. Right hem: fraying into loose indigo and white fibres that trail a short way onto the paper. |

Save each edit as a **full-frame** image (the whole of M0 with the edit applied), not just the window.

## Step 3 · Close-ups C1–C9 (macro, landscape)

**Attach `M0.png` as the reference** for wash, twill and light. **Size:** landscape, 16:9 if offered, otherwise 3:2 (1536×1024) or larger. Keep the subject in the **right two-thirds** of the frame and leave the **left third calm** (plain denim or paper, softly out of focus) for a headline. Same studio light, slight top-left key, shallow depth of field. No text anywhere.

| File | Subject |
| --- | --- |
| `C1-cotton.png` | Macro of indigo twill unravelling into white cotton fibres and a cotton boll; the transition is the subject |
| `C2-hand.png` | A weathered hand guiding denim under a sewing-machine presser foot, seen through the cut denim window, indigo-stained fingertips. No face or jewellery; the wrist continues out of frame |
| `C3-knee.png` | Extreme macro of the knee rip: white weft threads across the hole, frayed blue warp ends, a trace of pale mineral dust. **This is the cold-open image (slide 1).** Make it beautiful |
| `C4-tag.png` | The blank kraft swing tag on its cotton string, resting on denim beside a belt loop. Tag blank |
| `C5-rivet.png` | The copper rivet at the pocket corner, burnished, with fine stitch detail. Strong and sculptural |
| `C6-culture.png` | The patchwork panel: contrasting denim textures meeting at a seam |
| `C7-carelabel.png` | The blank white woven care label folded out of the waistband; a fine woven texture, no symbols |
| `C8-wallet.png` | The wallet emerging from the pocket with a folded blank receipt; leather grain, paper fibre |
| `C9-hems.png` | Both hems side by side: copper-thread repair on the left, fraying fibres trailing onto paper on the right |

Optional `C10-materials.png`: a still life on the same paper of a small fold of raw indigo twill, a few loose copper rivets and buttons, a cone of thread and a pinch of raw cotton. No labels.

## Rejection rule (redo the take if any of these is true)

- The pair's proportions, wash, colour, camera angle or position changed (compared with M0 / the layout guide)
- Any text, logo, brand mark, red tab, leather patch with writing, or watermark appears
- The number of pockets, rivets or belt loops changed
- A face appears
- A hand reads as severed
- The background is cream, ivory, yellow or textured
- The fabric looks plastic, CGI or over-sharpened

## Logging (required; the methodology report uses this)

Add one row per take, **kept or not**, to `assets/anatomy/ledger.csv`:

```
file,model,prompt_ref,date,decision,reason
M0-take1.png,ChatGPT image gen,M0,2026-11-28,rejected,hems cropped at bottom edge
M0.png,ChatGPT image gen,M0,2026-11-28,kept,cleanest silhouette; even paper
```

`prompt_ref` is the row name in this file (M0, D1…D9, C1…C9). If you changed the prompt wording, add a short note in `reason`.

## What NOT to generate (these must be real, credited evidence; Claude collects them)

News pages, documents, reports, patents, campaign stills, real people, real places (Accra, Kantamanto, harbours, the Aral Sea, factories, Rana Plaza). Generated images show **only the pair and its details**, and every one carries a **GENERATED** tag in the deck.
