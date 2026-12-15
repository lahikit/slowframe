# Style presets

Ten presets, written as prompt fragments. Each one is a full style block you can paste into the skeleton in `image-prompt-template.md`. Each one names what it is bad at, because that is the part that costs you a batch.

All of them assume: no text, no logo, no watermark. That clause stays in every prompt.

---

## 1. Low poly 3D

```
Style: low poly 3D render, flat shaded triangles, simple geometric forms, no fine texture,
soft ambient occlusion. Palette limited to four colours. Rounded camera-facing edges,
no outline.
```

- **Holds together:** yes, very well. Small differences between frames are absorbed by the geometry.
- **Bad at:** faces, fine detail, any text, anything that must look real.
- **Use for:** explaining a shape or a process, stylised products, playful explainers.
- **Watch:** it can look like a 2010 game if the palette is grey. Give it three strong colours and one accent.

## 2. Clay or dough

```
Style: hand sculpted clay, matte surface with visible fingerprints and tool marks,
soft rounded edges, gentle subsurface warmth, no gloss. Muted palette, one saturated accent.
```

- **Holds together:** well, if the subject is simple.
- **Bad at:** hard edges, machinery, thin structures, precise text.
- **Use for:** warm stories, gentle explanations, anything that should feel made by hand.
- **Watch:** clay invites close ups, and close ups reveal that the fingerprints are not consistent. Keep the camera a little further back.

## 3. Paper diorama

```
Style: layered paper cut out diorama, flat shapes at different depths, visible paper fibre,
clean cut edges, slight drop shadows between layers. Palette of four flat colours.
```

- **Holds together:** very well, and it animates beautifully with lateral moves.
- **Bad at:** realistic motion, orbits, anything seen from two angles.
- **Use for:** night scenes, landscapes, stories told in layers, anything where depth is the point.
- **Watch:** keep the layer count low. Ten layers of paper reads as clutter.

## 4. Flat vector

```
Style: flat vector illustration, solid fills, no gradients, geometric shapes, thin uniform
outline, generous empty space. Palette of three colours plus one accent.
```

- **Holds together:** the best of any style. Almost nothing can drift.
- **Bad at:** feeling, texture, realism, anything that needs to look expensive.
- **Use for:** steps, numbers, diagrams, concepts, anything where clarity beats beauty.
- **Watch:** it needs excellent composition to not look like a slide. Big shapes, strong asymmetry, lots of space.

## 5. Watercolour

```
Style: watercolour on cold press paper, wet on wet washes, visible paper grain, soft bleeding
edges, no hard outline. Palette of three diluted colours plus one stronger accent.
```

- **Holds together:** poorly across many frames.
- **Bad at:** consistency. Two frames of the same scene will look like two paintings by two people.
- **Use for:** single hero frames, title cards, mood, nature.
- **Watch:** if you need 12 frames, either accept the drift as part of the style, or use it only for establishing shots and cut to a more stable style for detail.

## 6. Ink and wash

```
Style: ink line drawing with grey wash, confident varied line weight, visible brush stroke,
paper texture, minimal colour, one accent wash.
```

- **Holds together:** medium, if the subject is simple and the line weight is specified.
- **Bad at:** colour led products, clean surfaces, anything that must look modern.
- **Use for:** drama, night, history, stories with a narrator's voice.
- **Watch:** ink lines crawl when a camera moves over them. Oversample the source before any push.

## 7. Cinematic photo real

```
Style: photorealistic, natural light, shallow depth of field, subtle film grain,
muted colour grade, no gloss on skin. 50mm feel.
```

- **Holds together:** poorly for faces and products, well for environments.
- **Bad at:** faces across frames, product labels, hands, anything that needs to be exactly the same twice.
- **Use for:** hero product shots with a real product photo, environments, textures, backgrounds.
- **Watch:** the uncanny valley is wide at close up. If a face is the subject, use a reference image or a style that abstracts.

## 8. Painterly matte

```
Style: digital matte painting, soft brushwork, atmospheric perspective, low contrast,
no sharp detail in the distance, subtle canvas texture. Muted palette.
```

- **Holds together:** well for environments, and it holds a long hold without inviting scrutiny.
- **Bad at:** close ups of people, small detail, anything that must read at phone size.
- **Use for:** long form plates, wide landscapes, sleep content, chapter openers.
- **Watch:** it can look flat on a phone. Add one strong silhouette and one bright value so the frame has structure at small size.

## 9. Isometric diorama

```
Style: isometric 3D diorama, 30 degree projection, miniature scale, simple materials,
soft shadows, no perspective distortion. Palette of four colours.
```

- **Holds together:** well.
- **Bad at:** emotion, motion, anything that needs a horizon.
- **Use for:** systems, rooms, "a day in the life", process explanation, anything that benefits from being seen whole.
- **Watch:** it is a genre with a strong visual cliche. Vary the lighting and the palette or it will look like every other isometric explainer.

## 10. Soft gouache (the sleep preset)

```
Style: soft gouache illustration, low contrast, muted palette of three colours, no hard
black, no bright highlight, gentle gradient skies, visible paper grain, soft rounded edges,
no sharp detail in the background.
```

- **Holds together:** medium to good, especially for landscapes and interiors.
- **Bad at:** anything that needs to look exciting, faces in strong expression, small text.
- **Use for:** sleep and calm long form, children's stories, quiet narration.
- **Watch:** low contrast plus a phone screen can equal a grey rectangle. Keep one dark shape and one light shape in every frame so the composition survives a dim screen.

---

## Mixing styles

Do not mix styles inside a sequence unless the cut is the point. Two styles in one 45 second piece reads as two videos spliced together, even when both are good.

The one exception that works: one stable style for everything the viewer must read, and a second, looser style for a single dream or memory beat, entered and left by a dissolve.

## Writing your own preset

Five lines, in this order: what it is made of, what the light does, what the palette is, what the edges do, and what it must never look like. The last line is the one people skip and the one that saves the batch.

```
Style: {material and technique}. {light behaviour}. Palette {three colours plus accent}.
Edges {sharp, rounded, torn, brushy}. Never {the specific failure you keep getting}.
```
