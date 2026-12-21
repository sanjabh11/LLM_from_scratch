from manim import *
import numpy as np


class SFTLoRAUnslothAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Full FT -> LoRA -> QLoRA path
        title = Text("SFT Efficiency Path", color=WHITE).scale(0.58).to_edge(UP)
        full = RoundedRectangle(width=2.2, height=0.75, corner_radius=0.1, color=RED)
        lora = RoundedRectangle(width=2.2, height=0.75, corner_radius=0.1, color=TEAL).shift(RIGHT * 3.0)
        qlora = RoundedRectangle(width=2.2, height=0.75, corner_radius=0.1, color=PURPLE).shift(RIGHT * 6.0)
        group = VGroup(full, lora, qlora).move_to(ORIGIN + LEFT * 2.8 + UP * 0.7)

        labels = VGroup(
            Text("Full FT", color=RED).scale(0.28).move_to(full),
            Text("LoRA", color=TEAL).scale(0.28).move_to(lora),
            Text("QLoRA", color=PURPLE).scale(0.28).move_to(qlora),
        )
        arrows = VGroup(
            Arrow(full.get_right(), lora.get_left(), buff=0.1, color=GRAY_B),
            Arrow(lora.get_right(), qlora.get_left(), buff=0.1, color=GRAY_B),
        )
        mem_txt = VGroup(
            Text("High memory", color=RED).scale(0.24).next_to(full, DOWN, buff=0.12),
            Text("Low trainable params", color=TEAL).scale(0.22).next_to(lora, DOWN, buff=0.12),
            Text("Quantized + adapters", color=PURPLE).scale(0.22).next_to(qlora, DOWN, buff=0.12),
        )
        self.play(Write(title), run_time=0.8)
        self.play(FadeIn(group), Write(labels), run_time=1.1)
        self.play(Create(arrows), Write(mem_txt), run_time=1.0)
        self.wait(0.7)

        # Scene 2: LoRA low-rank update intuition
        self.play(FadeOut(VGroup(group, labels, arrows, mem_txt)), run_time=0.7)
        base_w = RoundedRectangle(width=2.5, height=1.2, corner_radius=0.1, color=BLUE).shift(LEFT * 3.4 + UP * 0.2)
        a_mat = RoundedRectangle(width=1.6, height=0.75, corner_radius=0.08, color=YELLOW).shift(LEFT * 0.6 + UP * 0.8)
        b_mat = RoundedRectangle(width=1.6, height=0.75, corner_radius=0.08, color=GREEN).shift(LEFT * 0.6 + DOWN * 0.4)
        out_w = RoundedRectangle(width=2.4, height=1.1, corner_radius=0.1, color=TEAL).shift(RIGHT * 2.8 + UP * 0.2)

        self.play(FadeIn(base_w), Write(Text("Frozen W", color=BLUE).scale(0.28).move_to(base_w)), run_time=0.8)
        self.play(FadeIn(a_mat, b_mat), run_time=0.9)
        self.play(
            Write(Text("A", color=YELLOW).scale(0.3).move_to(a_mat)),
            Write(Text("B", color=GREEN).scale(0.3).move_to(b_mat)),
            run_time=0.7,
        )
        self.play(
            Create(Arrow(base_w.get_right(), out_w.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(a_mat.get_right(), out_w.get_left(), buff=0.08, color=YELLOW_B)),
            Create(Arrow(b_mat.get_right(), out_w.get_left(), buff=0.08, color=GREEN_B)),
            FadeIn(out_w),
            run_time=1.0,
        )
        self.play(Write(Text("W + BA", color=TEAL).scale(0.3).move_to(out_w)), run_time=0.7)
        self.wait(0.7)

        # Scene 3: Runtime preflight gates
        self.play(FadeOut(VGroup(base_w, a_mat, b_mat, out_w, *self.mobjects[1:])), run_time=0.7)
        g1 = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=BLUE).shift(LEFT * 3.2 + UP * 0.8)
        g2 = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=TEAL).shift(LEFT * 0.4 + UP * 0.8)
        g3 = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=PURPLE).shift(RIGHT * 2.4 + UP * 0.8)
        g4 = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=GREEN).shift(RIGHT * 5.2 + UP * 0.8)
        gates = VGroup(g1, g2, g3, g4).scale(0.9)
        texts = VGroup(
            Text("GPU?", color=BLUE).scale(0.26).move_to(g1),
            Text("VRAM?", color=TEAL).scale(0.26).move_to(g2),
            Text("Packages?", color=PURPLE).scale(0.24).move_to(g3),
            Text("Load test", color=GREEN).scale(0.24).move_to(g4),
        )
        self.play(FadeIn(gates), Write(texts), run_time=1.0)
        self.play(Create(VGroup(*[Arrow(gates[i].get_right(), gates[i + 1].get_left(), buff=0.08, color=GRAY_B) for i in range(3)])), run_time=0.8)
        self.wait(0.6)

        # Scene 4: Fallback branch
        primary = RoundedRectangle(width=2.8, height=0.85, corner_radius=0.1, color=GREEN).shift(LEFT * 1.8 + DOWN * 1.0)
        fallback = RoundedRectangle(width=2.8, height=0.85, corner_radius=0.1, color=ORANGE).shift(RIGHT * 2.0 + DOWN * 1.0)
        self.play(FadeIn(primary, fallback), run_time=0.8)
        self.play(
            Write(Text("Unsloth path", color=GREEN).scale(0.26).move_to(primary)),
            Write(Text("Transformers fallback", color=ORANGE).scale(0.22).move_to(fallback)),
            run_time=0.9,
        )
        self.play(
            Create(Arrow(g2.get_bottom(), primary.get_top(), buff=0.08, color=GREEN_B)),
            Create(Arrow(g2.get_bottom(), fallback.get_top(), buff=0.08, color=ORANGE)),
            run_time=0.9,
        )
        self.wait(0.7)

        # Scene 5: Successful smoke generation
        self.play(FadeOut(VGroup(gates, texts, primary, fallback, *self.mobjects[1:])), run_time=0.7)
        prompt = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=BLUE).shift(LEFT * 3.2)
        model = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=TEAL)
        output = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.1, color=GREEN).shift(RIGHT * 3.2)
        self.play(FadeIn(prompt, model, output), run_time=0.8)
        self.play(
            Write(Text("Prompt", color=BLUE).scale(0.27).move_to(prompt)),
            Write(Text("Model", color=TEAL).scale(0.27).move_to(model)),
            Write(Text("Valid Output", color=GREEN).scale(0.24).move_to(output)),
            run_time=0.8,
        )
        self.play(Create(Arrow(prompt.get_right(), model.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(model.get_right(), output.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.play(Write(Text("Day 3 setup complete", color=WHITE).scale(0.3).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
