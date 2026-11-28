# Stick Figure Skill

An agent skill (`SKILL.md`) for making stick-figure animation videos with Manim, in 9:16 for
TikTok / YouTube Shorts / IG Reels. Works with Claude Code and other agents that read `SKILL.md`.

Skill untuk bikin video animasi stick figure (format vertikal 9:16) pakai Manim.

<img src="examples/keluarga.gif" width="270" alt="Contoh hasil: keluarga stick figure">

Contoh di atas dibuat dari [examples/keluarga.py](examples/keluarga.py) (~40 baris): karakter preset, `wave`, `talk` + balon kata, `jump`, `emote`, `float_hearts`, dan properti rumah/pohon/matahari.

## Features

- Reusable characters: mom, dad, kid, baby, grandma, with accessories (hijab, peci, bun, glasses, cap, tie...)
- 9 facial expressions and 15+ joint-based poses that animate smoothly
- Motions: walk, run, wave, jump, talk, cry, tremble, floating hearts
- Props: speech/thought bubbles, house, tree, sun, cloud, table, chair, phone, bottle
- Safe-area captions so text is not covered by the Shorts/TikTok UI
- Storyboard -> draft render -> frame check -> final render workflow for the agent

## Install

```bash
git clone https://github.com/andifajriimaf/stick-figure-skill.git
cp -r stick-figure-skill ~/.claude/skills/stick-figure
```

## Usage

In Claude Code, ask for example:

```
Bikin animasi stick figure buat TikTok tentang ibu baru mengurus anak
```

The agent proposes a storyboard first, then writes and renders the scene.

Manual render of the included template:

```bash
cd templates
manim -ql stick_mom.py NewMom     # quick draft
manim -qh stick_mom.py NewMom     # final 1080x1920
```

## Requirements

- Python 3.9+
- Manim Community Edition (`pip install manim`)
- Cairo, Pango and ffmpeg (Ubuntu: `sudo apt-get install libcairo2-dev libpango1.0-dev ffmpeg`)
- `scripts/contact_sheet.py` uses PyAV and Pillow, which are installed with Manim

## Files

| Path | Purpose |
|---|---|
| `SKILL.md` | Instructions the agent follows |
| `templates/stickfig.py` | Character / pose / motion / props library |
| `templates/stick_mom.py` | Example: "Ibu Baru" (~34 s) |
| `examples/keluarga.py` | Example: family showcase (~12 s) + `keluarga.gif` preview |
| `scripts/contact_sheet.py` | Frame grid of a rendered video for visual checks |

## License

MIT
