# 04. Choosing a visual style

Style is not decoration. It decides how expensive the video looks, how long it takes to make, and how often a frame comes out wrong. Pick it once, write it down, and do not drift.

## The four questions

1. **What does the video have to prove?** A texture, a shape, a process, a feeling. If it must prove a material, a photo real or painted style with visible surface wins. If it must explain a mechanism, a flat or diagrammatic style wins.
2. **How many distinct frames do you need?** Thirty frames of one character in a realistic style will break. Thirty frames of the same character in a low poly or paper cut style will hold, because the style forgives small differences.
3. **How long is it?** A 45 second piece can carry a detailed, high contrast style. An hour long piece cannot: detail becomes noise, and contrast becomes glare over 60 minutes.
4. **Who watches it, and where?** Small screen, muted, one hand, two seconds of patience. That argues for one subject, strong silhouette, big shapes, and no fine texture that disappears at phone size.

## Styles, honestly rated

Cost means render and revision time. Consistency risk means how often a frame comes back unusable when you need the same subject again.

| Style | Cost | Consistency risk | Best for | Weak at |
|-------|------|------------------|----------|---------|
| Low poly 3D | Low to medium | Low | Explaining a shape, stylised product, anything that must feel constructed | Fine detail, faces, text |
| Clay or dough | Low to medium | Low to medium | Warm, handmade, gentle stories | Sharp edges, machinery |
| Paper diorama or cut out | Low | Medium | Layered scenes, night scenes, anything with depth made of flat layers | Realistic motion, camera orbits |
| Flat vector | Very low | Very low | Diagrams, steps, numbers, abstract concepts | Feeling, texture, realism |
| Watercolour | Medium | High | Mood, nature, calm | Anything that must be consistent across 20 frames |
| Ink and wash | Medium | High | Drama, night, history | Colour led products, clean product shots |
| Cinematic photo real | High | High | Products, textures, faces | Cost per frame, and the uncanny valley on faces |
| Painterly matte | Medium | Medium | Wide environments, long holds, sleep content | Close ups of people |
| Isometric diorama | Low to medium | Low | Systems, rooms, "a day in the life" | Emotion, motion |
| Soft gouache | Low to medium | Medium | Sleep, children, quiet narration | Strong contrast, small screens |

A style that is cheap and consistent is worth more than a style that is beautiful and unreliable. You will render more frames than you planned, every time.

## Write a style sheet before generating

One short block of text, reused in every prompt. Five lines:

```
palette:      three colours plus one accent, described by name and value
light:        direction, hardness, time of day, one shadow rule
material:     what surfaces are made of, what they never are
lens:         focal length feel, depth of field, how much background is soft
edges:        sharp, rounded, torn, brushy, and how much outline
```

Example, generic:

```
palette:      warm sand, deep teal, off white, with a rust accent
light:        single soft source from upper left, short soft shadows, late afternoon
material:     matte painted wood and unglazed ceramic, never glossy plastic
lens:         50mm feel, shallow depth of field, background softly out of focus
edges:        slightly rounded, thin dark outline on foreground objects only
```

Paste the style sheet into every image prompt. When a frame comes back off style, the sheet is what tells you which line to tighten.

## Consistency levers, in order of strength

1. **A reference image.** Same character, same object, same room, supplied as an input. Strongest lever by far.
2. **A locked seed**, if the tool supports it. Keeps the noise pattern, which keeps small details in place.
3. **An identical prompt skeleton.** Only the shot specific words change, in the same positions, with the same style sheet.
4. **One generation session.** Styles drift across days and across model versions. Generate a batch, keep the batch.
5. **A simple subject.** Fewer elements means fewer things that can differ.

If a character must appear in 12 shots, make a character sheet first: front, three quarter, side, plus one expression. Then reference it. Without it, you will spend the batch chasing a face.

## Matching style to format

**Short vertical product animation.** High contrast, one hero object, clean background that is not pure white (white objects on white panels vanish, and the fix is a dark or mid grey panel, not a bigger render). Style should be consistent with the product's own photography, so the product does not look pasted in.

**Long sleep video.** Low contrast, muted palette, no hard black, no bright highlights, no sharp edges, no faces in strong emotion. Movement is slow and continuous. Texture is soft, and a light grain over everything keeps large flat areas from banding on cheap screens. Detail that invites the eye to explore is good; detail that makes the eye work is bad.

**Explainer or steps.** Flat or isometric, one idea per frame, big numbers, generous space. Text belongs in the edit, not in the image: generated text is where videos go to look broken.

## Testing a style in fifteen minutes

Before committing to a style for a 30 frame piece, render three frames: one wide, one close, one with the subject in a second pose. Look at them at phone size, side by side, at 100% zoom on a phone, not on a monitor.

- If the close up is mush, the style is too fine for the format.
- If the wide is empty, the style needs bigger shapes.
- If the second pose changed the subject, the style is too complex to hold, or you need a reference image.

Three frames is a cheap way to avoid thirty bad ones.
