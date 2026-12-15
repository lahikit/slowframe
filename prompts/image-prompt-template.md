# The image prompt skeleton

One skeleton, reused for every frame in a piece. The style block never changes; only the shot block does. That is what keeps twelve images looking like twelve shots of the same world.

## The skeleton

```
{shot}: {subject} {action}, {environment}. {camera}. {lighting}.
Style: {style sheet}. {medium and finish}. {palette}.
{framing for aspect ratio}. No text, no logo, no watermark, no signature.
```

Order matters more than you would expect. Put the thing that must be true first. Models weight the beginning of a prompt, so subject and action go first, style second, technical last.

## Variables

| Variable | What goes in it | Example | Notes |
|----------|-----------------|---------|-------|
| `shot` | The size and angle, in plain words | "close up, low angle" | Use the same vocabulary every time. See `../docs/02-angles-and-camera-moves.md` |
| `subject` | One subject, described by shape and material | "a tall matte ceramic bottle" | Not a brand, not a label |
| `action` | What is happening, in one verb | "standing on a wet stone ledge" | One action. Two actions produce a compromise |
| `environment` | Where, with one or two details | "a dark bathroom, tiled wall, morning" | Detail here is where cheap backgrounds come from |
| `camera` | Lens and depth of field feel | "50mm, shallow depth of field, background softly blurred" | Do not name real gear you cannot verify |
| `lighting` | Direction, hardness, colour | "single soft source from upper left, warm, short soft shadows" | The strongest single lever on how expensive a frame looks |
| `style sheet` | The five line style block | see `style-prompts.md` | Identical across the batch |
| `medium and finish` | What it is made of | "matte painted, visible brush texture, no gloss" | Prevents accidental plastic |
| `palette` | Three colours plus an accent | "warm sand, deep teal, off white, rust accent" | Fewer colours read as designed |
| `framing for aspect ratio` | How the frame is composed | "vertical 9:16 composition, subject centred, clear space in the lower third" | Say it even when the tool takes an aspect flag |

## Two filled examples, generic

Product spot, close up:

```
close up, low angle: a tall matte ceramic bottle with a ribbed cap standing on a dark
slate ledge, a thin line of condensation on the lower third. 50mm, shallow depth of field,
background softly blurred. Single soft source from upper left, cool morning light, short
soft shadows. Style: matte painted, visible brush texture, no gloss; palette warm sand,
deep teal, off white with a rust accent. Vertical 9:16 composition, subject centred,
clear space in the lower third. No text, no logo, no watermark, no signature.
```

Long form plate, wide:

```
wide shot, eye level: a desert valley at first light, red dune ridges fading into low fog,
one dead tree at the left third. 35mm feel, deep focus, atmospheric haze. Very soft
directional light from the right, no hard shadow, low contrast. Style: soft gouache,
visible paper grain, muted palette of rust, ash grey and pale gold. Vertical 9:16
composition, horizon on the lower third, empty sky for a slow push. No text, no logo,
no watermark, no signature.
```

## Negative prompt

Keep one block and reuse it. Most of the tells in `../docs/06-what-makes-it-look-cheap.md` are avoidable here.

```
text, letters, numbers, watermark, signature, logo, frame border, extra limbs,
extra fingers, deformed hands, two heads, plastic gloss, oversaturated colour,
harsh flash, heavy vignette, sharpening halos, jpeg artifacts, collage, split screen,
split image, collage of multiple views
```

Add to it when a batch shows a specific failure, and keep the addition for the rest of the batch. Remove it when you start a new style, because negations carry across styles differently than you expect.

## Working habits that save batches

1. **Generate the whole shot list in one session.** Style drifts across days and model versions.
2. **Change one variable at a time.** If a frame is wrong, the fix is one line, not a rewrite.
3. **Keep the winners, name them by slot.** `06.png`, `06b.png` for an alternate. Delete the rest before the folder becomes a decision.
4. **Lock a seed when the tool allows it.** A new seed for every frame means a new set of small details for every frame.
5. **Use a reference image for any repeated subject.** Character sheet, product photo, room plate. Text cannot describe a face consistently; a picture can.
6. **Ask for less.** Every extra object is another thing that can come out wrong, and the eye only reads two or three things per frame anyway.

## When the frame is almost right

Fix in this order, because each step costs more than the last:

1. **Change the shot words.** "close up" to "medium close up" solves a surprising number of problems.
2. **Change the light line.** Most "cheap looking" frames are lit flatly or from everywhere.
3. **Change the style sheet line that is failing.** Usually `edges` or `material`.
4. **Add a reference image.**
5. **Regenerate from a different seed.**
6. **Fix it after the fact** in the render, by cropping, by grading, or by not using the shot.

If a frame needs step 6 twice, delete it and change the shot list. A frame that has to be rescued is a frame that does not belong.
