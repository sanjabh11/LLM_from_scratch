from manim import *
import numpy as np


class APIPromptingAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: request schema -> endpoint -> response
        title = Text("API Call to Prompt Policy Gate", color=WHITE).scale(0.52).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        req = RoundedRectangle(width=2.3, height=0.74, corner_radius=0.1, color=BLUE).shift(LEFT * 3.8)
        api = RoundedRectangle(width=2.3, height=0.74, corner_radius=0.1, color=TEAL)
        res = RoundedRectangle(width=2.3, height=0.74, corner_radius=0.1, color=GREEN).shift(RIGHT * 3.8)
        self.play(FadeIn(req, api, res), run_time=0.9)
        self.play(
            Write(Text("request", color=BLUE).scale(0.24).move_to(req)),
            Write(Text("endpoint", color=TEAL).scale(0.24).move_to(api)),
            Write(Text("response", color=GREEN).scale(0.24).move_to(res)),
            run_time=0.9,
        )
        self.play(Create(Arrow(req.get_right(), api.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(api.get_right(), res.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: retry/rate-limit + validation layer
        retry = RoundedRectangle(width=2.5, height=0.66, corner_radius=0.08, color=ORANGE).shift(LEFT * 2.0 + DOWN * 1.5)
        valid = RoundedRectangle(width=2.5, height=0.66, corner_radius=0.08, color=PURPLE).shift(RIGHT * 2.0 + DOWN * 1.5)
        self.play(FadeIn(retry, valid), run_time=0.8)
        self.play(
            Write(Text("retry/backoff", color=ORANGE).scale(0.21).move_to(retry)),
            Write(Text("schema guard", color=PURPLE).scale(0.21).move_to(valid)),
            run_time=0.8,
        )
        self.play(Create(Arrow(api.get_bottom(), retry.get_top(), buff=0.08, color=ORANGE)), Create(Arrow(res.get_bottom(), valid.get_top(), buff=0.08, color=PURPLE)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: zero-shot vs few-shot
        self.play(FadeOut(VGroup(req, api, res, retry, valid, *self.mobjects[1:])), run_time=0.8)
        zero = RoundedRectangle(width=2.8, height=1.5, corner_radius=0.1, color=BLUE_B).shift(LEFT * 2.6)
        few = RoundedRectangle(width=2.8, height=1.5, corner_radius=0.1, color=TEAL_B).shift(RIGHT * 2.6)
        self.play(FadeIn(zero, few), run_time=0.9)
        self.play(
            Write(Text("Zero-shot", color=BLUE_B).scale(0.24).move_to(zero).shift(UP * 0.45)),
            Write(Text("Few-shot", color=TEAL_B).scale(0.24).move_to(few).shift(UP * 0.45)),
            run_time=0.8,
        )
        self.play(
            Write(Text("format: 0.71", color=WHITE).scale(0.2).move_to(zero).shift(DOWN * 0.1)),
            Write(Text("format: 0.84", color=WHITE).scale(0.2).move_to(few).shift(DOWN * 0.1)),
            run_time=0.8,
        )
        self.wait(0.5)

        # Scene 4: ReAct reason-act-observe loop
        self.play(FadeOut(VGroup(zero, few, *self.mobjects[1:])), run_time=0.8)
        nodes = VGroup(
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=YELLOW_B),
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=ORANGE),
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=GREEN_B),
        ).arrange(RIGHT, buff=0.35)
        labels = ["Reason", "Act", "Observe"]
        self.play(FadeIn(nodes), run_time=0.8)
        self.play(*[Write(Text(t, color=WHITE).scale(0.22).move_to(b)) for t, b in zip(labels, nodes)], run_time=0.9)
        self.play(Create(Arrow(nodes[0].get_right(), nodes[1].get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(nodes[1].get_right(), nodes[2].get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(nodes[2].get_top(), nodes[0].get_top(), buff=1.4, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 5: policy gate selects prompt strategy
        self.play(FadeOut(VGroup(nodes, *self.mobjects[1:])), run_time=0.8)
        variants = VGroup(
            RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=BLUE_B),
            RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=TEAL_B),
            RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=YELLOW_B),
        ).arrange(DOWN, buff=0.24).shift(LEFT * 2.2)
        gate = RoundedRectangle(width=2.8, height=0.84, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.7)
        self.play(FadeIn(variants, gate), run_time=0.9)
        self.play(
            Write(Text("zero", color=BLUE_B).scale(0.2).move_to(variants[0])),
            Write(Text("few", color=TEAL_B).scale(0.2).move_to(variants[1])),
            Write(Text("ReAct", color=YELLOW_B).scale(0.2).move_to(variants[2])),
            Write(Text("policy gate", color=GREEN).scale(0.24).move_to(gate)),
            run_time=0.9,
        )
        self.play(Create(Arrow(variants[1].get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 6 API/prompt stack ready", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
