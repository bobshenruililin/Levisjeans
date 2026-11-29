# Hook film v2: "The thread, at insect height" (plan, not yet shot)

*28 Nov 2026. 15 seconds, music, no voice. Replaces the 8-second morph on slide 1. Bob speaks after the last frame.*

## 1. What I understood

- **We are tiny.** The camera is an insect on the jeans, so the pair becomes a landscape: twill ridges are hills, a seam is a road, the rip is a canyon of hanging threads, a rivet is a copper monument, and the frayed hem is a coastline.
- **Every landscape turns into a scene from the talk.** Each jeans shot is composed to match the shape of the scene it becomes:
  - twill diagonals become furrows in a cotton field;
  - a needle's strike becomes a laser's strike;
  - the frayed hem becomes a beach covered in textile waste.

  The two shots inspire each other, and the cut happens on the shared shape.
- **The pair changes as we go.** It starts as a dark, new 501, gets faded by the laser, ripped open, and ends as our pair, "Teach Me Destructed".
- **It is directed, not generated at random.** Every shot has a written purpose, a start frame designed on our references, a camera move, a transition and a music beat. One look runs through all of it.
- **The route is the red thread.** The film flies the same route as the map, in talk order: cotton, the hand at the needle, the knee, the rivet and the culture, the hems, then the whole pair. The film becomes a trailer for the table of contents.

## 2. Structure: 8 shots, 15 s, 120 BPM (one beat = 0.5 s)

| # | Time | Beats | Shot (jeans as landscape → talk scene) | Talk link | Source | Into next |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0:00–0:02 | 4 | **Landing.** Insect's-eye view on new dark-indigo twill. The camera glides low over the ridges; a copper rivet rises on the horizon like a sunrise | The pair is our map (Bob) | Generated, from H1 | The twill diagonal lines up with the field rows: **match dissolve, 6 frames** |
| 2 | 0:02–0:04 | 4 | **Field.** Top-down aerial over cotton rows at the same angle as the twill. Irrigation channels glint; the camera dives to one open boll | Cotton is 68% of the water (Netanya) | Generated, no identifiable place | The boll's white fibre fills the frame: **white dissolve** into thread |
| 3 | 0:04–0:06 | 4 | **Seam road.** Skimming a gold double topstitch like lane lines toward a giant descending needle. Soft-focus fingertips guide the cloth | A hand at every pocket (Megan) | Generated, hands only, no face | The needle strikes down: **hard cut on the beat** to a beam striking down |
| 4 | 0:06–0:08 | 4 | **Laser.** A beam sweeps toward us across the knee, fading the indigo behind it; dust and smoke rise past the lens. The ground thins, and we fall into the tear | The rip is made by a worker; lungs (Netanya) | Generated; a masked worker behind glass, face covered | **Fall-through**, in camera |
| 5 | 0:08–0:09 | 2 | **Through the rip.** Inside our pair's knee, white weft threads hang like rope bridges; we fly through. A copper rivet glints ahead | Our pair, the special version | Generated, from M0 and the knee close-up | The rivet's glint flares: **white flash** |
| 6 | 0:09–0:11 | 4 | **Rivet → culture.** Four flash cuts, one per beat: 1873 patent drawing → 1985 "Launderette" → Steve Jobs in his 501s → Rosé × Levi's 2026 | The idea travels; the ads (Ian) | **Real images only**, slow push, grain matched | The last flash fades to pale blue |
| 7 | 0:11–0:13 | 4 | **Hem → beach.** Insect's-eye view along the frayed hem: tangled threads like nets on a shoreline. The camera rises like a drone; **match dissolve** into the real Jamestown beach photo | Where the pair goes (Yewon) | Generated, then the **real** Vogue Business photo (Bella Webb) | Slow push, then a **luma dissolve** |
| 8 | 0:13–0:15 | 4 | **The whole.** The camera rises out and up until the whole ripped pair lies on grey paper, landing exactly on our studio master's framing. Music ends; cut to black | The whole pair (Hanson); slide 2 opens on the same image | Generated, end frame = M0 | Cut to slide 2 |

Real people (Jobs, Rosé, the 1985 actor) and the real place (Jamestown) appear **only in real photographs**, moved with a gentle push-in, never animated or altered by AI. The workers are anonymous, with no faces. The film is disclosed on the credits slide, and every real image is credited there.

## 3. The look (applies to every generated shot)

> Photoreal live-action macro cinematography at insect height, as if shot on a probe macro lens (24 mm, f/14) gliding a few millimetres above the surface; 24 fps with natural motion blur; shallow depth of field with soft bokeh in the distance. Physically accurate denim: 3×1 right-hand twill, indigo warp, white weft showing at abrasions, cotton fibres standing up like grass and catching light. Soft key light from the top-left, cool fill, deep indigo shadows, warm copper highlights. No text, no logos, no faces, no CGI sheen, no lens flare unless a light source motivates it.

**References passed to every shot:**
- `H1-map.png` (the classic 501);
- `M0.png` (our pair);
- the LVC 1954 back and front product photos (twill, stitching, patch);
- the knee, rivet and hem close-ups (C3, C5, C9);
- the paper swatch.

