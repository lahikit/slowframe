# 05. Long form from still plates

A 60 minute video built from still images is not a slideshow if you do three things: the plates are good enough to look at for a minute, the motion never stops and never hurries, and the sound carries the time.

This doc is about the picture. Sound is `07-audio-bed.md`.

## What a plate is

A plate is a final quality still, baked before rendering: colour corrected, cleaned, upscaled to at least 1.5 times the output size, with nothing in it you would have to explain. It is not a draft image and it is not a frame grab. You should be able to print it.

Bake checklist for each plate:

- [ ] Resolution at least 1.5x output in each dimension (for 1080p output, 2880x1620 or better).
- [ ] No text, no logos, no watermark, no signature, no UI.
- [ ] No accidental symmetry that draws the eye (a centred horizon, a perfectly centred subject) unless you want the eye there.
- [ ] Light direction consistent with the other plates in the chapter.
- [ ] Nothing at the extreme edges that a camera move would reveal as a cut off object.
- [ ] Gradients smooth: if you can see bands in the sky, add a small amount of grain now, not later.
- [ ] Checked at 100% on a phone screen, not only on a monitor.

## How many plates

| Runtime | Plates | Holds per plate |
|---------|--------|-----------------|
| 30 min | 12 to 20 | 90 to 150s |
| 60 min | 20 to 30 | 120 to 180s |
| 90 min | 28 to 40 | 135 to 190s |

More plates than this and the piece feels restless. Fewer and the viewer starts recognising the image, which is fine at 2 minutes and fatal at 40.

If you must reuse a plate, reuse it in a different chapter with a different move and a different crop, not 20 minutes later with the same push. A viewer will not remember the image. They will remember the feeling of having seen it.

## The motion plan

Every plate gets a move, written down before rendering. The move has to survive being watched for two minutes.

| Runtime of hold | Total size change | Notes |
|-----------------|-------------------|-------|
| 30 to 60s | 4 to 7% | Barely perceptible. That is correct |
| 60 to 120s | 6 to 10% | The standard for sleep content |
| 120s and up | 8 to 12%, split into two moves | One move for 3 minutes runs out of image |

Rules for long holds:

1. **Never stop dead and never arrive early.** If the push finishes at 80% of the hold, the last 20% is a frozen image. End the move at the last frame.
2. **Change the axis between plates.** Push, then drift, then push from a different corner. Three pushes in a row is a pattern the eye finds.
3. **Add one slow overlay change per chapter.** A light shift, a slow drift of fog, a vignette that deepens. Over 10 minutes, the eye wants one event that is not a cut.
4. **Keep the move below the threshold of "why is the camera moving".** If you can name the move while watching, it is too fast.

## Grain, vignette, and the things that hide a cheap render

- **Grain.** A very light, static grain over the whole render does two jobs: it hides banding in large gradients, and it gives the encoder something to spend bits on so flat areas do not smear. Keep it still; moving grain is noise, not texture.
- **Vignette.** A gentle darkening at the corners pulls the eye to the middle and makes the frame feel lit rather than printed. Keep it gentle: at 30% strength it reads as a lens, at 70% as a mistake.
- **No sharpening.** Sharpening a slow move creates crawling edges on the parts that move. If the plate is soft, fix the plate.
- **No frame interpolation.** You are not increasing the frame rate of real motion, you are moving a still. Interpolation only adds artifacts.

## Frame rate and file size

For slow stills, 15 to 24 fps is enough. Nothing in the frame moves fast enough to need more, and lower rates shrink the file and the render time.

| Output | fps | 60 min at crf 23, 1080p | Note |
|--------|-----|-------------------------|------|
| 1080p | 15 | roughly 0.8 to 1.5 GB | Good for long quiet video |
| 1080p | 24 | roughly 1.2 to 2.2 GB | Use if overlays move at 24 |
| 1080p | 30 | roughly 1.5 to 2.8 GB | Only if you need 30 for a reason |

Use `-preset veryfast` or `medium` for long renders, `-tune stillimage` where it helps, and `-pix_fmt yuv420p` always. Put `-movflags +faststart` on the final file, not on the intermediates.

Check the real numbers with `ffprobe` after the first ten minute segment. Extrapolate before you commit to a 90 minute render that will not fit on the disk.

## Render in segments, not in one go

Render 10 to 15 minute segments, then join them with stream copy:

```
# per segment
ffmpeg -y -i plate_03.png -vf "..." -t 900 -r 15 -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p seg_03.mp4

# join
printf "file 'seg_01.mp4'\nfile 'seg_02.mp4'\n" > list.txt
ffmpeg -y -f concat -safe 0 -i list.txt -c copy -movflags +faststart final.mp4
```

Why: one bad segment costs three minutes, not ninety. You can watch a segment while the next renders. And a crash at minute 80 does not take the whole night.

Verify after joining, always:

```
ffprobe -v error -show_entries format=duration -of csv=p=0 final.mp4
```

The total must equal the sum of the segments within a frame or two. If it is short, a segment was cut off, and the missing part is usually at a boundary where a keyframe did not land. Re-render that segment at the same settings rather than trying to patch it.

## Audio and picture must be independent

Build the audio as one file first, check its loudness and its length, then attach it to the finished picture. Do not render picture and audio together in segments: a 30 millisecond drift per segment becomes a second and a half of lip sync error by the end, and there is nothing to sync to.

## Metadata that people look for on long video

- **Chapters.** One per chapter boundary, with the timestamp of the first frame of the chapter. They are the cheapest way to make an hour feel navigable.
- **Description.** First two lines say what it is and how long. Then chapters. Then credits.
- **Disclosure.** If any image or voice is generated, say so in the description and set the platform's synthetic media flag where one exists. This is not optional and it is not a penalty; it is the thing that keeps the channel alive.
- **Thumbnail.** Made from a plate, not a frame grab. Add no more than four words.

## The check nobody wants to do

Watch the finished file, at speed, from start to end, on the device the audience uses. Not a sample. Not the segments. The file, joined, with audio. Long renders fail at boundaries, at the last frame, and in the one segment you rendered before you fixed a setting. That is the twenty minutes that decides whether the upload is a video or an incident.
