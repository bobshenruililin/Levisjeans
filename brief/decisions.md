# Decision log

Each entry gives what we decided, why, and who decided. **Settled** decisions from the initialisation brief are not reopened.

| # | Date | Decision | Why | Status |
| --- | --- | --- | --- | --- |
| 1 | 28 Nov | The deck is built in code (`tools/deck`) as a PPTX, then converted to Google Slides for the group to edit | Exact positions for the map, labels and thread in any software; plain cuts only | Default (confirm with Bob) |
| 2 | 28 Nov | Ian = the rivet, ideas and advertising; Sylvia = care, the body and cost | The draft's speaker notes, against the swapped slide labels | Default (confirm) |
| 3 | 28 Nov | Seat receipts are printed four to an A4 sheet | The head count is unknown; print as many as needed | Default |
| 4 | 28 Nov | **The M0 wash changes from medium indigo to the real light, destroyed wash** | The HK listing photo shows 005013599 as a light, bleached, heavily ripped wash. Matching it keeps the "this pair" claim honest and strengthens the finishing argument | Recommended: Bob approves M0 |
| 5 | 28 Nov | **Real price** HK$1,199 list / HK$199 sale (83% off, sold out) replaces the illustrative HK$600 | Read on levi.com.hk, 28 Nov | Done |
| 6 | 28 Nov | **"EU law demands a record" corrected to France's AGEC law** (art. 13-I, decree 2022-748, from 2023) | The productinfo record matches AGEC's stages; the EU passport is not yet in force | Done |
| 7 | 28 Nov | Our code has **no** France/EU record (checked) | productinfo.levi.com/products/00501-3599: "No product information found" | Done |
| 8 | 28 Nov | **Aral claim softened** to "anaemia documented; dust–lung link not shown" | Crighton et al. 2011 | Done |
| 9 | 28 Nov | **"Four deaths at a Pakistani supplier" removed** | Reports cite one killed and four injured at Combined Fabrics | Done; flagged to ChatGPT to confirm |
| 10 | 28 Nov | **Line-drying exact shares kept off the slide** ("fewer than 1 in 5" vs "most") until the PDF is checked | The country order in the draft was inconsistent | Open |
| 11 | 28 Nov | Section openers are indigo cards carrying the brief's exact section names and questions, followed by the map | Structure is worth 15 marks; it keeps the paper map seamless with the photo | Done |
| 12 | 28 Nov | Crop slides are skipped; the map cuts straight to a generated close-up. A hairline frame on the map marks the part | ChatGPT output resolution can't support full-bleed crops of the composite | Done |
| 13 | 28 Nov | The red thread is straight and taut between pins | Reads as an investigation board; Catmull curves overshot | Done |
| 14 | 28 Nov | HK textile export value HK$1,458/t, so **under HK$1 for our pair** | EPD 2024, Plate 3.6; the pair weight is our estimate | Done |
| 15 | 28 Nov | Levi's is **not** in the Apparel Recovery Coalition; we say so | Four brands: H&M, Inditex, BESTSELLER, adidas | Done |
| 16 | 28 Nov | **Images generated in-house** with `gpt-image-2.6-sunburst` (OpenAI Images API, edits endpoint with real references); `quality=max` + `complexity=high` for finals | Bob's instruction; images support the document, typography stays native | Done |
| 17 | 28 Nov | **M0 = take 2** (button fly, knee-centred rips) + a masked accuracy edit: the 501's fly buttons are **concealed** behind a placket | Accuracy to the real 501 | Done |
| 18 | 28 Nov | Edit windows recalibrated to the real M0 (`assets/anatomy/anatomy-m0.json`); change-aware compositing (paper keeps M0, only new objects transfer) | Removes vignettes and halos; frames never cut | Done |
| 19 | 28 Nov | Tag and care label composited as **colour-lifted components** (tag from take 2 for shape consistency with the opener tags and C4) | Consistency across the map, openers and close-ups | Done |
| 20 | 28 Nov | Rejected: D4 takes 1 and 3, D5 rivet, D6 take 1, the first tags 02 and 03, M0 take 1 (reasons in `ledger.csv`) | QA | Done |
| 21 | 28 Nov | **Fewer secondary labels:** no running head, no five-name nav strip, one scale tag, no close-up kickers. The little photographic pair with a red dot is the navigation | Bob's feedback | Done |
| 22 | 28 Nov | Section openers are **photographed swing tags** printed with the section name (one tag, text-only edits), beside the questions and the little jeans with the section's parts in red | Signs generated as images; the record motif | Done |
| 23 | 28 Nov | **Receipt shortened** to item, price and four unpriced costs; the back gives four costs → who pays. Seat copies: 8 sheets (31 seats) | Bob: the old receipt was too long and unclear | Done |
| 24 | 28 Nov | Campaign stills are real: *Launderette* (Google Arts & Culture / Sunspel), Beyoncé (Hypebeast), Rosé (ELLE SG), Alia Bhatt (PR Newswire) | Real people and campaigns are never generated | Done |
| 25 | 28 Nov | No real Kantamanto photo could be licensed; the Accra slide shows a GENERATED bale labelled as an object, not the place. Kojima photo blocked (Wikimedia 429); the patchwork close-up stands in | Honesty about what is real | Open: add `kantamanto-photo.jpg` if one is found |
