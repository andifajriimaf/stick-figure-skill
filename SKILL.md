---
name: stick-figure
description: Buat animasi stick figure dengan Manim (Python) untuk TikTok/IG Shorts (9:16 vertical). Pakai saat user minta animasi stick figure, karakter garis-garis, animasi sederhana, video shorts dengan karakter kartun garis, atau "bikin stick figure". Output: file .mp4 siap upload.
---

# Stick Figure Animation dengan Manim

Buat animasi stick figure sederhana menggunakan **Manim Community Edition** (Python). Cocok untuk TikTok/IG Shorts (9:16 vertical, 1080x1920).

## Prasyarat

```bash
pip install manim
```

Manim otomatis install ffmpeg. Cek dengan `ffmpeg -version`.

## Template yang tersedia

File template ada di `templates/`. Copy ke project kamu, edit, lalu render.

### Template 1: Ibu Baru (stick_mom.py)

Animasi 6 scene (~35 detik) tentang ibu baru yang belajar mengurus anak:

| Scene | Waktu | Isi |
|---|---|---|
| 1 | 0-4s | Title "Ibu Baru" + hati |
| 2 | 4-11s | Ibu menggendong bayi, goyang-gendongan |
| 3 | 11-17s | Ganti popok, bayi nangis |
| 4 | 17-24s | Beri susu botol |
| 5 | 24-32s | Bayi senyum, hati naik, klimaks |
| 6 | 32-38s | Closing "Karena setiap anak adalah anugerah" |

## Cara pakai

```bash
# 1. Copy template ke project
cp templates/stick_mom.py ~/my-project/stick_mom.py

# 2. Edit scene sesuai kebutuhan (warna, teks, timing)

# 3. Render preview (cepat)
manim -pql stick_mom.py NewMom

# 4. Render kualitas tinggi
manim -pqh stick_mom.py NewMom
```

## Struktur stick figure di Manim

### Buat stick figure ibu
```python
def create_mom(self, s=1.0):
    head = Circle(radius=0.3*s, color="#E84855", stroke_width=5)
    hair = Arc(radius=0.34*s, start_angle=PI*0.15, angle=PI*0.7,
               color="#7B4A2D", stroke_width=5)
    hair.move_to(head.get_center() + UP*0.03*s)
    bun = Circle(radius=0.1*s, color="#7B4A2D", stroke_width=4)
    bun.shift(head.get_center() + UP*0.38*s)
    body = Line(UP*0.3*s, DOWN*0.8*s, color="#E84855", stroke_width=5)
    l_arm = Line(LEFT*0.02*s+UP*0.1*s, LEFT*0.5*s+DOWN*0.15*s, color="#E84855", stroke_width=5)
    r_arm = Line(RIGHT*0.02*s+UP*0.1*s, RIGHT*0.5*s+DOWN*0.15*s, color="#E84855", stroke_width=5)
    l_leg = Line(DOWN*0.8*s, LEFT*0.25*s+DOWN*1.5*s, color="#E84855", stroke_width=5)
    r_leg = Line(DOWN*0.8*s, RIGHT*0.25*s+DOWN*1.5*s, color="#E84855", stroke_width=5)
    return VGroup(head, hair, bun, body, l_arm, r_arm, l_leg, r_leg)
```

### Buat stick figure bayi
```python
def create_baby(self, s=0.5):
    head = Circle(radius=0.22*s, color="#5BA7D6", stroke_width=4,
                  fill_color="#FFF8F0", fill_opacity=1)
    l_eye = Dot(radius=0.03*s, color=BLACK).shift(LEFT*0.07*s + UP*0.02*s)
    r_eye = Dot(radius=0.03*s, color=BLACK).shift(RIGHT*0.07*s + UP*0.02*s)
    smile = Arc(radius=0.09*s, start_angle=-PI*0.8, angle=PI*0.6,
                color=BLACK, stroke_width=2.5)
    smile.shift(DOWN*0.05*s)
    body = Line(UP*0.22*s, DOWN*0.35*s, color="#5BA7D6", stroke_width=4)
    l_arm = Line(LEFT*0.02*s+UP*0.05*s, LEFT*0.2*s+UP*0.25*s, color="#5BA7D6", stroke_width=3)
    r_arm = Line(RIGHT*0.02*s+UP*0.05*s, RIGHT*0.2*s+UP*0.25*s, color="#5BA7D6", stroke_width=3)
    l_leg = Line(DOWN*0.35*s, LEFT*0.1*s+DOWN*0.65*s, color="#5BA7D6", stroke_width=3)
    r_leg = Line(DOWN*0.35*s, RIGHT*0.1*s+DOWN*0.65*s, color="#5BA7D6", stroke_width=3)
    return VGroup(head, l_eye, r_eye, smile, body, l_arm, r_arm, l_leg, r_leg)
```

### Buat bentuk hati
```python
def heart_shape(self, pos=ORIGIN, s=1.0):
    left = Circle(radius=0.13*s, color="#E84855", fill_opacity=1, stroke_width=0)
    right = Circle(radius=0.13*s, color="#E84855", fill_opacity=1, stroke_width=0)
    left.shift(LEFT*0.1*s + UP*0.06*s)
    right.shift(RIGHT*0.1*s + UP*0.06*s)
    tri = Polygon(np.array([-0.23*s, 0.07*s, 0]),
                  np.array([0.23*s, 0.07*s, 0]),
                  np.array([0, -0.28*s, 0]),
                  color="#E84855", fill_opacity=1, stroke_width=0)
    h = VGroup(left, right, tri)
    h.move_to(pos)
    return h
```

## Config vertical 9:16

```python
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30
```

## Animasi umum yang sering dipakai

| Animasi | Kode | Kegunaan |
|---|---|---|
| Fade in | `FadeIn(obj, shift=DOWN*0.3)` | Munculkan objek |
| Fade out | `FadeOut(obj)` | Hilangkan objek |
| Write text | `Write(text)` | Tulis teks |
| Rotate | `Rotate(obj, angle=X*DEGREES, about_point=pivot)` | Goyang/goyang |
| Shift | `obj.animate.shift(LEFT*1.5)` | Geser objek |
| Scale | `obj.animate.scale(2)` | Perbesar/perkecil |
| Create | `Create(arc)` | Gambar garis/arc |

## Tips

1. **Gunakan `s` (scale factor)** untuk ukuran karakter agar konsisten
2. **Gunakan `VGroup`** untuk mengelompokkan bagian karakter
3. **Gunakan `shift()`** untuk memposisikan karakter di layar
4. **Gunakan `next_to()`** untuk menempatkan objek relatif ke objek lain
5. **Gunakan `to_edge()`** untuk menempatkan teks di tepi layar
6. **Render preview dulu** dengan `-pql` sebelum render final `-pqh`

## Cara bikin scene baru

1. Copy struktur scene yang ada
2. Buat karakter baru (mom, baby, dll)
3. Tambahkan teks narasi
4. Tambahkan animasi (fade in, rotate, shift, dll)
5. Fade out sebelum scene berikutnya

## Referensi

- [Manim Community Edition Docs](https://docs.manim.community/)
- [Manim GitHub](https://github.com/ManimCommunity/manim)
- Template: `templates/stick_mom.py`