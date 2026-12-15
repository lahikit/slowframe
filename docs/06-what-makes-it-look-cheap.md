# 06. What makes it look cheap

A catalog of the tells, with the fix. Most of these cost nothing to avoid and everything to discover after publishing.

## Text and type

| Tell | Why it reads as cheap | Fix |
|------|-----------------------|-----|
| Garbled text inside a generated image | It is the first thing the eye checks and the last thing a model gets right | Never put text in the image. Set type in the edit, or in a compositor, with a real font |
| Text near the frame edge | Reads as a crop, not a design | Keep type inside a 10% margin on all sides, and out of the bottom 15% on vertical |
| Captions under the platform UI | The viewer sees a strip of someone else's buttons over your line | Design to a safe area, then check on a phone |
| Mixed fonts across shots | Reads as assembled from different projects | Two fonts maximum: one for headlines, one for everything else |
| Text with a drop shadow and an outline and a glow | Each was added to fix a problem the previous one caused | One solution: a solid or gradient scrim behind the type |

## Faces and figures

| Tell | Fix |
|------|-----|
| The same character has a different face in each shot | Character sheet plus reference image. Nothing else works |
| Hands with the wrong number of fingers, or a wrist at the wrong angle | Avoid hands in generated stills. Frame at the wrist, put hands in shadow, or use a style where hands are simple shapes |
| Eyes that do not focus on the same point | In close ups, use a reference face or a style that abstracts eyes |
| Limbs sinking into soft furniture | A known limit of some 3D pipelines. Choose poses that stand, sit on hard surfaces, or frame above the seat |
| A figure that is the wrong size against a door, a chair, a table | Put a known object in frame for scale, or avoid full body shots in interiors |

## Products

| Tell | Fix |
|------|-----|
| A white product on a white panel, nearly invisible | Dark or mid grey panel with a thin border. Enlarge the product inside the panel. Do not recolour the product |
| A label that reads wrong | Use the real photograph of the product, or no label at all. Never generate a label and hope |
| Product photos with different lighting in one sequence | One lighting setup per sequence. Re-shoot or re-render the odd one out, do not grade it to match |
| The product floats, or sits at an impossible angle | Ground it: contact shadow, a surface, a reason for it to be there |
| An on-screen price or a badge that is out of date | Prices and claims come from the person paying, in writing, on the day. If you do not have it, do not put it on screen |

## Motion

| Tell | Fix |
|------|-----|
| Zoom that stutters | Oversample the source before the move (`--upscale 3` or 4) |
| Camera and subject both moving | Pick one. Still the other |
| A move that starts and stops abruptly | Ease in and out |
| A push that is so fast it is a zoom | Under 8% size change across the shot |
| A truck that reveals a background edge | Shorter move, or a longer plate |
| Motion blur on a still frame | Do not add it. Nothing moved |
| The same move on every shot | Rotate push, drift, hold. The eye notices patterns before it notices content |

## Image quality

| Tell | Fix |
|------|-----|
| Mushy detail in close ups | Higher resolution source, or avoid close ups in that style |
| Banding in skies and gradients | Light grain over the whole render |
| Crawling edges on the moving parts | No sharpening. Fix the source instead |
| Mixed grain or mixed noise between shots | Apply grain once, at the end, to the whole piece |
| A watermark remnant in the corner | Regenerate, or crop. Never leave it and hope nobody looks |
| Different colour temperature between shots | Grade the batch to one reference, or regenerate the odd one |

## Sound

| Tell | Fix |
|------|-----|
| Music louder than the voice | Duck the music 6 to 10 dB under speech |
| Loudness all over the place between sections | Normalise the finished track to a target, then check true peak |
| Clicks at cut points | 10 ms fades at every audio boundary |
| Room tone that stops dead | Keep a continuous ambience bed under everything |
| A generated voice with no breath | Slower pace, shorter sentences, and pauses you actually leave in |

## Structure

| Tell | Fix |
|------|-----|
| Uniform shot length | Tempo map: fast, steady, slower, stop |
| Three shots of the same size in a row | Alternate wide and close |
| An ending that cuts off mid idea | End on a held shot, let the last line finish |
| A hook that explains before it shows | First frame is the most interesting frame you have |
| A CTA with no reason to act now | One reason, on screen, in the last four seconds |

## The three that are hardest to see in your own work

1. **You are bored of it and cutting it faster.** The viewer has seen it once. Your 12th viewing is not their first.
2. **You love a frame that does not serve the piece.** Keep it in a folder for next time. Cut it from this video.
3. **You fixed a problem by adding something.** A shadow, a glow, a border, a sound effect. Each addition is another thing that can look wrong. Remove the cause instead.

## The cheapest way to find all of this

Put the render on a phone, watch it once at normal speed with sound, then once muted at 2x, then scrub through the contact sheet from `scripts/contact_sheet.py`. Three passes, about five minutes, and the list above will start pointing at your own frames.