**Grade, applied in the edit:** one curve for all shots (indigo shadows, copper mids), matched grain, and a 2% vignette.

## 4. Shot prompts (start frame → motion)

Each shot has two steps:
1. A **start frame**: a 4K still from Higgsfield GPT Image 2.6, using the references.
2. A **video**: Seedance 2.5, 5 s at 1080p from that start frame, plus an **end frame** where the transition must land exactly.

The edit then trims and speed-ramps each video to its 2 seconds.

**1 · Landing**
- *Start frame:* Insect's-eye view standing on the front thigh of a new, unwashed dark-indigo Levi's 501 laid flat on grey paper. The 3×1 twill runs diagonally, bottom-left to top-right, like rows of low dark-blue hills receding to a horizon. Single cotton fibres stand up like grass, backlit. On the far horizon the waistband rises like a ridge, with one copper rivet catching the light like a distant sunrise. Low morning side-light from the top-left, long soft shadows in each twill valley.
- *Motion:* The camera glides forward a few millimetres above the ridges, ant-height and walking pace, then slowly tilts up toward the rivet on the horizon. Fibres sway slightly. One continuous take.
- *End frame:* top-down on the twill, with the diagonals at exactly the angle of shot 2's rows.

**2 · Field**
- *Start frame:* Top-down aerial at 90° over an irrigated cotton field at dawn. Straight rows run diagonally, bottom-left to top-right, at the same angle as the twill in shot 1. Dark soil, green plants, open white bolls, and thin irrigation channels glinting silver between the rows. No buildings, no people, no machinery, no identifiable place.
- *Motion:* A slow drone descent toward one row. The bolls grow until a single open boll fills the right third of the frame; its white fibres flood the frame.

**3 · Seam road**
- *Start frame:* Insect's-eye view on dark indigo denim, looking down a double row of gold-orange topstitching that runs to the horizon like lane markings on a road through a canyon formed by a felled seam. Out of focus ahead, the chrome presser foot and a descending sewing-machine needle loom like a giant structure. At the frame edge, the soft-focus fingertips of a worker's hand press the cloth: no face, no jewellery, no nail polish.
- *Motion:* A fast skim along the stitch lane toward the needle. The needle plunges in rhythm (two strikes on the beat), and the cloth slides under the presser foot. Final frame: the needle tip strikes downward at the centre of the frame.

**4 · Laser**
- *Start frame:* Insect's-eye view on the knee of a dark-indigo jean under a laser finishing machine in a dim factory. A thin, intense beam point traces across the twill, leaving pale whisker lines; fine smoke curls up, lit by the glow. Out of focus behind glass: a worker in a hood and respirator, face fully covered. Deep blue darkness with an orange-white glow at the beam.
- *Motion:* The beam sweeps toward the camera, fading the indigo to pale blue behind it. Dust rises past the lens. The cloth under the camera thins, white weft threads snap open, and the camera drops into the tear.

**5 · Through the rip**
- *Start frame:* Inside the torn knee of a bleached light-blue 501 ("Teach Me Destructed", matched to M0 and C3). White weft threads hang across the hole like rope bridges and vines, blue warp ends fray like fringes, and grey paper lies far below. Bright soft backlight comes through the threads.
- *Motion:* The camera flies forward through the hanging threads, which brush past the lens. A copper rivet glints ahead as the camera emerges.

**6 · Rivet**
- *Start frame:* A low, insect-eye angle on the copper rivet at the corner of the front pocket of the faded pair. The rivet stands like a domed copper monument, with no legible lettering; warm light catches its rim, and the denim landscape surrounds it.
- *Motion:* The camera arcs a quarter turn around the rivet. A specular glint travels across the dome and blooms to white, which becomes the edit's flash.
- *Then the real images, 0.45 s each:*
  - US Patent 139,121 drawing (1873, public domain);
  - "Launderette" (BBH, 1985), the still we already have;
  - Steve Jobs in Levi's 501s: a CC-licensed photo, or Levi's own archive image, credited;
  - Rosé × Levi's 2026 (Levi Strauss & Co.), the still we already have.

**7 · Hem → beach**
- *Start frame:* An insect's-eye view along the frayed hem of the bleached pair. Loose white and blue threads lie tangled like washed-up nets along a shoreline, the folded hem stands like a sea wall, and the grey paper beyond reads like a pale sea.
- *Motion:* The camera rises and drifts along the hem like a drone over a coast.
- *Then* a match dissolve into the real Jamestown beach photo (Vogue Business, Bella Webb), with a slow push-in.

**8 · The whole**
- *Start frame:* close above the frayed hem. *End frame:* the exact M0 studio frame (16:9).
- *Motion:* The camera rises straight up and out, revealing the whole ripped pair flat on grey paper, centred, and settles into the end frame.

## 5. Music (ElevenLabs Music v2.5, instrumental, 15 s, 120 BPM)

