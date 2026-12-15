# 02. Angles and camera moves

A still image becomes video in one of two ways: the subject moves inside the frame, or the frame moves over the subject. This doc is about the second one, because it is the part you can control exactly, and because bad camera motion is the fastest way to make good images look amateur.

## Shot sizes

Sizes are about how much of the subject the frame holds. The names below assume a person or a product as subject, which covers most work.

| Size | Frame holds | Use it for | Watch out |
|------|-------------|------------|-----------|
| Extreme close up (ECU) | A detail: an eye, a label, a texture, a seam | Proving a material, a claim, a defect | Detail must be real. An ECU of a generated surface shows the generation |
| Close up (CU) | Head and shoulders, or the product filling the frame | Emotion, product identity | Faces change between generations at this size. Use one reference |
| Medium close up (MCU) | Chest up, or the product plus hands | Action with context: holding, opening, using | The most overused size. Do not put three in a row |
| Medium shot (MS) | Waist up, or product plus its surface | Everyday action, demo | Background becomes visible. It will be judged |
| Wide shot (WS) | Full body with margin, or the object in its room | Where we are | Subjects get small in 9:16. Check they read at phone size |
| Extreme wide (EWS) | Environment dominates | Scale, mood, establishing | Faces vanish. Do not expect expression to survive |

In 9:16, the frame is tall. Fill it vertically: a standing figure, a tall product, a doorway, a shaft of light. Horizontal compositions that work in 16:9 leave the top and bottom of a vertical frame empty, which reads as a mistake, not as space.

## Angles

- **Eye level.** Neutral. The default. Use it when you want the viewer to look at the subject as an equal.
- **Low angle.** Makes the subject bigger, more solid, more important. The workhorse for products: camera at the height of the base, looking slightly up, the object against a clean background.
- **High angle.** Makes the subject smaller, more vulnerable, or shows layout. Good for flat lays and for a room seen from above the door.
- **Three quarter.** The subject turned 30 to 45 degrees from camera. Reads as depth without the flatness of a straight-on shot. Use it for anything with a front face.
- **Over the shoulder.** Puts the viewer behind someone. Good for "what they see". Bad in 9:16 unless the shoulder is small, because the shoulder eats a third of a narrow frame.
- **Top down / flat lay.** Perfect for products and for tool layouts. It is also the angle everyone uses. One is fine. A sequence of them is a catalogue.

## Camera moves

Every move answers a question the viewer did not ask out loud. Pick the one that answers the question the shot is there to answer.

| Move | What it says | Speed that reads as calm | Where it fails |
|------|--------------|--------------------------|----------------|
| Push in | "This matters. Look closer." | 3 to 8% size change over the whole shot | Too fast becomes a zoom, a panic move |
| Pull out | "See the context. This is small in a big world." | 3 to 8% | Ends on a wide frame that has nothing in it |
| Lateral truck (left or right) | "There is more. Keep looking." | 2 to 4% of frame width per second | Reveals the edge of a background that was painted for one angle |
| Tilt (up or down) | "Look at the whole thing." | 2 to 4% of frame height per second | Reveals a top or floor that does not exist in the source |
| Orbit or arc | "This object is real, it has sides." | 10 to 20 degrees total | Only works with real 3D or a real turntable. Faking it on a flat image looks like a warp |
| Static hold | "Stay here. Nothing is wrong." | none | Nothing. A hold is underused |

Percentages above are the total change across the shot. A 6 second shot that grows 6% is calm. The same 6% in 1.5 seconds is a snap. Slowframe's `kenburns.py` takes `--zoom-from` and `--zoom-to`, so the number you set is the total change, and duration is what makes it fast or slow.

## The rules that keep it from looking cheap

1. **One change per shot.** Camera moves, subject still. Subject moves, camera still. Two motions at once is where the eye stops trusting the frame.
2. **Ease the start and the end.** Linear motion starts and stops like a machine. `--ease smooth` in `kenburns.py` gives you a smoothstep, which starts and ends at zero velocity.
3. **Never reverse direction inside one shot.** A push that becomes a pull reads as a mistake in the edit.
4. **Leave room at the end.** End the move before the frame runs out of image. A push that hits 1.0 at the last frame has nowhere to settle.
5. **Keep the subject's face or label inside the middle 60%.** Crops move. Put the thing that matters where the crop cannot cut it.
6. **Match the move to the cut.** If the next shot is a wider angle, end this one moving in the direction of the new frame, or cut on a static hold. Cutting from a fast push to a static wide is a jolt.

## Motion jitter, and why your zoom stutters

`zoompan` in ffmpeg samples the source at integer pixel offsets. At a 1080 wide output, a 4% push moves the sampling window by a fraction of a pixel per frame, and the rounding shows up as a visible stutter, especially on straight edges and text.

The fix is to oversample: upscale the source to three or four times the output size before the move, do the move there, then scale down. The rounding error becomes a quarter of what it was, and the motion reads smooth. `kenburns.py` does this by default with `--upscale 3`. Raising it to 4 helps on high contrast edges and costs render time.

The other cause of jitter is a variable frame rate. Render at a constant rate (`-r 30` and `fps=30` in the filter), then check the result with `ffprobe`: `r_frame_rate` and `avg_frame_rate` should be identical.

## Vertical framing specifics

- **Bottom 15% is not yours.** Captions, the account name, and platform UI sit there. Keep it clear of faces, products, and any text you add.
- **Top 10% is nearly as bad.** Keep it clear too, or accept that a platform header will sit on your subject's forehead.
- **Headroom of 6 to 10% of frame height.** More reads as a mistake, none reads as a crop.
- **One subject, centred or on the vertical third.** Two subjects side by side in 9:16 both end up small.
- **Depth helps more than width.** Since you cannot show the room left to right, show it near to far: foreground element, subject, background falloff.

## A sequence that holds up

For a 45 second vertical spot, a sequence that reads as varied without being busy:

```
WS low angle, static hold        3.0s   where we are
MS three quarter, slow push      3.5s   the action starts
CU eye level, static             2.0s   the detail that proves it
ECU low angle, slow push         2.5s   texture, material
WS high angle, tilt down         4.0s   the whole thing, from above
```

Five shots, five different sizes, five different angles, three moving and two still. Nobody watching will name the pattern, and that is the point.

## Mistakes worth memorising

- Two shots of the same size, same angle, adjacent. The cut disappears and the video looks broken.
- A camera move that starts and stops abruptly. Feels like a hand on a slider losing grip.
- A push so slow nothing appears to happen. If the total change is under 2%, either raise it or make the shot a deliberate hold.
- A truck that reveals a background edge, a painted sky that ends, or a floor that stops.
- Motion blur applied to a still. Nothing in the frame moved, so the blur is a lie the eye catches on the next cut.
- A Dutch angle with no reason. It says "something is wrong" and then nothing is.
