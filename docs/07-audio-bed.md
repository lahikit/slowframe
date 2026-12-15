# 07. Voice, ambience, and loudness

Picture gets the attention. Sound decides whether anyone stays. This is the short version of what actually matters.

## Loudness targets

Platforms normalise playback to roughly -14 LUFS integrated, and turn down anything louder. Delivering much hotter than the target buys nothing and costs you dynamics.

| Content | Integrated loudness | True peak | Note |
|---------|--------------------|-----------|------|
| Short vertical video | -14 LUFS | -1.5 dBTP | Matches platform normalisation |
| Long narration, general | -16 LUFS | -1.5 dBTP | A little headroom, comfortable on headphones |
| Sleep or calm content | -18 to -20 LUFS | -1.5 dBTP | Quiet on purpose. Do not let it clip when normalised up |
| Music only, no voice | -14 to -16 LUFS | -1.5 dBTP | Match the voice version so the two do not jump |

Two pass loudness normalisation is what gets you there without squashing the track. `scripts/audio_to_mp3.py` does it: measure, then apply the measurement. One pass with a guessed gain is why tracks pump.

## Voice

- **Pace.** Slower than feels natural when recording, faster than feels natural when listening back. For sleep and calm content, around 130 to 145 words per minute. For a product spot, 150 to 170.
- **Breaths.** Leave them in. A voice with no breaths sounds synthetic faster than any other tell.
- **Pauses.** A half second before a claim, a full second after it. Pauses are the cheapest emphasis available.
- **Consistency.** Record in one session if you can. Two sessions, two rooms, two microphone distances, and the cut between them is audible.
- **Mono.** Voiceover is mono. Mono survives every platform and halves the chance of a phase problem when it is mixed with a stereo bed.

## Ambience and music

- **One bed under everything.** Room tone, air, rain, wind, a low pad. Continuous, no loop seam audible, and quieter than you think: 12 to 18 dB under the voice.
- **Ducking.** Side chain or manual volume automation, 6 to 10 dB of reduction under speech, with 150 to 300 ms attack and 400 to 800 ms release. Manual automation is more work and sounds better.
- **No melody in sleep content after the first two minutes.** A tune gives the brain something to follow. Drone, texture, and slow harmonic movement do not.
- **Seams.** Any loop you make must be cut at a zero crossing and crossfaded with itself by 20 to 50 ms. Otherwise there is a tick every loop, and the listener hears it at minute 40.

## The chain, in order

1. **Clean.** High pass at 80 Hz on voice, remove the obvious noises, do not over-process.
2. **Balance.** Voice first, bed under it, effects under that. If you can hear the music, it is too loud.
3. **Normalise.** Two pass to the target, true peak limited.
4. **Encode.** Mono mp3 at 128 kbps for voice, or AAC 192 kbps if the container is mp4. Mono at 128 kbps is transparent for speech.
5. **Check.** Play the finished file on a phone speaker, on headphones, and at low volume. Low volume is where a bad mix shows up first.

## Deliverable formats

| Use | Format | Notes |
|-----|--------|-------|
| Voice track for editing | wav 48 kHz, mono, 24 bit | No lossy steps before the final encode |
| Voice for upload or delivery | mp3 44.1 kHz, mono, 128 kbps | Universal, small, transparent for speech |
| Full mix for a video | aac 48 kHz, stereo or mono, 192 kbps | Muxed at the end, never re-encoded twice |
| Ambience bed | wav, loopable, mono or stereo | Keep the source; you will reuse it |

## Sleep content specifics

- **The first minute is a handover, not a hook.** Quiet, slow, no sudden event. The listener is deciding whether to trust the next hour.
- **Nothing louder after minute two.** Check the loudness graph across the whole file, not just the integrated number. A single swell at minute 35 wakes people.
- **Low frequencies are the risk.** A sub rumble feels fine on headphones and turns into a rattle on a phone. High pass the bed at 30 to 40 Hz.
- **Silence is allowed.** Two to four seconds of near silence between chapters is a rest, not a gap. Fill it with the bed, not with music.
- **Fade out, do not stop.** 10 to 20 seconds of fade at the very end. An abrupt end after an hour feels like a door closing.
