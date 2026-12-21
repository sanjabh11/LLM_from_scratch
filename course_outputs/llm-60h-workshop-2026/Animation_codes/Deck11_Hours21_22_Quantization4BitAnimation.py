from manim import *
import numpy as np


class Quantization4BitAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: precision ladder
        title = Text("From FP16 Weights to 4-bit Runtime", color=WHITE).scale(0.54).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        ladder = VGroup(
            RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, color=BLUE_B),
            RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, color=TEAL_B),
            RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, color=GREEN_B),
            RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, color=YELLOW_B),
            RoundedRectangle(width=1.6, height=0.62, corner_radius=0.08, color=ORANGE),
        ).arrange(RIGHT, buff=0.24).shift(UP * 0.4)
        labels = ["FP32", "FP16", "BF16", "INT8", "INT4"]

        self.play(FadeIn(ladder), run_time=0.9)
        self.play(*[Write(Text(t, color=WHITE).scale(0.22).move_to(b)) for t, b in zip(labels, ladder)], run_time=1.0)
        self.play(*[Create(Arrow(ladder[i].get_right(), ladder[i + 1].get_left(), buff=0.08, color=GRAY_B)) for i in range(4)], run_time=0.9)
        self.wait(0.5)

        # Scene 2: memory shrink visual
        bars = VGroup(
            Rectangle(width=0.9, height=2.3, color=BLUE_B),
            Rectangle(width=0.9, height=1.4, color=YELLOW_B),
            Rectangle(width=0.9, height=0.8, color=ORANGE),
        ).arrange(RIGHT, buff=0.55).shift(DOWN * 1.4)
        self.play(FadeIn(bars), run_time=0.8)
        self.play(
            Write(Text("FP16", color=BLUE_B).scale(0.2).next_to(bars[0], DOWN, buff=0.06)),
            Write(Text("INT8", color=YELLOW_B).scale(0.2).next_to(bars[1], DOWN, buff=0.06)),
            Write(Text("INT4", color=ORANGE).scale(0.2).next_to(bars[2], DOWN, buff=0.06)),
            run_time=0.8,
        )
        self.play(Write(Text("Memory footprint decreases", color=WHITE).scale(0.22).next_to(bars, UP, buff=0.1)), run_time=0.7)
        self.wait(0.5)

        # Scene 3: baseline vs quantized metric board
        self.play(FadeOut(VGroup(ladder, bars, *self.mobjects[1:])), run_time=0.8)
        left = RoundedRectangle(width=2.7, height=1.8, corner_radius=0.1, color=BLUE).shift(LEFT * 2.5)
        right = RoundedRectangle(width=2.7, height=1.8, corner_radius=0.1, color=ORANGE).shift(RIGHT * 2.5)
        self.play(FadeIn(left, right), run_time=0.8)
        self.play(
            Write(Text("FP16", color=BLUE).scale(0.24).move_to(left).shift(UP * 0.55)),
            Write(Text("INT4", color=ORANGE).scale(0.24).move_to(right).shift(UP * 0.55)),
            run_time=0.8,
        )
        metrics_left = Text("tok/s: 22\nlat: 1.8s\nscore: 71.2", color=WHITE).scale(0.2).move_to(left).shift(DOWN * 0.12)
        metrics_right = Text("tok/s: 38\nlat: 1.1s\nscore: 69.9", color=WHITE).scale(0.2).move_to(right).shift(DOWN * 0.12)
        self.play(Write(metrics_left), Write(metrics_right), run_time=1.0)
        self.wait(0.5)

        # Scene 4: quality drift alert + checks
        drift = RoundedRectangle(width=2.7, height=0.68, corner_radius=0.1, color=RED).shift(DOWN * 1.8)
        checks = VGroup(
            RoundedRectangle(width=1.8, height=0.56, corner_radius=0.08, color=TEAL).shift(LEFT * 2.1 + DOWN * 0.75),
            RoundedRectangle(width=1.8, height=0.56, corner_radius=0.08, color=GREEN).shift(RIGHT * 2.1 + DOWN * 0.75),
        )
        self.play(FadeIn(drift, checks), run_time=0.8)
        self.play(
            Write(Text("Quality drift?", color=RED).scale(0.24).move_to(drift)),
            Write(Text("fixed prompt test", color=TEAL).scale(0.18).move_to(checks[0])),
            Write(Text("error bucket audit", color=GREEN).scale(0.18).move_to(checks[1])),
            run_time=0.9,
        )
        self.play(*[Indicate(obj, color=YELLOW) for obj in [drift, checks[0], checks[1]]], run_time=0.8)
        self.wait(0.5)

        # Scene 5: ship or reject gate
        self.play(FadeOut(VGroup(left, right, metrics_left, metrics_right, drift, checks, *self.mobjects[1:])), run_time=0.8)
        gate = RoundedRectangle(width=3.2, height=0.9, corner_radius=0.1, color=GREEN)
        keep = RoundedRectangle(width=2.2, height=0.64, corner_radius=0.08, color=GREEN_B).shift(LEFT * 2.8 + DOWN * 1.2)
        reject = RoundedRectangle(width=2.2, height=0.64, corner_radius=0.08, color=RED_B).shift(RIGHT * 2.8 + DOWN * 1.2)
        self.play(FadeIn(gate, keep, reject), run_time=0.9)
        self.play(
            Write(Text("Threshold Gate", color=GREEN).scale(0.26).move_to(gate)),
            Write(Text("Ship", color=GREEN_B).scale(0.24).move_to(keep)),
            Write(Text("Revert", color=RED_B).scale(0.24).move_to(reject)),
            run_time=0.9,
        )
        self.play(Create(Arrow(gate.get_bottom(), keep.get_top(), buff=0.08, color=GREEN_B)), Create(Arrow(gate.get_bottom(), reject.get_top(), buff=0.08, color=RED_B)), run_time=0.8)
        self.play(Write(Text("Day 4 quantization decision complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
