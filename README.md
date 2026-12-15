# Slowframe

An open toolkit for turning still images into slow, watchable motion.

Slowframe is the working method behind two kinds of video that both start from a still image:

1. **Short vertical animation.** 20 to 60 seconds, 9:16, a handful of shots, one idea per shot. Product explainers, problem-and-solution clips, teasers.
2. **Long-form still video.** 30 to 90 minutes, built from a small set of high quality plates that move very slowly while a voice and an ambience bed carry the runtime. Sleep stories, guided calm, ambient pieces.
3. **Assembly and QC.** The part both share: render the shots, join them, then look at the result frame by frame before anyone else sees it.

Everything here comes from small one-person pipelines: a script, a folder of images, ffmpeg, and a checklist. No framework, no cloud renderer, no lock-in. The docs are opinionated because vague advice does not survive contact with a deadline.

## Who this is for

- Someone with a script and no camera, building short videos from generated or photographed stills.
- Someone publishing hour-long quiet video who needs the picture to move without waking the viewer.
- Anyone who has rendered a video, uploaded it, and then noticed a black frame, a cut off caption, or a product label that reads wrong.

You do not need a 3D program or a video editor. You need ffmpeg, Python 3.9 or newer (standard library only), and the patience to check frames.

## What you need

```
python3 --version    # 3.9+
ffmpeg -version      # 6.0+, built with libx264 and libmp3lame
```

Optional: `fc-match` from fontconfig for timestamped contact sheets.

## Quick start

Render one still with a slow push in:

```
python3 scripts/kenburns.py \
  --image plates/01.png --out out/01.mp4 \
  --duration 6 --size 1080x1920 \
  --zoom-from 1.00 --zoom-to 1.08 --pan right
```

Render a whole shot list, with audio and short crossfades:

```
python3 scripts/sequence_to_video.py \
  --shotlist examples/shotlist.example.json \
  --out out/spot.mp4 --workdir work/spot
```

Normalise a voice track to mono mp3:

```
python3 scripts/audio_to_mp3.py --input voice.wav --out audio/voice.mp3 --lufs -16
```

Make a contact sheet to check the result:

```
python3 scripts/contact_sheet.py --input out/spot.mp4 --out out/qc/sheet.png \
  --count 12 --cols 4 --timestamps
```

Every script prints its own help with `--help` and supports `--dry-run` where it makes sense. Read `docs/06-what-makes-it-look-cheap.md` before you render anything long.

The file names above are placeholders. This repo ships no images and no audio: `plates/01.png` and
`audio/voice.mp3` are where your own files go, and `examples/shotlist.example.json` resolves those paths
relative to its own folder.

## Repo map

```
README.md
docs/
  01-shot-list-from-script.md      script to shot list, before any image exists
  02-angles-and-camera-moves.md    shot sizes, angles, moves, and their speeds
  03-cut-rhythm.md                 how long a shot lives, short form and long form
  04-visual-style-selection.md     picking a style and keeping it consistent
  05-long-form-plates.md           building 30 to 90 minutes out of still images
  06-what-makes-it-look-cheap.md   the tells, and the fix for each
  07-audio-bed.md                  voice, ambience, loudness targets
prompts/
  image-prompt-template.md         the reusable prompt skeleton, with variables
  style-prompts.md                 ten style presets you can paste
  shot-prompt-recipes.md           recipes for the shots you render most often
scripts/
  kenburns.py                      one still to one moving clip
  sequence_to_video.py             shot list to finished video
  audio_to_mp3.py                  loudness normalised mono mp3
  contact_sheet.py                 evenly spaced frames in one image, for QC
checklists/
  qc-before-publish.md             frame, text, duration, loudness, metadata
  long-form-qc.md                  the extra checks for hour-long renders
examples/
  shotlist.example.json            the format sequence_to_video.py reads
```

## Principles

1. **Write the shot list before you generate an image.** Every image you make without a slot in the list is a decision you make twice.
2. **One change per shot.** Either the camera moves or the subject moves. Both at once reads as a mistake.
3. **Slow has to be defended.** A 4% push over six seconds is calm. A 4% push over two seconds is a zoom. Same code, different intent.
4. **Fix it at the source.** A bad frame is cheaper to regenerate than to hide in the edit.
5. **Check frames, not file sizes.** A finished render that plays is not the same as a correct one.
6. **Simple reads as expensive. Busy reads as cheap.** When in doubt, remove one element.

## What this is not

Slowframe is not a generator. It does not call an image model, and it does not ship any assets, scripts, or client material. You bring the images and the audio; these docs and scripts handle the part between "I have pictures" and "I have a file I trust".

## Contributing

See `CONTRIBUTING.md`. Small, specific contributions are the useful ones: a style preset that holds up, a QC check that caught something real, a script bug with a reproducible command.

## License

MIT. See `LICENSE`.

## Author

Febi Limaseputra
