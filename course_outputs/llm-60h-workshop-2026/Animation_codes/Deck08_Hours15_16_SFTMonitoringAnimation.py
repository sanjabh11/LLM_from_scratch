from manim import *
import numpy as np


class SFTMonitoringAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Hyperparameter grid
        title = Text("Tuning to Stable Short SFT", color=WHITE).scale(0.56).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        grid = VGroup(*[Square(side_length=0.8, color=BLUE_C) for _ in range(9)]).arrange_in_grid(3, 3, buff=0.14).shift(LEFT * 3.4 + UP * 0.3)
        self.play(FadeIn(grid), run_time=0.8)
        self.play(Write(Text("LR x Batch sweep", color=BLUE_C).scale(0.24).next_to(grid, DOWN, buff=0.15)), run_time=0.7)

        # Scene 2: Scheduler curves
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 1.2, 0.2], x_length=4.0, y_length=2.2, axis_config={"color": GRAY_B})
        axes.shift(RIGHT * 2.0 + UP * 0.5)
        warmup = axes.plot(lambda x: 0.2 + 0.16 * x if x < 3 else 0.68 - 0.06 * (x - 3), x_range=[0, 10], color=YELLOW)
        cosine = axes.plot(lambda x: 0.7 * (1 + np.cos((x / 10) * np.pi)) / 2 + 0.1, x_range=[0, 10], color=TEAL)
        self.play(Create(axes), Create(warmup), Create(cosine), run_time=1.2)
        self.play(Write(Text("warmup + decay", color=YELLOW).scale(0.22).next_to(axes, DOWN, buff=0.08)), run_time=0.7)

        # Scene 3: Training loop + clipping
        self.play(FadeOut(VGroup(grid, axes, warmup, cosine, *self.mobjects[1:])), run_time=0.8)
        loop = VGroup(
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=PURPLE),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=GREEN),
        ).arrange(RIGHT, buff=0.35).shift(UP * 0.4)
        names = ["forward", "loss", "backward", "step"]
        self.play(FadeIn(loop), run_time=0.8)
        self.play(*[Write(Text(n, color=WHITE).scale(0.22).move_to(b)) for n, b in zip(names, loop)], run_time=1.0)
        self.play(*[Create(Arrow(loop[i].get_right(), loop[i + 1].get_left(), buff=0.08, color=GRAY_B)) for i in range(3)], run_time=0.8)
        clip = Text("clip grad norm", color=ORANGE).scale(0.24).next_to(loop[2], DOWN, buff=0.15)
        self.play(Write(clip), Circumscribe(loop[2], color=ORANGE, fade_out=True), run_time=0.9)

        # Scene 4: Live loss curves + anomaly
        plot = Axes(x_range=[0, 30, 5], y_range=[0, 2.4, 0.4], x_length=6.0, y_length=2.4, axis_config={"color": GRAY_B}).shift(DOWN * 1.4)
        good = plot.plot(lambda x: 2.0 * np.exp(-x / 10) + 0.2, x_range=[0, 30], color=GREEN)
        bad = plot.plot(lambda x: 1.8 * np.exp(-x / 7) + 0.3 + 0.2 * np.sin(x / 1.7), x_range=[0, 30], color=RED)
        self.play(Create(plot), Create(good), Create(bad), run_time=1.3)
        warn = Text("anomaly spike", color=RED).scale(0.22).next_to(plot, RIGHT, buff=0.1)
        self.play(Write(warn), run_time=0.7)
        self.wait(0.6)

        # Scene 5: Best run gate
        self.play(FadeOut(VGroup(loop, plot, good, bad, clip, warn, *self.mobjects[1:])), run_time=0.8)
        cands = VGroup(*[RoundedRectangle(width=2.0, height=0.65, corner_radius=0.08, color=BLUE_B) for _ in range(3)]).arrange(DOWN, buff=0.28)
        cands.shift(LEFT * 1.8)
        self.play(FadeIn(cands), run_time=0.8)
        self.play(
            Write(Text("run A", color=BLUE_B).scale(0.23).move_to(cands[0])),
            Write(Text("run B", color=BLUE_B).scale(0.23).move_to(cands[1])),
            Write(Text("run C", color=BLUE_B).scale(0.23).move_to(cands[2])),
            run_time=0.8,
        )
        gate = RoundedRectangle(width=2.5, height=0.8, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.4)
        self.play(FadeIn(gate), Write(Text("best run selected", color=GREEN).scale(0.24).move_to(gate)), run_time=0.9)
        self.play(Create(Arrow(cands[1].get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("ready for preference stage", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
