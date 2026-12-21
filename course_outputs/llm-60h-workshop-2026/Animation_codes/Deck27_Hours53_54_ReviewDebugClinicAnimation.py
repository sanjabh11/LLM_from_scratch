from manim import *
import numpy as np


class ReviewDebugClinicAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: readiness board with gaps
        title = Text("Readiness Review to Debug Clinic Gate", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        board = RoundedRectangle(width=5.0, height=2.2, corner_radius=0.12, color=BLUE_B)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("retrieval: pass", color=GREEN).scale(0.21),
            Text("agent: pass", color=GREEN).scale(0.21),
            Text("security: gap", color=RED).scale(0.21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(board)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 2: triage routing
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        intake = RoundedRectangle(width=2.4, height=0.72, corner_radius=0.1, color=ORANGE).shift(LEFT * 3.9)
        p1 = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=RED).shift(LEFT * 1.2 + UP * 0.8)
        p2 = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=YELLOW_B).shift(LEFT * 1.2)
        p3 = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=TEAL_B).shift(LEFT * 1.2 + DOWN * 0.8)
        self.play(FadeIn(intake, p1, p2, p3), run_time=0.9)
        self.play(
            Write(Text("issue intake", color=ORANGE).scale(0.2).move_to(intake)),
            Write(Text("critical", color=RED).scale(0.2).move_to(p1)),
            Write(Text("high", color=YELLOW_B).scale(0.2).move_to(p2)),
            Write(Text("medium", color=TEAL_B).scale(0.2).move_to(p3)),
            run_time=0.9,
        )
        self.play(Create(Arrow(intake.get_right(), p1.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(intake.get_right(), p2.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(intake.get_right(), p3.get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 3: fix and regression checks
        fix = RoundedRectangle(width=2.6, height=0.72, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.2 + UP * 0.5)
        reg = RoundedRectangle(width=2.6, height=0.72, corner_radius=0.1, color=PURPLE).shift(RIGHT * 2.2 + DOWN * 0.5)
        self.play(FadeIn(fix, reg), run_time=0.8)
        self.play(
            Write(Text("apply fix", color=GREEN).scale(0.2).move_to(fix)),
            Write(Text("regression test", color=PURPLE).scale(0.2).move_to(reg)),
            run_time=0.8,
        )
        self.play(Create(Arrow(p1.get_right(), fix.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(fix.get_bottom(), reg.get_top(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 4: residual risk handling
        self.play(FadeOut(VGroup(intake, p1, p2, p3, fix, reg, *self.mobjects[1:])), run_time=0.8)
        resolved = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        scoped = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=ORANGE).shift(RIGHT * 2.5)
        self.play(FadeIn(resolved, scoped), run_time=0.9)
        self.play(
            Write(Text("resolved", color=GREEN).scale(0.22).move_to(resolved)),
            Write(Text("scope down", color=ORANGE).scale(0.22).move_to(scoped)),
            run_time=0.8,
        )
        self.wait(0.5)

        # Scene 5: final capstone gate
        self.play(FadeOut(VGroup(resolved, scoped, *self.mobjects[1:])), run_time=0.8)
        gate = RoundedRectangle(width=3.2, height=0.84, corner_radius=0.1, color=GREEN)
        nextd = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(DOWN * 1.5)
        self.play(FadeIn(gate, nextd), run_time=0.9)
        self.play(
            Write(Text("Day 10 readiness gate", color=GREEN).scale(0.24).move_to(gate)),
            Write(Text("capstone kickoff", color=BLUE).scale(0.22).move_to(nextd)),
            run_time=0.9,
        )
        self.play(Create(Arrow(gate.get_bottom(), nextd.get_top(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 9 review complete", color=WHITE).scale(0.25).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
