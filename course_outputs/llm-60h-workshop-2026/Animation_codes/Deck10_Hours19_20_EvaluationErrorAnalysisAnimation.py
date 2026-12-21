from manim import *
import numpy as np


class EvaluationErrorAnalysisAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: baseline + tuned checkpoints into eval harness
        title = Text("Evaluation Loop: Benchmark to Error Buckets", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        baseline = RoundedRectangle(width=2.3, height=0.75, corner_radius=0.1, color=BLUE).shift(LEFT * 4.2 + UP * 0.3)
        tuned = RoundedRectangle(width=2.3, height=0.75, corner_radius=0.1, color=TEAL).shift(LEFT * 4.2 + DOWN * 0.9)
        harness = RoundedRectangle(width=2.8, height=1.2, corner_radius=0.12, color=PURPLE).shift(LEFT * 0.6 + DOWN * 0.3)

        self.play(FadeIn(baseline, tuned, harness), run_time=1.0)
        self.play(
            Write(Text("Baseline", color=BLUE).scale(0.24).move_to(baseline)),
            Write(Text("Tuned", color=TEAL).scale(0.24).move_to(tuned)),
            Write(Text("Eval Harness", color=PURPLE).scale(0.26).move_to(harness)),
            run_time=1.0,
        )
        self.play(
            Create(Arrow(baseline.get_right(), harness.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(tuned.get_right(), harness.get_left(), buff=0.08, color=GRAY_B)),
            run_time=0.9,
        )
        self.wait(0.5)

        # Scene 2: metric board comparison
        board = RoundedRectangle(width=4.6, height=2.3, corner_radius=0.12, color=GREEN).shift(RIGHT * 3.0 + DOWN * 0.15)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("EM: +2.1", color=GREEN).scale(0.24),
            Text("F1: +1.4", color=GREEN).scale(0.24),
            Text("Pass@k: +0.8", color=GREEN).scale(0.24),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.18).move_to(board)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 3: failed samples to error buckets
        self.play(FadeOut(VGroup(baseline, tuned, harness, board, rows, *self.mobjects[1:])), run_time=0.8)
        fail_set = RoundedRectangle(width=2.5, height=0.8, corner_radius=0.1, color=RED).shift(LEFT * 3.8)
        buckets = VGroup(
            RoundedRectangle(width=2.3, height=0.65, corner_radius=0.08, color=ORANGE),
            RoundedRectangle(width=2.3, height=0.65, corner_radius=0.08, color=YELLOW),
            RoundedRectangle(width=2.3, height=0.65, corner_radius=0.08, color=RED_B),
        ).arrange(DOWN, buff=0.24).shift(RIGHT * 2.1)
        self.play(FadeIn(fail_set, buckets), run_time=0.9)
        self.play(Write(Text("Failed Items", color=RED).scale(0.24).move_to(fail_set)), run_time=0.7)
        self.play(
            Write(Text("Factual", color=ORANGE).scale(0.22).move_to(buckets[0])),
            Write(Text("Format", color=YELLOW).scale(0.22).move_to(buckets[1])),
            Write(Text("Safety", color=RED_B).scale(0.22).move_to(buckets[2])),
            run_time=0.9,
        )
        self.play(*[Create(Arrow(fail_set.get_right(), b.get_left(), buff=0.08, color=GRAY_B)) for b in buckets], run_time=0.9)
        self.wait(0.5)

        # Scene 4: priority matrix
        self.play(FadeOut(VGroup(fail_set, buckets, *self.mobjects[1:])), run_time=0.8)
        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=5.0,
            y_length=3.2,
            axis_config={"color": GRAY_B},
            tips=False,
        ).shift(LEFT * 1.0 + DOWN * 0.2)
        points = VGroup(
            Dot(axes.c2p(7.5, 8.0), color=RED),
            Dot(axes.c2p(5.2, 5.8), color=ORANGE),
            Dot(axes.c2p(3.0, 4.0), color=TEAL),
        )
        labels = VGroup(
            Text("Top fix", color=RED).scale(0.2).next_to(points[0], UR, buff=0.05),
            Text("Next", color=ORANGE).scale(0.2).next_to(points[1], UR, buff=0.05),
            Text("Later", color=TEAL).scale(0.2).next_to(points[2], UR, buff=0.05),
        )
        self.play(Create(axes), run_time=0.8)
        self.play(FadeIn(points), Write(labels), run_time=0.9)
        self.play(Write(Text("Impact vs Frequency", color=WHITE).scale(0.24).next_to(axes, UP, buff=0.1)), run_time=0.7)
        self.wait(0.5)

        # Scene 5: report artifact with reproducibility hash
        self.play(FadeOut(VGroup(axes, points, labels, *self.mobjects[1:])), run_time=0.8)
        report = RoundedRectangle(width=3.8, height=2.2, corner_radius=0.12, color=BLUE_B)
        hash_box = RoundedRectangle(width=3.4, height=0.62, corner_radius=0.1, color=GREEN).next_to(report, DOWN, buff=0.3)
        self.play(FadeIn(report, hash_box), run_time=0.9)
        self.play(
            Write(Text("eval_report.md", color=BLUE_B).scale(0.28).move_to(report).shift(UP * 0.35)),
            Write(Text("scores + buckets + deltas", color=WHITE).scale(0.2).move_to(report).shift(DOWN * 0.2)),
            run_time=0.9,
        )
        self.play(Write(Text("config_hash: a1b2c3", color=GREEN).scale(0.22).move_to(hash_box)), run_time=0.8)
        self.play(Write(Text("Day 4 eval system ready", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
