# Contributing

Thanks for looking. This repo stays useful by staying small and specific.

## Good contributions

- A style preset in `prompts/style-prompts.md` that you have actually rendered with, including what it is bad at.
- A QC check in `checklists/` that caught a real defect. Say what the defect looked like and how you spotted it.
- A bug in `scripts/` with the command that reproduces it, the ffmpeg version, and the output you expected.
- A doc fix where something was vague enough that you had to guess.

## Please do not send

- Brand assets, client footage, scripts, or anything you do not own.
- Prompts that depend on a specific commercial model's private syntax. Keep the skeleton portable and mention the model in a note.
- Large binaries. This repo is text and small scripts on purpose.

## Script conventions

- Python 3.9+, standard library only. `ffmpeg` and `ffprobe` are the only external programs.
- One file, one job, `--help` that explains every flag, `--dry-run` for anything that writes.
- Fail loudly: print the ffmpeg stderr tail and exit non-zero. Never leave a half written output that looks finished.
- No config files. Flags with sane defaults.

## License

Contributions are accepted under the MIT license in `LICENSE`.
