from manim import *
import numpy as np


class InferenceVLLMAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: bottlenecks under load
        title = Text("Inference Bottlenecks to vLLM Tuning Gate", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        load = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 4.0)
        comp = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=RED).shift(LEFT * 1.3 + UP * 0.6)
        mem = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=ORANGE).shift(LEFT * 1.3 + DOWN * 0.6)
        self.play(FadeIn(load, comp, mem), run_time=0.9)
        self.play(
            Write(Text("request load", color=BLUE).scale(0.2).move_to(load)),
            Write(Text("compute", color=RED).scale(0.22).move_to(comp)),
            Write(Text("memory", color=ORANGE).scale(0.22).move_to(mem)),
            run_time=0.9,
        )
        self.play(Create(Arrow(load.get_right(), comp.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(load.get_right(), mem.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: KV cache + batching controls
        kv = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=TEAL).shift(RIGHT * 1.6 + UP * 0.5)
        batch = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=PURPLE).shift(RIGHT * 1.6 + DOWN * 0.5)
        self.play(FadeIn(kv, batch), run_time=0.8)
        self.play(
            Write(Text("KV cache", color=TEAL).scale(0.22).move_to(kv)),
            Write(Text("batch policy", color=PURPLE).scale(0.2).move_to(batch)),
            run_time=0.8,
        )
        self.play(Create(Arrow(comp.get_right(), kv.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(mem.get_right(), batch.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: vLLM profile board
        self.play(FadeOut(VGroup(load, comp, mem, kv, batch, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=5.0, height=2.2, corner_radius=0.12, color=BLUE_B)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("TTFT: 1.2s", color=WHITE).scale(0.22),
            Text("tok/s: 42", color=TEAL_B).scale(0.22),
            Text("p95: 2.8s", color=ORANGE).scale(0.22),
            Text("GPU util: 86%", color=GREEN_B).scale(0.22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(board)
        self.play(Write(rows), run_time=1.0)
        self.wait(0.5)

        # Scene 4: tuning iterations update curves
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 60, 10], x_length=4.6, y_length=2.4, axis_config={"color": GRAY_B})
        axes.shift(LEFT * 1.4)
        curve_a = axes.plot(lambda x: 28 + 3 * x, x_range=[0, 6], color=ORANGE)
        curve_b = axes.plot(lambda x: 30 + 5 * x, x_range=[0, 6], color=GREEN)
        self.play(Create(axes), Create(curve_a), Create(curve_b), run_time=1.2)
        self.play(Write(Text("tuning improves throughput", color=GREEN).scale(0.2).next_to(axes, RIGHT, buff=0.1)), run_time=0.7)
        self.wait(0.5)

        # Scene 5: performance gate
        self.play(FadeOut(VGroup(axes, curve_a, curve_b, *self.mobjects[1:])), run_time=0.8)
        base = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=ORANGE).shift(LEFT * 2.5)
        gate = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.5)
        self.play(FadeIn(base, gate), run_time=0.9)
        self.play(
            Write(Text("baseline", color=ORANGE).scale(0.22).move_to(base)),
            Write(Text("deploy-ready", color=GREEN).scale(0.22).move_to(gate)),
            run_time=0.8,
        )
        self.play(Create(Arrow(base.get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 8 inference optimized", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
