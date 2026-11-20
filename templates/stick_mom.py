from manim import *
import numpy as np

# ── Config: Vertical 9:16 untuk TikTok / IG Shorts ──
config.pixel_width = 1080
config.pixel_height = 1920
config.frame_width = 9
config.frame_height = 16
config.frame_rate = 30

# ── Warna ──
MOM_COLOR = "#E84855"
BABY_COLOR = "#5BA7D6"
BG_COLOR = "#FFF8F0"
TEXT_COLOR = "#5A4A4A"
HEART_COLOR = "#E84855"
ACCENT = "#FFB347"
DIAPER_COLOR = "#FFB6C1"


class NewMom(Scene):
    """Animasi stick figure: Ibu baru belajar mengurus bayi, merasakan nikmatnya."""

    def create_mom(self, s=1.0):
        """Stick figure ibu dengan sanggul"""
        head = Circle(radius=0.3 * s, color=MOM_COLOR, stroke_width=5)
        hair = Arc(radius=0.34 * s, start_angle=PI * 0.15, angle=PI * 0.7,
                   color="#7B4A2D", stroke_width=5)
        hair.move_to(head.get_center() + UP * 0.03 * s)
        bun = Circle(radius=0.1 * s, color="#7B4A2D", stroke_width=4)
        bun.shift(head.get_center() + UP * 0.38 * s)
        body = Line(UP * 0.3 * s, DOWN * 0.8 * s, color=MOM_COLOR, stroke_width=5)
        l_arm = Line(LEFT * 0.02 * s + UP * 0.1 * s, LEFT * 0.5 * s + DOWN * 0.15 * s,
                     color=MOM_COLOR, stroke_width=5)
        r_arm = Line(RIGHT * 0.02 * s + UP * 0.1 * s, RIGHT * 0.5 * s + DOWN * 0.15 * s,
                     color=MOM_COLOR, stroke_width=5)
        l_leg = Line(DOWN * 0.8 * s, LEFT * 0.25 * s + DOWN * 1.5 * s,
                     color=MOM_COLOR, stroke_width=5)
        r_leg = Line(DOWN * 0.8 * s, RIGHT * 0.25 * s + DOWN * 1.5 * s,
                     color=MOM_COLOR, stroke_width=5)
        return VGroup(head, hair, bun, body, l_arm, r_arm, l_leg, r_leg)

    def create_baby(self, s=0.5):
        """Stick figure bayi dengan wajah senyum"""
        head = Circle(radius=0.22 * s, color=BABY_COLOR, stroke_width=4,
                      fill_color=BG_COLOR, fill_opacity=1)
        l_eye = Dot(radius=0.03 * s, color=BLACK).shift(LEFT * 0.07 * s + UP * 0.02 * s)
        r_eye = Dot(radius=0.03 * s, color=BLACK).shift(RIGHT * 0.07 * s + UP * 0.02 * s)
        smile = Arc(radius=0.09 * s, start_angle=-PI * 0.8, angle=PI * 0.6,
                    color=BLACK, stroke_width=2.5)
        smile.shift(DOWN * 0.05 * s)
        body = Line(UP * 0.22 * s, DOWN * 0.35 * s, color=BABY_COLOR, stroke_width=4)
        l_arm = Line(LEFT * 0.02 * s + UP * 0.05 * s, LEFT * 0.2 * s + UP * 0.25 * s,
                     color=BABY_COLOR, stroke_width=3)
        r_arm = Line(RIGHT * 0.02 * s + UP * 0.05 * s, RIGHT * 0.2 * s + UP * 0.25 * s,
                     color=BABY_COLOR, stroke_width=3)
        l_leg = Line(DOWN * 0.35 * s, LEFT * 0.1 * s + DOWN * 0.65 * s,
                     color=BABY_COLOR, stroke_width=3)
        r_leg = Line(DOWN * 0.35 * s, RIGHT * 0.1 * s + DOWN * 0.65 * s,
                     color=BABY_COLOR, stroke_width=3)
        return VGroup(head, l_eye, r_eye, smile, body, l_arm, r_arm, l_leg, r_leg)

    def create_baby_cry(self, s=0.5):
        """Stick figure bayi nangis"""
        head = Circle(radius=0.22 * s, color=BABY_COLOR, stroke_width=4,
                      fill_color=BG_COLOR, fill_opacity=1)
        l_eye = Dot(radius=0.03 * s, color=BLACK).shift(LEFT * 0.07 * s + UP * 0.02 * s)
        r_eye = Dot(radius=0.03 * s, color=BLACK).shift(RIGHT * 0.07 * s + UP * 0.02 * s)
        mouth = Circle(radius=0.04 * s, color=BLACK, stroke_width=2,
                       fill_color=BLACK, fill_opacity=1).shift(DOWN * 0.08 * s)
        l_tear = Dot(radius=0.02 * s, color="#4A90D9").shift(LEFT * 0.07 * s + DOWN * 0.05 * s)
        r_tear = Dot(radius=0.02 * s, color="#4A90D9").shift(RIGHT * 0.07 * s + DOWN * 0.05 * s)
        body = Line(UP * 0.22 * s, DOWN * 0.35 * s, color=BABY_COLOR, stroke_width=4)
        l_arm = Line(LEFT * 0.02 * s + UP * 0.05 * s, LEFT * 0.2 * s + UP * 0.25 * s,
                     color=BABY_COLOR, stroke_width=3)
        r_arm = Line(RIGHT * 0.02 * s + UP * 0.05 * s, RIGHT * 0.2 * s + UP * 0.25 * s,
                     color=BABY_COLOR, stroke_width=3)
        l_leg = Line(DOWN * 0.35 * s, LEFT * 0.1 * s + DOWN * 0.65 * s,
                     color=BABY_COLOR, stroke_width=3)
        r_leg = Line(DOWN * 0.35 * s, RIGHT * 0.1 * s + DOWN * 0.65 * s,
                     color=BABY_COLOR, stroke_width=3)
        return VGroup(head, l_eye, r_eye, l_tear, r_tear, mouth, body,
                      l_arm, r_arm, l_leg, r_leg)

    def heart_shape(self, pos=ORIGIN, s=1.0):
        """Bentuk hati dari 2 lingkaran + segitiga"""
        left = Circle(radius=0.13 * s, color=HEART_COLOR, fill_opacity=1, stroke_width=0)
        right = Circle(radius=0.13 * s, color=HEART_COLOR, fill_opacity=1, stroke_width=0)
        left.shift(LEFT * 0.1 * s + UP * 0.06 * s)
        right.shift(RIGHT * 0.1 * s + UP * 0.06 * s)
        tri = Polygon(
            np.array([-0.23 * s, 0.07 * s, 0]),
            np.array([0.23 * s, 0.07 * s, 0]),
            np.array([0, -0.28 * s, 0]),
            color=HEART_COLOR, fill_opacity=1, stroke_width=0
        )
        h = VGroup(left, right, tri)
        h.move_to(pos)
        return h

    def construct(self):
        self.camera.background_color = BG_COLOR

        # ═══════════════════════════════════════════
        # SCENE 1: TITLE (0-4s)
        # ═══════════════════════════════════════════
        title = Text("Ibu Baru", font_size=56, color=MOM_COLOR, weight="BOLD")
        subtitle = Text("Sebuah cerita tentang nikmatnya\nmenjadi orang tua",
                        font_size=22, color=TEXT_COLOR, line_spacing=1.4)
        subtitle.next_to(title, DOWN, buff=0.6)
        h1 = self.heart_shape(UP * 3, 1.5)

        self.play(FadeIn(h1, shift=DOWN * 0.3), run_time=0.8)
        self.play(Write(title), run_time=1.5)
        self.play(FadeIn(subtitle, shift=UP * 0.2), run_time=1)
        self.wait(0.5)
        self.play(FadeOut(VGroup(title, subtitle, h1)), run_time=0.5)

        # ═══════════════════════════════════════════
        # SCENE 2: MENGENGKAN BAYI (4-11s)
        # ═══════════════════════════════════════════
        mom = self.create_mom(1.0)
        mom.shift(DOWN * 0.5)
        baby = self.create_baby(0.5)
        baby.next_to(mom, LEFT, buff=-0.1)
        baby.shift(UP * 0.2)
        text2 = Text("Hari pertama menjadi ibu...", font_size=30, color=TEXT_COLOR)
        text2.to_edge(UP, buff=1.5)

        self.play(FadeIn(mom, shift=DOWN * 0.3), run_time=1)
        self.play(FadeIn(baby, shift=RIGHT * 0.3), run_time=1)
        self.play(Write(text2), run_time=1.5)

        # Goyangan gendongan
        pivot = mom.get_center() + DOWN * 1.5
        self.play(Rotate(mom, angle=2 * DEGREES, about_point=pivot),
                  Rotate(baby, angle=2 * DEGREES, about_point=pivot), run_time=0.6)
        self.play(Rotate(mom, angle=-4 * DEGREES, about_point=pivot),
                  Rotate(baby, angle=-4 * DEGREES, about_point=pivot), run_time=0.8)
        self.play(Rotate(mom, angle=2 * DEGREES, about_point=pivot),
                  Rotate(baby, angle=2 * DEGREES, about_point=pivot), run_time=0.6)

        self.wait(0.5)
        self.play(FadeOut(VGroup(mom, baby, text2)), run_time=0.5)

        # ═══════════════════════════════════════════
        # SCENE 3: GANTI POPOK (11-17s)
        # ═══════════════════════════════════════════
        mom2 = self.create_mom(0.9)
        mom2.shift(DOWN * 1.5 + RIGHT * 2)
        baby2 = self.create_baby_cry(0.45)
        baby2.rotate(-PI / 2)
        baby2.shift(DOWN * 0.5 + LEFT * 0.5)
        diaper = RoundedRectangle(width=0.8, height=0.5, corner_radius=0.15,
                                 color=DIAPER_COLOR, fill_opacity=0.8, stroke_width=3)
        diaper.shift(DOWN * 0.3 + LEFT * 0.5)
        qmark = Text("?", font_size=48, color=ACCENT, weight="BOLD")
        qmark.next_to(mom2, UP, buff=0.3)
        text3 = Text("Belajar sabar, satu per satu...", font_size=28, color=TEXT_COLOR)
        text3.to_edge(UP, buff=1.5)

        self.play(FadeIn(mom2, shift=DOWN * 0.2), run_time=0.8)
        self.play(FadeIn(baby2, shift=UP * 0.2), Write(text3), run_time=1)
        self.play(FadeIn(qmark, shift=DOWN * 0.3), run_time=0.5)
        self.play(FadeIn(diaper, shift=DOWN * 0.3), run_time=0.5)
        self.play(diaper.animate.shift(LEFT * 1.5), run_time=1)
        # Bayi bergerak-gerak
        self.play(Rotate(baby2, angle=5 * DEGREES, about_point=baby2.get_center()),
                  run_time=0.3)
        self.play(Rotate(baby2, angle=-5 * DEGREES, about_point=baby2.get_center()),
                  run_time=0.3)
        self.play(FadeOut(qmark), run_time=0.3)
        self.wait(0.5)
        self.play(FadeOut(VGroup(mom2, baby2, diaper, text3)), run_time=0.5)

        # ═══════════════════════════════════════════
        # SCENE 4: BRIKAN SUSU (17-24s)
        # ═══════════════════════════════════════════
        mom3 = self.create_mom(1.0)
        mom3.shift(DOWN * 1 + RIGHT * 1)
        baby3 = self.create_baby(0.5)
        baby3.next_to(mom3, LEFT, buff=0.1)
        baby3.shift(UP * 0.2)
        bottle_body = RoundedRectangle(width=0.25, height=0.5, corner_radius=0.08,
                                       color=WHITE, fill_opacity=0.9, stroke_width=3)
        bottle_nipple = Triangle(color=ACCENT, fill_opacity=1, stroke_width=0)
        bottle_nipple.scale(0.08)
        bottle_nipple.next_to(bottle_body, UP, buff=0)
        bottle = VGroup(bottle_body, bottle_nipple)
        bottle.next_to(baby3, UP, buff=0.1)
        bottle.shift(LEFT * 0.1)
        text4 = Text("Setiap momen begitu berharga...", font_size=28, color=TEXT_COLOR)
        text4.to_edge(UP, buff=1.5)

        self.play(FadeIn(mom3, shift=DOWN * 0.3), FadeIn(baby3, shift=RIGHT * 0.2),
                  run_time=1)
        self.play(Write(text4), run_time=1.5)
        self.play(FadeIn(bottle, shift=DOWN * 0.3), run_time=0.8)
        self.play(bottle.animate.shift(DOWN * 0.15), run_time=1)
        self.wait(1)
        self.play(FadeOut(VGroup(mom3, baby3, bottle, text4)), run_time=0.5)

        # ═══════════════════════════════════════════
        # SCENE 5: BAYI SENYUM - KLIMAKS (24-32s)
        # ═══════════════════════════════════════════
        face = Circle(radius=1.5, color=BABY_COLOR, stroke_width=6,
                      fill_color=BG_COLOR, fill_opacity=1)
        l_eye_big = Dot(radius=0.12, color=BLACK).shift(LEFT * 0.5 + UP * 0.3)
        r_eye_big = Dot(radius=0.12, color=BLACK).shift(RIGHT * 0.5 + UP * 0.3)
        smile_big = Arc(radius=0.5, start_angle=-PI * 0.8, angle=PI * 0.6,
                       color=BLACK, stroke_width=5)
        smile_big.shift(DOWN * 0.2)
        big_face = VGroup(face, l_eye_big, r_eye_big, smile_big)
        big_face.shift(UP * 1)

        text5 = Text("Nikmatnya... mengurus anak", font_size=36, color=MOM_COLOR,
                     weight="BOLD")
        text5.to_edge(UP, buff=1.5)

        self.play(FadeIn(face), run_time=0.5)
        self.play(FadeIn(l_eye_big), FadeIn(r_eye_big), run_time=0.5)
        self.play(Create(smile_big), run_time=0.8)
        self.play(Write(text5), run_time=1.5)

        # Hati naik
        hearts = VGroup()
        for i in range(8):
            x = np.random.uniform(-3, 3)
            s = np.random.uniform(0.4, 0.9)
            h = self.heart_shape(DOWN * 3 + RIGHT * x, s)
            hearts.add(h)

        self.play(*[FadeIn(h) for h in hearts], run_time=0.5)
        self.play(*[h.animate.shift(UP * 5) for h in hearts], run_time=2)
        self.play(*[FadeOut(h) for h in hearts], run_time=0.5)

        self.wait(0.5)
        self.play(FadeOut(big_face), FadeOut(text5), run_time=0.5)

        # ═══════════════════════════════════════════
        # SCENE 6: CLOSING (32-38s)
        # ═══════════════════════════════════════════
        closing = Text("Karena setiap anak\nadalah anugerah",
                       font_size=40, color=MOM_COLOR, weight="BOLD", line_spacing=1.3)
        h_final = self.heart_shape(UP * 3, 2.0)

        self.play(FadeIn(h_final, shift=DOWN * 0.3), run_time=0.8)
        self.play(Write(closing), run_time=2)
        self.wait(1)
        self.play(FadeOut(VGroup(closing, h_final)), run_time=1)
        self.wait(0.5)
