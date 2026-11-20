# Stick Figure Skill untuk Claude Code

Skill Claude Code untuk membuat animasi stick figure dengan Manim (Python).

## Install

```bash
# Clone repo
git clone https://github.com/andifajriimaf/stick-figure-skill.git

# Copy ke Claude Code skills
cp -r stick-figure-skill ~/.claude/skills/stick-figure
```

Atau lewat plugin marketplace (kalau sudah publish):
```
/plugin marketplace add andifajriimaf/stick-figure-skill
/plugin install stick-figure@stick-figure-skill
```

## Cara pakai

Di Claude Code, ketik:
```
/stick-figure bikin animasi ibu baru
```

Atau bilau langsung:
```
Bikin animasi stick figure buat TikTok tentang ibu baru mengurus anak
```

## Yang bisa dibuat

- Animasi stick figure karakter (ibu, bayi, dll)
- Scene dengan teks narasi Indonesia
- Format vertical 9:16 (1080x1920) untuk TikTok/IG Shorts
- Durasi 15-60 detik

## Prasyarat

- Python 3.8+
- Manim Community Edition (`pip install manim`)
- ffmpeg (auto-install oleh Manim)

## Template

File `templates/stick_mom.py` berisi template animasi 6 scene (~35 detik) tentang ibu baru.

## Lisensi

MIT