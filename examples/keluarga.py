"""Showcase: one family, most library features in ~12 s.

    cd examples && manim -ql keluarga.py Keluarga
"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "templates"))

from manim import *

from stickfig import *

vertical_9_16()

GROUND_Y = -3.0


class Keluarga(Scene):
    def construct(self):
        pal = apply_mood(self, "happy")
        floor = ground(GROUND_Y)
        title = caption("Keluarga Kecil", color=pal["accent"], size=64, bold=True)
        props = VGroup(sun(0.8).move_to([2.2, 4.6, 0]),
                       cloud(0.9).move_to([-2.4, 4.2, 0]),
                       house(0.9).next_to([-3.3, GROUND_Y, 0], UP, buff=0),
                       tree(0.9).next_to([3.2, GROUND_Y, 0], UP, buff=0))
        self.play(FadeIn(floor), FadeIn(props), Write(title), run_time=1.2)

        dad = dad_figure(scale=2.0).stand_on(GROUND_Y).shift(LEFT * 1.4)
        mom = mom_hijab_figure(scale=1.9).stand_on(GROUND_Y).shift(RIGHT * 0.1)
        kid = kid_figure(scale=1.3).stand_on(GROUND_Y).shift(RIGHT * 1.6)
        self.play(LaggedStart(*[FadeIn(f, shift=UP * 0.3) for f in (dad, mom, kid)],
                              lag_ratio=0.3), run_time=1.2)

        wave(self, dad)
        bubble = speech_bubble("Halo semuanya!", fig=mom)
        self.play(FadeIn(bubble), run_time=0.3)
        talk(self, mom, duration=1.4)
        self.play(FadeOut(bubble), run_time=0.3)

        mark = emote("!", kid)
        self.play(kid.change(expression="surprised"), FadeIn(mark), run_time=0.4)
        self.play(FadeOut(mark), run_time=0.2)
        jump(self, kid, height=0.8, times=2)
        self.play(*[f.change(pose="wave", expression="happy") for f in (dad, mom, kid)],
                  run_time=0.5)
        float_hearts(self, n=6, y_from=0.5, rise=3.0, spread=2.5, run_time=1.5)
        self.wait(0.8)
