from manim import *
import numpy as np


class PretrainingPipelineAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        title = Text("Pretraining Data to Stable Training", color=WHITE).scale(0.56).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # Scene 1: ingest and normalize
        src = VGroup(*[Square(side_length=0.42, color=BLUE_C) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.08).shift(LEFT * 4.0)
        ingest = RoundedRectangle(width=2.4, height=0.75, corner_radius=0.08, color=TEAL).shift(LEFT * 1.2)
        ing_t = Text("Ingest + Normalize", color=TEAL).scale(0.25).move_to(ingest)
        self.play(FadeIn(src), FadeIn(ingest), Write(ing_t), run_time=1.0)
        self.play(Create(Arrow(src.get_right(), ingest.get_left(), buff=0.1, color=GRAY_B)), run_time=0.7)

        # Scene 2: dedup + safety filters
        dedup = RoundedRectangle(width=2.1, height=0.68, corner_radius=0.08, color=PURPLE).shift(RIGHT * 1.5 + UP * 0.55)
        safe = RoundedRectangle(width=2.1, height=0.68, corner_radius=0.08, color=GREEN).shift(RIGHT * 1.5 + DOWN * 0.55)
        d_t = Text("Dedup", color=PURPLE).scale(0.25).move_to(dedup)
        s_t = Text("Safety Filter", color=GREEN).scale(0.24).move_to(safe)
        self.play(FadeIn(dedup, safe), Write(d_t), Write(s_t), run_time=0.9)
        self.play(
            Create(Arrow(ingest.get_right(), dedup.get_left(), buff=0.1, color=GRAY_B)),
            Create(Arrow(ingest.get_right(), safe.get_left(), buff=0.1, color=GRAY_B)),
            run_time=0.8,
        )

        # Scene 3: distributed shards to trainer
        self.play(FadeOut(src), run_time=0.5)
        shards = VGroup(*[RoundedRectangle(width=1.1, height=0.48, corner_radius=0.06, color=BLUE) for _ in range(3)]).arrange(DOWN, buff=0.24).shift(LEFT * 3.7 + DOWN * 1.6)
        trainer = RoundedRectangle(width=2.5, height=0.8, corner_radius=0.08, color=YELLOW).shift(RIGHT * 0.2 + DOWN * 1.6)
        tr_t = Text("Training Loop", color=YELLOW).scale(0.26).move_to(trainer)
        self.play(FadeIn(shards), FadeIn(trainer), Write(tr_t), run_time=1.0)
        self.play(*[Create(Arrow(s.get_right(), trainer.get_left(), buff=0.1, color=GRAY_B)) for s in shards], run_time=1.0)
        self.wait(0.6)

        # Scene 4: monitoring board
        panel = RoundedRectangle(width=4.2, height=2.0, corner_radius=0.1, color=TEAL).shift(RIGHT * 3.0 + DOWN * 1.2)
        p_t = Text("Monitoring", color=TEAL).scale(0.26).next_to(panel, UP, buff=0.08)
        loss_line = FunctionGraph(lambda x: 0.9 * np.exp(-0.6 * x) + 0.1, x_range=[0, 3], color=GREEN).scale(0.45).move_to(panel.get_center() + LEFT * 0.8)
        util_bar = Rectangle(width=0.4, height=1.0, color=BLUE, fill_opacity=0.6).move_to(panel.get_center() + RIGHT * 1.0)
        self.play(FadeIn(panel), Write(p_t), Create(loss_line), FadeIn(util_bar), run_time=1.2)
        self.wait(0.6)

        # Scene 5: alert and rollback
        alert = Text("Instability Alert", color=RED).scale(0.32).next_to(panel, DOWN, buff=0.12)
        rollback = CurvedArrow(panel.get_left() + DOWN * 0.2, trainer.get_right() + UP * 0.2, angle=1.2, color=ORANGE)
        rb_t = Text("Rollback to checkpoint", color=ORANGE).scale(0.24).next_to(rollback, UP, buff=0.05)
        self.play(Write(alert), Circumscribe(panel, color=RED, fade_out=True), run_time=1.0)
        self.play(Create(rollback), Write(rb_t), run_time=0.9)
        self.wait(1.1)
