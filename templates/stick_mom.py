"""Ibu Baru: a new mom learns to care for her baby (9:16, ~38 s).

    manim -qh stick_mom.py NewMom          # final 1080x1920
    manim -ql stick_mom.py NewMom          # fast draft
"""
from manim import *

from stickfig import *

vertical_9_16()

DIAPER = "#FFB6C1"
GROUND_Y = -3.5


class NewMom(Scene):
    def construct(self):
        pal = apply_mood(self, "warm")
        floor = ground(GROUND_Y)

        # 1. Title (0-4 s)
        title = caption("Ibu Baru", color=COLORS["mom"], size=76, bold=True, y=1.0)
        sub = caption("Sebuah cerita tentang nikmatnya\nmenjadi orang tua",
                      color=pal["text"], size=38).next_to(title, DOWN, buff=0.4)
        hearts = VGroup(heart(s=0.7).next_to(title, LEFT, buff=0.3),
                        heart(s=0.7).next_to(title, RIGHT, buff=0.3))
        self.play(Write(title), run_time=1.2)
        self.play(FadeIn(sub, shift=UP * 0.2), FadeIn(hearts), run_time=1)
        self.wait(1.3)
        self.play(FadeOut(VGroup(title, sub, hearts)), run_time=0.5)

        # 2. Holding the baby (4-11 s)
        text = caption("Hari pertama menjadi ibu...", color=pal["text"], size=44)
        mom = mom_figure(scale=2.0).stand_on(GROUND_Y).shift(LEFT * 2.4)
        self.play(FadeIn(floor), FadeIn(mom), Write(text), run_time=1)
        walk(self, mom, RIGHT * 2.4)
        self.play(mom.change(pose="carry", expression="happy"), run_time=0.5)
        baby = baby_figure(scale=0.8, expression="sleep").move_to(mom.carry_point())
        self.play(FadeIn(baby, scale=0.6), run_time=0.6)
        rock = VGroup(mom, baby)
        for a in (6, -12, 6):
            self.play(Rotate(rock, a * DEGREES, about_point=mom.get_bottom()), run_time=0.5)
        float_hearts(self, n=4, y_from=1.5, rise=2.5, spread=1.2, run_time=1.2)
        self.play(FadeOut(VGroup(mom, baby, text)), run_time=0.5)

        # 3. Changing the diaper (11-17 s)
        text = caption("Belajar sabar, satu per satu...", color=pal["text"], size=42)
        mat = table(2.0).align_to([0, GROUND_Y, 0], DOWN).shift(LEFT * 1.0)
        mom = mom_figure(scale=2.0, facing=-1, expression="surprised").stand_on(GROUND_Y)
        mom.shift(RIGHT * 2.6)
        baby = baby_figure(scale=0.75, expression="cry").rotate(-PI / 2)
        baby.next_to(mat, UP, buff=0.05)
        diaper = RoundedRectangle(width=1.0, height=0.65, corner_radius=0.15, color=DIAPER,
                                  fill_opacity=0.9, stroke_width=3).move_to(mom.hand())
        self.play(FadeIn(mat), FadeIn(mom), FadeIn(baby), Write(text), run_time=1)
        q = emote("?", mom)
        self.play(FadeIn(q, shift=DOWN * 0.2), run_time=0.4)
        tremble(self, baby, duration=0.8)
        self.play(FadeOut(q), mom.change(pose="point", expression="neutral"), run_time=0.5)
        diaper.move_to(mom.hand())
        self.play(FadeIn(diaper), run_time=0.3)
        self.play(diaper.animate.move_to(baby.get_center() + RIGHT * 0.15), run_time=0.8)
        self.play(baby.change(expression="happy"), mom.change(pose="cheer", expression="laugh"),
                  run_time=0.5)
        self.wait(0.6)
        self.play(FadeOut(VGroup(mat, mom, baby, diaper, text)), run_time=0.5)

        # 4. Feeding (17-24 s)
        text = caption("Setiap momen begitu berharga...", color=pal["text"], size=42)
        c = chair(2.0).align_to([0, GROUND_Y, 0], DOWN).shift(LEFT * 0.5)
        mom = mom_figure(scale=2.0, pose="carry")
        sit_on(mom, c)
        baby = baby_figure(scale=0.75).move_to(mom.carry_point())
        milk = bottle(2.0).rotate(-PI / 4).next_to(baby.head_center(), RIGHT, buff=0.05)
        self.play(FadeIn(c), FadeIn(mom), FadeIn(baby), Write(text), run_time=1.2)
        self.play(FadeIn(milk, shift=LEFT * 0.3), run_time=0.6)
        for _ in range(2):
            self.play(milk.animate.shift(LEFT * 0.08 + DOWN * 0.04), run_time=0.5)
            self.play(milk.animate.shift(RIGHT * 0.08 + UP * 0.04), run_time=0.5)
        b = speech_bubble("Pinter anak Ibu", mom)
        self.play(FadeIn(b), run_time=0.4)
        talk(self, mom, 1.2)
        self.play(FadeOut(VGroup(c, mom, baby, milk, b, text, floor)), run_time=0.5)

        # 5. Baby smiles: climax (24-32 s)
        text = caption("Nikmatnya... mengurus anak", color=COLORS["mom"], size=50, bold=True)
        big = baby_figure(scale=2.6, expression="neutral").move_to(DOWN * 0.5)
        self.play(FadeIn(big, scale=0.8), run_time=0.8)
        self.play(big.change(expression="laugh", pose="cheer"), Write(text), run_time=1.2)
        float_hearts(self, n=8, y_from=-4.0, rise=6.0, run_time=2.0)
        self.wait(0.5)
        self.play(FadeOut(VGroup(big, text)), run_time=0.5)

        # 6. Closing (32-38 s)
        closing = caption("Karena setiap anak\nadalah anugerah", color=COLORS["mom"],
                          size=56, bold=True, y=0.0)
        big_heart = heart(UP * 3, 2.0)
        self.play(FadeIn(big_heart, shift=DOWN * 0.3), run_time=0.8)
        self.play(Write(closing), run_time=2)
        self.wait(1)
        self.play(FadeOut(VGroup(closing, big_heart)), run_time=1)
        self.wait(0.5)
