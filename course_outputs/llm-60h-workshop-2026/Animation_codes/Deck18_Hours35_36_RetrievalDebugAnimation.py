from manim import *
import numpy as np


class RetrievalDebugAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: baseline retrieval metrics gaps
        title = Text("Retrieval Tuning to Debug-Hardened Pipeline", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        axes = Axes(x_range=[0, 10, 2], y_range=[0, 1.0, 0.2], x_length=5.2, y_length=2.4, axis_config={"color": GRAY_B})
        axes.shift(LEFT * 1.2 + UP * 0.1)
        recall = axes.plot(lambda x: 0.25 + 0.03 * x, x_range=[0, 10], color=RED)
        precision = axes.plot(lambda x: 0.62 - 0.03 * x, x_range=[0, 10], color=ORANGE)
        self.play(Create(axes), Create(recall), Create(precision), run_time=1.2)
        self.play(Write(Text("baseline gaps", color=RED).scale(0.22).next_to(axes, RIGHT, buff=0.1)), run_time=0.7)
        self.wait(0.5)

        # Scene 2: tuning knobs improve metrics
        knobs = VGroup(
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=BLUE_B),
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=TEAL_B),
            RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=YELLOW_B),
        ).arrange(RIGHT, buff=0.25).shift(DOWN * 1.7)
        self.play(FadeIn(knobs), run_time=0.8)
        self.play(
            Write(Text("top-k", color=BLUE_B).scale(0.2).move_to(knobs[0])),
            Write(Text("filters", color=TEAL_B).scale(0.2).move_to(knobs[1])),
            Write(Text("rerank", color=YELLOW_B).scale(0.2).move_to(knobs[2])),
            run_time=0.8,
        )
        improved = axes.plot(lambda x: 0.35 + 0.05 * x, x_range=[0, 10], color=GREEN)
        self.play(Create(improved), run_time=0.8)
        self.wait(0.5)

        # Scene 3: failure alerts trigger triage tree
        self.play(FadeOut(VGroup(axes, recall, precision, improved, knobs, *self.mobjects[1:])), run_time=0.8)
        alert = RoundedRectangle(width=2.5, height=0.74, corner_radius=0.1, color=RED).shift(LEFT * 3.8)
        triage = RoundedRectangle(width=2.8, height=1.5, corner_radius=0.1, color=PURPLE).shift(LEFT * 0.1)
        root = VGroup(
            RoundedRectangle(width=2.1, height=0.6, corner_radius=0.08, color=ORANGE).shift(RIGHT * 3.2 + UP * 0.5),
            RoundedRectangle(width=2.1, height=0.6, corner_radius=0.08, color=YELLOW).shift(RIGHT * 3.2 + DOWN * 0.5),
        )
        self.play(FadeIn(alert, triage, root), run_time=0.9)
        self.play(
            Write(Text("alert", color=RED).scale(0.22).move_to(alert)),
            Write(Text("triage tree", color=PURPLE).scale(0.23).move_to(triage)),
            Write(Text("index issue", color=ORANGE).scale(0.19).move_to(root[0])),
            Write(Text("query issue", color=YELLOW).scale(0.19).move_to(root[1])),
            run_time=1.0,
        )
        self.play(Create(Arrow(alert.get_right(), triage.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(triage.get_right(), root[0].get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(triage.get_right(), root[1].get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 4: recovery actions restore targets
        self.play(FadeOut(VGroup(alert, triage, root, *self.mobjects[1:])), run_time=0.8)
        fixes = VGroup(
            RoundedRectangle(width=2.4, height=0.66, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=2.4, height=0.66, corner_radius=0.08, color=GREEN_B),
        ).arrange(DOWN, buff=0.25).shift(LEFT * 1.2)
        targets = RoundedRectangle(width=3.0, height=1.5, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.8)
        self.play(FadeIn(fixes, targets), run_time=0.9)
        self.play(
            Write(Text("patch chunking", color=TEAL).scale(0.2).move_to(fixes[0])),
            Write(Text("adjust rerank", color=GREEN_B).scale(0.2).move_to(fixes[1])),
            Write(Text("recall/latency\nwithin target", color=GREEN).scale(0.22).move_to(targets)),
            run_time=0.9,
        )
        self.play(Create(Arrow(fixes[0].get_right(), targets.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(fixes[1].get_right(), targets.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: readiness gate to core RAG
        self.play(FadeOut(VGroup(fixes, targets, *self.mobjects[1:])), run_time=0.8)
        day6 = RoundedRectangle(width=2.8, height=0.78, corner_radius=0.1, color=BLUE_B).shift(LEFT * 2.8)
        day7 = RoundedRectangle(width=2.8, height=0.78, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.8)
        self.play(FadeIn(day6, day7), run_time=0.9)
        self.play(
            Write(Text("Day 6 hardened", color=BLUE_B).scale(0.22).move_to(day6)),
            Write(Text("Core RAG ready", color=GREEN).scale(0.22).move_to(day7)),
            run_time=0.9,
        )
        self.play(Create(Arrow(day6.get_right(), day7.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Transition to Day 7 complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
