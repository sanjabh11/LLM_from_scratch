from manim import *
import numpy as np


class CapstoneScopeDataAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: capstone objective map and stage gates
        title = Text("Capstone Scope Lock to Dataset Readiness", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        stages = VGroup(
            RoundedRectangle(width=1.9, height=0.66, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=1.9, height=0.66, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=1.9, height=0.66, corner_radius=0.08, color=PURPLE),
            RoundedRectangle(width=1.9, height=0.66, corner_radius=0.08, color=GREEN),
        ).arrange(RIGHT, buff=0.35).shift(UP * 0.55)
        labels = ["Scope", "Data", "Train", "Eval"]

        self.play(FadeIn(stages), run_time=0.9)
        self.play(*[Write(Text(t, color=WHITE).scale(0.22).move_to(b)) for t, b in zip(labels, stages)], run_time=0.9)
        self.play(*[Create(Arrow(stages[i].get_right(), stages[i + 1].get_left(), buff=0.08, color=GRAY_B)) for i in range(3)], run_time=0.8)
        self.wait(0.5)

        # Scene 2: model/resource selection and risk matrix
        model_box = RoundedRectangle(width=2.6, height=0.8, corner_radius=0.1, color=BLUE_B).shift(LEFT * 3.1 + DOWN * 1.0)
        budget_box = RoundedRectangle(width=2.6, height=0.8, corner_radius=0.1, color=TEAL_B).shift(LEFT * 0.1 + DOWN * 1.0)
        risk_box = RoundedRectangle(width=2.6, height=0.8, corner_radius=0.1, color=ORANGE).shift(RIGHT * 2.9 + DOWN * 1.0)
        self.play(FadeIn(model_box, budget_box, risk_box), run_time=0.8)
        self.play(
            Write(Text("Model choice", color=BLUE_B).scale(0.22).move_to(model_box)),
            Write(Text("Resource budget", color=TEAL_B).scale(0.22).move_to(budget_box)),
            Write(Text("Risk matrix", color=ORANGE).scale(0.22).move_to(risk_box)),
            run_time=0.9,
        )
        self.wait(0.5)

        # Scene 3: raw records through formatting and filters
        self.play(FadeOut(VGroup(stages, model_box, budget_box, risk_box, *self.mobjects[1:])), run_time=0.8)
        raw = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=RED).shift(LEFT * 4.0)
        format_step = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=PURPLE).shift(LEFT * 1.3)
        filter_step = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=GREEN).shift(RIGHT * 1.4)
        clean = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=BLUE).shift(RIGHT * 4.1)

        self.play(FadeIn(raw, format_step, filter_step, clean), run_time=0.9)
        self.play(
            Write(Text("Raw records", color=RED).scale(0.2).move_to(raw)),
            Write(Text("Template", color=PURPLE).scale(0.2).move_to(format_step)),
            Write(Text("Quality filter", color=GREEN).scale(0.2).move_to(filter_step)),
            Write(Text("Clean set", color=BLUE).scale(0.2).move_to(clean)),
            run_time=1.0,
        )
        self.play(
            Create(Arrow(raw.get_right(), format_step.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(format_step.get_right(), filter_step.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(filter_step.get_right(), clean.get_left(), buff=0.08, color=GRAY_B)),
            run_time=0.9,
        )
        self.wait(0.5)

        # Scene 4: dataset hash and acceptance gate
        self.play(FadeOut(VGroup(raw, format_step, filter_step, clean, *self.mobjects[1:])), run_time=0.8)
        data_card = RoundedRectangle(width=3.6, height=1.7, corner_radius=0.12, color=BLUE_B)
        hash_box = RoundedRectangle(width=3.2, height=0.58, corner_radius=0.08, color=GREEN).next_to(data_card, DOWN, buff=0.25)
        gate = RoundedRectangle(width=2.7, height=0.72, corner_radius=0.1, color=GREEN_B).shift(RIGHT * 3.5)
        self.play(FadeIn(data_card, hash_box, gate), run_time=0.9)
        self.play(
            Write(Text("dataset_v1.json", color=BLUE_B).scale(0.24).move_to(data_card).shift(UP * 0.3)),
            Write(Text("schema + split + card", color=WHITE).scale(0.19).move_to(data_card).shift(DOWN * 0.22)),
            Write(Text("hash: d5e6f7", color=GREEN).scale(0.2).move_to(hash_box)),
            Write(Text("SFT ready", color=GREEN_B).scale(0.22).move_to(gate)),
            run_time=1.0,
        )
        self.wait(0.5)

        # Scene 5: handoff to SFT stage
        self.play(FadeOut(VGroup(data_card, hash_box, gate, *self.mobjects[1:])), run_time=0.8)
        dataset = RoundedRectangle(width=2.4, height=0.76, corner_radius=0.1, color=BLUE).shift(LEFT * 2.9)
        sft = RoundedRectangle(width=2.4, height=0.76, corner_radius=0.1, color=TEAL).shift(RIGHT * 0.1)
        output = RoundedRectangle(width=2.4, height=0.76, corner_radius=0.1, color=GREEN).shift(RIGHT * 3.1)
        self.play(FadeIn(dataset, sft, output), run_time=0.9)
        self.play(
            Write(Text("Dataset", color=BLUE).scale(0.24).move_to(dataset)),
            Write(Text("SFT stage", color=TEAL).scale(0.24).move_to(sft)),
            Write(Text("Checkpoint", color=GREEN).scale(0.22).move_to(output)),
            run_time=0.9,
        )
        self.play(Create(Arrow(dataset.get_right(), sft.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(sft.get_right(), output.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.play(Write(Text("Day 5 kickoff complete", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
