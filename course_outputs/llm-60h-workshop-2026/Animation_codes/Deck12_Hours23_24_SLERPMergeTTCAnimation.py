from manim import *
import numpy as np


class SLERPMergeTTCAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: checkpoint vectors + slerp path
        title = Text("SLERP Merge to Test-Time Compute Decision", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-2.5, 2.5, 1],
            x_length=7.0,
            y_length=4.0,
            background_line_style={"stroke_color": GRAY_E, "stroke_opacity": 0.25, "stroke_width": 1},
        ).shift(LEFT * 0.3 + DOWN * 0.1)
        a = Dot(plane.c2p(-2.6, -0.8), color=BLUE)
        b = Dot(plane.c2p(2.8, 1.0), color=TEAL)
        arc = ArcBetweenPoints(a.get_center(), b.get_center(), angle=0.55, color=YELLOW)

        self.play(FadeIn(plane), run_time=0.8)
        self.play(FadeIn(a, b), run_time=0.7)
        self.play(Write(Text("Model A", color=BLUE).scale(0.2).next_to(a, LEFT, buff=0.08)), Write(Text("Model B", color=TEAL).scale(0.2).next_to(b, RIGHT, buff=0.08)), run_time=0.8)
        self.play(Create(arc), Write(Text("SLERP path", color=YELLOW).scale(0.2).next_to(arc, UP, buff=0.06)), run_time=0.9)
        self.wait(0.5)

        # Scene 2: candidate generation at merge ratios
        c1 = Dot(arc.point_from_proportion(0.3), color=PURPLE_B)
        c2 = Dot(arc.point_from_proportion(0.6), color=GREEN_B)
        self.play(FadeIn(c1, c2), run_time=0.7)
        self.play(
            Write(Text("cand A", color=PURPLE_B).scale(0.2).next_to(c1, DOWN, buff=0.05)),
            Write(Text("cand B", color=GREEN_B).scale(0.2).next_to(c2, DOWN, buff=0.05)),
            run_time=0.8,
        )
        self.wait(0.5)

        # Scene 3: comparison board
        self.play(FadeOut(VGroup(plane, a, b, arc, c1, c2, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=6.2, height=2.4, corner_radius=0.12, color=BLUE_B)
        col_a = RoundedRectangle(width=2.6, height=1.6, corner_radius=0.1, color=PURPLE_B).shift(LEFT * 1.6)
        col_b = RoundedRectangle(width=2.6, height=1.6, corner_radius=0.1, color=GREEN_B).shift(RIGHT * 1.6)
        self.play(FadeIn(board, col_a, col_b), run_time=0.9)
        self.play(
            Write(Text("Candidate A", color=PURPLE_B).scale(0.22).move_to(col_a).shift(UP * 0.45)),
            Write(Text("Candidate B", color=GREEN_B).scale(0.22).move_to(col_b).shift(UP * 0.45)),
            run_time=0.8,
        )
        stats_a = Text("quality 70.8\nlat 1.4s\nfails 9", color=WHITE).scale(0.19).move_to(col_a).shift(DOWN * 0.2)
        stats_b = Text("quality 71.6\nlat 1.6s\nfails 7", color=WHITE).scale(0.19).move_to(col_b).shift(DOWN * 0.2)
        self.play(Write(stats_a), Write(stats_b), run_time=1.0)
        self.wait(0.5)

        # Scene 4: TTC reranking overlay
        ttc = RoundedRectangle(width=3.2, height=0.72, corner_radius=0.1, color=ORANGE).shift(DOWN * 1.8)
        self.play(FadeIn(ttc), run_time=0.8)
        self.play(Write(Text("TTC rerank: +0.4 quality", color=ORANGE).scale(0.22).move_to(ttc)), run_time=0.8)
        curve_axes = Axes(x_range=[0, 10, 2], y_range=[0, 1.4, 0.2], x_length=2.6, y_length=1.2, axis_config={"color": GRAY_B}).shift(RIGHT * 3.3 + DOWN * 0.4)
        quality_curve = curve_axes.plot(lambda x: 0.9 + 0.4 * (1 - np.exp(-x / 4)), x_range=[0, 10], color=ORANGE)
        self.play(Create(curve_axes), Create(quality_curve), run_time=0.9)
        self.wait(0.5)

        # Scene 5: deploy candidate or fallback routing
        self.play(FadeOut(VGroup(board, col_a, col_b, stats_a, stats_b, ttc, curve_axes, quality_curve, *self.mobjects[1:])), run_time=0.8)
        gate = RoundedRectangle(width=3.4, height=0.9, corner_radius=0.1, color=GREEN).shift(UP * 0.35)
        deploy = RoundedRectangle(width=2.7, height=0.7, corner_radius=0.1, color=GREEN_B).shift(LEFT * 2.3 + DOWN * 1.1)
        fallback = RoundedRectangle(width=2.7, height=0.7, corner_radius=0.1, color=RED_B).shift(RIGHT * 2.3 + DOWN * 1.1)
        self.play(FadeIn(gate, deploy, fallback), run_time=0.9)
        self.play(
            Write(Text("Decision Gate", color=GREEN).scale(0.25).move_to(gate)),
            Write(Text("Deploy best merge", color=GREEN_B).scale(0.2).move_to(deploy)),
            Write(Text("Task routing fallback", color=RED_B).scale(0.2).move_to(fallback)),
            run_time=0.9,
        )
        self.play(Create(Arrow(gate.get_bottom(), deploy.get_top(), buff=0.08, color=GREEN_B)), Create(Arrow(gate.get_bottom(), fallback.get_top(), buff=0.08, color=RED_B)), run_time=0.8)
        self.play(Write(Text("Day 4 merge stage complete", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
