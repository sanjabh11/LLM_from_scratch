from manim import *
import numpy as np


class DeploymentHardeningAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Gradio UI to backend
        title = Text("Gradio Deploy Path to Hardening Gate", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        ui = RoundedRectangle(width=2.3, height=0.76, corner_radius=0.1, color=BLUE).shift(LEFT * 3.8)
        backend = RoundedRectangle(width=2.3, height=0.76, corner_radius=0.1, color=TEAL)
        stream = RoundedRectangle(width=2.3, height=0.76, corner_radius=0.1, color=GREEN).shift(RIGHT * 3.8)
        self.play(FadeIn(ui, backend, stream), run_time=0.9)
        self.play(
            Write(Text("Gradio UI", color=BLUE).scale(0.22).move_to(ui)),
            Write(Text("backend", color=TEAL).scale(0.22).move_to(backend)),
            Write(Text("stream", color=GREEN).scale(0.22).move_to(stream)),
            run_time=0.9,
        )
        self.play(Create(Arrow(ui.get_right(), backend.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(backend.get_right(), stream.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: failure signals
        fail_ui = RoundedRectangle(width=2.4, height=0.66, corner_radius=0.08, color=RED).shift(LEFT * 1.5 + DOWN * 1.4)
        fail_rt = RoundedRectangle(width=2.4, height=0.66, corner_radius=0.08, color=ORANGE).shift(RIGHT * 1.5 + DOWN * 1.4)
        self.play(FadeIn(fail_ui, fail_rt), run_time=0.8)
        self.play(
            Write(Text("timeout", color=RED).scale(0.22).move_to(fail_ui)),
            Write(Text("backend 5xx", color=ORANGE).scale(0.2).move_to(fail_rt)),
            run_time=0.8,
        )
        self.play(Create(Arrow(backend.get_bottom(), fail_ui.get_top(), buff=0.08, color=RED_B)), Create(Arrow(backend.get_bottom(), fail_rt.get_top(), buff=0.08, color=ORANGE)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: hardening controls activate
        self.play(FadeOut(VGroup(ui, backend, stream, fail_ui, fail_rt, *self.mobjects[1:])), run_time=0.8)
        controls = VGroup(
            RoundedRectangle(width=2.2, height=0.66, corner_radius=0.08, color=PURPLE),
            RoundedRectangle(width=2.2, height=0.66, corner_radius=0.08, color=YELLOW_B),
            RoundedRectangle(width=2.2, height=0.66, corner_radius=0.08, color=GREEN_B),
        ).arrange(RIGHT, buff=0.28)
        self.play(FadeIn(controls), run_time=0.9)
        self.play(
            Write(Text("retries", color=PURPLE).scale(0.2).move_to(controls[0])),
            Write(Text("timeouts", color=YELLOW_B).scale(0.2).move_to(controls[1])),
            Write(Text("guardrails", color=GREEN_B).scale(0.2).move_to(controls[2])),
            run_time=0.9,
        )
        self.wait(0.5)

        # Scene 4: monitoring board
        self.play(FadeOut(VGroup(controls, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=5.2, height=2.2, corner_radius=0.12, color=BLUE_B)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("errors: down", color=GREEN).scale(0.22),
            Text("p95 latency: stable", color=TEAL_B).scale(0.22),
            Text("uptime: 99.x", color=YELLOW_B).scale(0.22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(board)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 5: deployment readiness gate
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        hard = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        nextd = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(hard, nextd), run_time=0.9)
        self.play(
            Write(Text("hardened", color=GREEN).scale(0.22).move_to(hard)),
            Write(Text("Day 9 infra", color=BLUE).scale(0.22).move_to(nextd)),
            run_time=0.8,
        )
        self.play(Create(Arrow(hard.get_right(), nextd.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 8 deployment complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