> Modern cinematic, minimal, confident. 0–2 s: low warm synth drone with soft airy noise (we are tiny). 2–4 s: a heartbeat kick on every beat. 4–6 s: tight mechanical 16th-note percussion like a sewing machine. 6–8 s: tension, a filtered riser and a distorted bass swell. 8–9 s: a half-bar of near-silence. 9–11 s: four punchy hits exactly on the beat, with a bright brass-synth stab, swagger. 11–13 s: the groove falls away into a sustained low string chord, wistful. 13–15 s: one resonant piano note and a soft final hit that rings out.

- **Generation:** four variations; I pick the best and align the cuts to its detected beats.
- **Licensing:** original music, so there's nothing to license and nothing copied (no "Launderette" song).

## 5b. Sound design: every sound tells the eye where to look

**Grid:** 120 BPM at 24 fps = **12 frames per beat**. Every cut, flash and hit sits on that grid.

**Three layers:**
1. **Music bed:** the ElevenLabs cue above.
2. **Foley:** each Seedance clip's own synced audio (needle strikes, laser hiss, snapping threads), prompted per shot.
3. **Designed sounds**, made in code so they land on the exact frame: whooshes on camera moves, sub-hits on hard cuts, camera-flash pops on the culture beat, a reverse swell into the last note.

**Mix:** the music ducks about 6 dB under each Foley hit. Loudness is −16 LUFS with a −1 dB true peak. The last note rings out over 0.5 s of silence, and Bob speaks into that silence.

| # | Frames | Eye goes to | Music | Foley (from the clip) | Designed sound |
| --- | --- | --- | --- | --- | --- |
| 1 | 0–48 | Fibres like grass, then the rivet "sunrise" | Low warm drone; heartbeat kick enters at frame 24 | Air moving through fibres, tiny and close | A high glass shimmer exactly when the rivet catches the light (frame 40) |
| 2 | 48–96 | The water glinting in the channels, then one boll | Kick on every beat | Open-field breeze, a trickle of water as the channel glints | Soft rising air into the white-out (frames 84–96) |
| 3 | 96–144 | The needle and the fingertips | Tight 16th-note ticks | Machine motor hum; two needle thunks on beats (frames 108, 132) | — |
| 4 | 144–192 | The beam point, the fading trail, the tear | Riser and bass swell | Laser hiss tracking the beam, crackle, three thread snaps as the tear opens (frames 176, 182, 188) | A sub-hit on the hard cut (frame 144) |
| 5 | 192–216 | Through the hole, toward the glint | Near-silence (half a bar) | Cloth brushing past the lens | A breath-like whoosh |
| 6 | 216–264 | Each image, one per beat | Four hits plus a brass stab | A metallic "ting" on the rivet glint (frame 216) | A camera-flash pop on each image (frames 228, 240, 252; the patent gets a paper thump) |
| 7 | 264–312 | The tangled cloth on the sand | Groove drops; sustained low strings | Waves and wind (designed: the photo is silent) | A long wash under the dissolve |
| 8 | 312–360 | Our ripped pair, whole | One resonant piano note on frame 336, then ring-out | — | A rising whoosh up to frame 336, then silence |

**Projector:** the laptop audio must go to the room speakers. This is added to the rehearsal checklist.

## 6. Pipeline, QA, cost and time

1. **Start frames.** 8 stills at 4K. I check each at 100% against the references (twill direction, stitch colour, rivet shape, our pair's rips) and retake any that fail.
2. **Video.** 8 clips, 5 s each at 1080p, with start frames (and end frames where the transition needs them). I check every frame for warping, extra needles, faces or text.
3. **Real images.** Collect them with licences and credits: the patent (public domain); Jobs (CC, or Levi's archive); Rosé, Launderette and Jamestown (already credited).
4. **Edit,** in code with ffmpeg (`tools/film/edit.py`), so it is reproducible:
   - trims and speed ramps;
   - match dissolves, white flashes and a luma dissolve;
   - cuts on detected beats;
   - one grade and grain across all shots;
   - output: 1080p H.264 and AAC.
5. **Deck.** It goes into slide 1 with sound and autoplay. The poster frame is shot 1's first frame. A credit line goes on the credits slide.
6. **Cost, Higgsfield credits** (balance 2,763):

   | Item | Credits |
   | --- | --- |
   | Stills (8 × 12) | about 100 |
   | Clips (8 × 80) | about 640 |
   | Retake buffer (50%) | about 370 |
   | Music | about 15 |
   | **Total** | **about 1,100** |

7. **Time:** about 3 hours tonight. Stills first (I'll show you the 8 frames before animating), then clips, then the edit.

## 7. Done alongside the film

- **Apple sans:** switch the deck to direction B (Inter: heavy, tightly tracked headlines; one family) and rebuild.
- **Bibliography URLs:** fill every missing URL (POPBEE, Accra Metropolitan Assembly, ILO technical brief, GNA/B&FT, Mottaleb & Sonobe, Suneja et al., Brooks).
- **Checks:** a full-deck pass at 100% after the type change (overflow, wraps, collisions); timing re-run (the film adds 7 s); the projector audio cue added to the rehearsal sheet.
- **Delivery:** the Drive connector can't take files over about 3 MB, so the film and the PPTX are pushed to the branch (drag them into Drive from there).
