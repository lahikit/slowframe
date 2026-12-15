# QC for long form

Everything in `qc-before-publish.md` applies. These are the checks that only matter when the file is over twenty minutes, built from segments and still plates.

## Build integrity

- [ ] Every segment exists and is the expected length. `for f in seg_*.mp4; do ffprobe -v error -show_entries format=duration -of csv=p=0 "$f"; done`
- [ ] Sum of segments equals the final duration within one frame.
- [ ] The join list is in numeric order, not alphabetical (`seg_10` sorts before `seg_2` in a plain glob).
- [ ] Every segment was rendered with identical settings: same size, fps, pixel format, crf, preset. One segment at different settings is the usual cause of a join that will not stream copy.
- [ ] No segment has a black tail from a `-t` that landed between frames.

## Boundaries

- [ ] Watch 20 seconds either side of every join, at full speed. This is where long renders fail.
- [ ] No audio pop at a boundary.
- [ ] No visible change in brightness, grain, or colour across a boundary.
- [ ] No repeated or dropped second at a boundary.

## The plates

- [ ] No plate appears twice within 15 minutes.
- [ ] Every hold has a move that ends at the last frame, not before.
- [ ] No move reveals the edge of the plate, a painted sky that ends, or a floor that stops.
- [ ] No plate has banding in a large gradient. If it does, add grain and re-render that segment.
- [ ] Light direction is consistent within a chapter. A chapter that flips its key light halfway reads as two chapters.

## Loudness across the whole file

- [ ] Integrated loudness at the target, measured on the final joined file.
- [ ] Loudness graph checked end to end. No swell after minute two in calm or sleep content.
- [ ] No section more than 3 LU above the rest.
- [ ] Ambience bed continuous. No audible gap between chapters.
- [ ] Loop seams checked at a chapter boundary where the bed repeats.
- [ ] Fade out present, 10 to 20 seconds.

## Playback reality

- [ ] Played from the published file, not the local one, for at least the first two minutes and the last two minutes.
- [ ] Sought to the middle and confirmed audio and picture stay together.
- [ ] Chapters appear and point at the right frames.
- [ ] File size is what the account can hold, and the account has room for the next one.
- [ ] Thumbnail renders correctly at small size, in both light and dark interface themes.

## Scheduling

- [ ] Only one version of this video is scheduled. Superseded uploads are deleted, not left private on the same slot.
- [ ] The slot time is correct in the platform's timezone, not yours. Write both down before saving.
- [ ] A check exists after the slot: published, correct duration, correct resolution, correct title.
- [ ] Source files are kept until that check passes, then removed.
