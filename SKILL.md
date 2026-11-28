---
name: stick-figure
description: Make stick-figure animation videos with Manim (Python) for TikTok / YouTube Shorts / IG Reels (9:16, 1080x1920). Use when the user asks for a stick figure animation, a simple cartoon-line character video, an animated short story, or "bikin animasi stick figure". Includes a reusable character library (moms, dads, kids, babies, grandmas, hijab/peci/glasses...), joint-based poses, walk/wave/jump/talk/cry motions, props and speech bubbles. Output is an .mp4 ready to upload.
---

# Stick Figure Animation (Manim, 9:16)

Builds short vertical stick-figure videos with **Manim Community Edition** using the
reusable library `templates/stickfig.py`. Narration text in the examples is Indonesian, but
the library works for any language.

## Prerequisites

```bash
# Ubuntu/Debian system libraries Manim needs
sudo apt-get install -y libcairo2-dev libpango1.0-dev ffmpeg
pip install manim       # Manim Community Edition >= 0.18
```

macOS: `brew install cairo pango ffmpeg && pip install manim`. Check with `manim --version`.

## Workflow (follow these steps in order)

1. **Storyboard first.** Before writing code, write a short table and show it to the user:
   scene number, duration, what the characters do, on-screen text. Keep the whole video
   15-60 s and each scene 3-8 s. Wait for the user to approve or edit it.
2. **Set up the project.** Copy `templates/stickfig.py`, `scripts/contact_sheet.py` and a
   template to start from into the working folder. The scene file must sit next to `stickfig.py`.
3. **Write the scene** with the library (API below). One `Scene` class, one block per
   storyboard scene, fade everything out before the next scene.
4. **Draft render** (fast, ~1 min): `manim -ql scene.py MyScene`
   Do not use `-p`; it tries to open a video player, which fails on servers.
5. **Check the frames.** Make a contact sheet and look at it:
   `python contact_sheet.py media/videos/scene/1920p30/MyScene.mp4 --every 1.5`
   Check that: text is inside the safe area and readable, characters are not cut off,
   nothing overlaps badly, and timing matches the storyboard. Fix and re-render.
6. **Final render** only when the user is happy: `manim -qh scene.py MyScene`
   Output: `media/videos/scene/1920p30/MyScene.mp4`. `vertical_9_16()` fixes the size and
   frame rate, so draft and final write to the same folder; the final overwrites the draft.

## Library quick start

```python
from manim import *
from stickfig import *

vertical_9_16()                                    # 1080x1920, 30 fps

class Demo(Scene):
    def construct(self):
        pal = apply_mood(self, "warm")             # background + palette
        self.add(ground(-3.5))
        mom = mom_hijab_figure(scale=2.0).stand_on(-3.5).shift(LEFT * 2)
        dad = dad_figure(scale=2.0, facing=-1).stand_on(-3.5).shift(RIGHT * 2)
        self.play(FadeIn(mom), FadeIn(dad), Write(caption("Pagi hari...", color=pal["text"])))
        wave(self, mom)
        b = speech_bubble("Sarapan dulu!", mom)
        self.play(FadeIn(b)); talk(self, mom, 1.2); self.play(FadeOut(b))
        self.play(dad.change(pose="cheer", expression="laugh"))
        walk(self, dad, LEFT * 1.5)
```

## API reference (`stickfig.py`)

### Layout
| Function | Use |
|---|---|
| `vertical_9_16(fps=30)` | Portrait config. Call once at module level. |
| `apply_mood(scene, mood)` | `warm`, `happy`, `calm`, `sad`, `tense`, `night`. Returns `{bg, text, accent}`. |
| `caption(text, color, size, y=None, bold=False)` | Text in the safe area (top by default), auto-shrinks to fit. |
| `SAFE` | Visible area under the Shorts/TikTok UI: keep text inside `left=-3.9 right=3.0 top=6.3 bottom=-4.6`. |
| `FONT` | Font for all text. Set `stickfig.FONT = "Poppins"` if installed. |

### Characters
`StickFigure(color, accessories, expression, pose, facing, scale, hair_color, hijab_color, head_scale, limb_scale, torso_scale)`

Presets: `mom_figure()`, `mom_hijab_figure()`, `dad_figure()`, `kid_figure()`,
`baby_figure()`, `grandma_figure()`; all accept the same keyword arguments.

- **Accessories:** `bun`, `hair_short`, `hair_long`, `hijab`, `peci`, `cap`, `glasses`, `bow`, `tie`, `mustache`
- **Expressions:** `neutral`, `happy`, `laugh`, `sad`, `cry`, `surprised`, `angry`, `sleep`, `talk`
- **Poses:** `stand`, `wave`, `point`, `cheer`, `surprised`, `shrug`, `think`, `hips`, `carry`, `hug`, `sad`, `sit`, `crouch`, `jump`, `walk_a/b`, `run_a/b`. A custom pose is a dict of joint angles, e.g. `dict(fa=(90, 90))` (see the comment above `POSES`).
- `facing=1` looks right, `-1` looks left.

Methods:
- `fig.pose(pose=..., expression=..., facing=...)` changes instantly.
- `self.play(fig.change(pose="point", expression="happy"))` animates the joints.
- `fig.stand_on(y)` puts the feet on a floor line.
- Anchors: `fig.head_center()`, `fig.head_top()`, `fig.hand("front"|"back")`, `fig.carry_point()`.

### Motions (pass the scene)
`wave(scene, fig)`, `walk(scene, fig, RIGHT*2, run=False)`, `jump(scene, fig, height=1)`,
`talk(scene, fig, 1.5)` (or `start_talk(fig)` / `stop_talk(fig)` around other animations),
`tremble(scene, fig)`, `cry(scene, fig)`, `float_hearts(scene)`.

### Props
`heart`, `speech_bubble(text, fig)`, `thought_bubble(text, fig)`, `emote("?" | "!" | "..." | "zzz" | "sweat" | "anger", fig)`,
`ground`, `bottle`, `phone`, `house`, `tree`, `sun`, `cloud`, `table`, `chair`, `sit_on(fig, chair)`.

## Templates

| File | Scene | What it shows |
|---|---|---|
| `templates/stick_mom.py` | `NewMom` | "Ibu Baru", 6 scenes, ~34 s: walk, carry, diaper change, feeding, climax, closing |

## Tips

- Character scale 1.8-2.2 reads well on a phone; babies about 0.4x the parent.
- Put the floor around `y=-3.5` so feet stay above the bottom UI.
- Text size 40-56 for narration, 70+ for titles.
- Keep one idea per scene and end each scene with a fade out.
- If something looks wrong, check the contact sheet before changing many things at once.

## References

- [Manim Community docs](https://docs.manim.community/)
