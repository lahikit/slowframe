# 01. From script to shot list

The shot list is the cheapest place to be wrong. It costs a text file. Every later stage, image generation, rendering, editing, is more expensive per mistake, and the last stage, a viewer noticing, is the most expensive of all.

Do not open an image tool until the list is frozen.

## The list is a table, and the table has fixed columns

| # | in | out | dur | narration | what the viewer must see | size | camera | subject motion | on screen text | asset | risk |
|---|----|-----|-----|-----------|--------------------------|------|--------|----------------|----------------|-------|------|

Fill it left to right. If you cannot fill a column, that is the problem to solve, not a detail to leave for later.

A real row for a 45 second vertical product spot, generic example:

| 6 | 0:11.5 | 0:15.0 | 3.5 | "It takes ninety seconds." | the tool in a hand, motion visible | close up | slow push 4% | hand turns the tool once | none | plate 06 | hand may look wrong at this angle |

The `risk` column is not pessimism. It is the list of frames you will have to check before you believe the render.

## Step 1. Break the script into beats

Read the narration out loud and mark where you breathe. Each breath group is a beat. A 45 second spot usually has 8 to 14 beats. An hour long sleep piece has 300 or more, but they group into chapters of 10 to 15 minutes.

Write the beats down as the viewer would experience them, not as sentences. "It is expensive" and "it breaks after a month" are two beats even if they share a sentence.

## Step 2. For each beat, ask what must be seen

Not what could be seen. What must be. The test: if the viewer looked away and looked back, would they still know what the narration says? If the answer is yes for every beat, the visuals are decoration and the video will feel like a slideshow.

There are only four things a shot can deliver:

1. **Context.** Where we are, what the world looks like.
2. **Detail.** The thing the narration just named, close enough to see.
3. **Change.** Something moves, opens, breaks, fills, empties.
4. **Feeling.** A face, a pause, a held frame that lets the last line land.

Every beat gets one of these. Two beats in a row that both deliver "context" is a place the viewer will drift.

## Step 3. Pick a size per beat, not per shot

Sizes are in `02-angles-and-camera-moves.md`. The rule for the list is simpler: alternate between wide enough to explain and close enough to prove. A sequence of six medium shots is the most common reason a short feels flat.

A working pattern for a 45 second spot:

```
wide (context) -> medium (action) -> close (detail) -> wide (new context)
```

and repeat with escalation: the last close up is closer than the first.

## Step 4. Assign duration from the content, not the music

Duration is covered in `03-cut-rhythm.md`. Two rules to apply here:

- A shot that carries a new idea needs at least 1.5 seconds for the eye to land, and 2.5 seconds if the frame is busy.
- A shot that repeats an idea already made can be 0.8 seconds, and that speed is what makes the next shot feel like an arrival.

Total duration of the list should match the audio within one or two seconds. If it does not, the list is wrong, not the audio.

## Step 5. Name the asset, then generate it

Each row points at one image, or at one short clip if you have motion. Name the file in the list (`06`, `06b` for an alternate of the same beat). Then generate only those images, in list order, with the prompt skeleton in `prompts/image-prompt-template.md`.

Two habits that save hours:

- **Generate the whole list before you render anything.** Images made one at a time, right before rendering, drift in style and light. A batch made from one prompt skeleton in one sitting holds together.
- **Keep one reusable asset per repeated subject.** A character sheet, a product cutout on transparent or flat background, a room plate. Regenerating a subject from scratch for each shot is how faces change between cuts.

## Step 6. Read the list back against the audio

Play the voice track and read the list out loud, row by row, saying "cut" at each boundary. You will hear two problems immediately: shots that are too short for their line, and lines with no visual that actually answers them.

Fix the list here. This pass takes four minutes and saves a re-render.

## Long form is a different list

An hour long piece is not 900 short shots. It is 6 to 10 chapters, each with 3 to 6 plates, and each plate holds for 40 to 120 seconds. The columns change:

| # | chapter | plate | holds from | holds to | narration block | camera | change at | notes |

The `change at` column is the one that matters. A plate that holds for 90 seconds needs one planned change, a slow push that reaches its end, a light shift, a fade of a foreground element, so the viewer has a sense of progress without a cut. Without it, the plate reads as a frozen image within 20 seconds.

See `05-long-form-plates.md` for how those plates are made.

## The list is a contract

When you hand a shot list to someone else, or to yourself in three days, it should answer: what plays, in what order, for how long, over which line, from what angle, with what moving. If any of those is missing, the list is a wish, not a plan.

## Checklist before you generate

- [ ] Every narration beat has at least one row.
- [ ] No two adjacent rows have the same size and the same camera.
- [ ] At least one row is a change, not a look.
- [ ] Every row has an asset name and a risk note.
- [ ] Total duration is within two seconds of the audio.
- [ ] You can say out loud what the viewer learns in each row.
