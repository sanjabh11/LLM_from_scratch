from manim import *
import numpy as np


class DPODebugAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Candidate generation
        title = Text("Preference Alignment + DPO Stability", color=WHITE).scale(0.54).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        prompt = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 4.0)
        cands = VGroup(*[RoundedRectangle(width=2.1, height=0.58, corner_radius=0.08, color=TEAL) for _ in range(3)]).arrange(DOWN, buff=0.22).shift(LEFT * 0.8)
        self.play(FadeIn(prompt), Write(Text("Prompt", color=BLUE).scale(0.26).move_to(prompt)), run_time=0.8)
        self.play(FadeIn(cands), run_time=0.8)
        self.play(*[Create(Arrow(prompt.get_right(), c.get_left(), buff=0.08, color=GRAY_B)) for c in cands], run_time=0.9)

        # Scene 2: chosen/rejected pair
        chosen = RoundedRectangle(width=2.3, height=0.68, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.2 + UP * 0.6)
        rejected = RoundedRectangle(width=2.3, height=0.68, corner_radius=0.1, color=RED).shift(RIGHT * 2.2 + DOWN * 0.6)
        self.play(FadeIn(chosen, rejected), run_time=0.8)
        self.play(
            Write(Text("chosen", color=GREEN).scale(0.25).move_to(chosen)),
            Write(Text("rejected", color=RED).scale(0.25).move_to(rejected)),
            run_time=0.8,
        )
        self.play(Create(Arrow(cands[0].get_right(), chosen.get_left(), buff=0.08, color=GREEN_B)), Create(Arrow(cands[2].get_right(), rejected.get_left(), buff=0.08, color=RED_B)), run_time=0.8)
        self.wait(0.6)

        # Scene 3: DPO margin/loss
        self.play(FadeOut(VGroup(prompt, cands, chosen, rejected, *self.mobjects[1:])), run_time=0.8)
        axes = Axes(x_range=[0, 20, 5], y_range=[0, 1.6, 0.2], x_length=5.5, y_length=2.4, axis_config={"color": GRAY_B})
        axes.shift(LEFT * 2.0 + DOWN * 0.4)
        loss_curve = axes.plot(lambda x: 1.2 * np.exp(-x / 8) + 0.2, x_range=[0, 20], color=YELLOW)
        margin_curve = axes.plot(lambda x: 0.2 + 0.9 * (1 - np.exp(-x / 6)), x_range=[0, 20], color=TEAL)
        self.play(Create(axes), Create(loss_curve), Create(margin_curve), run_time=1.2)
        self.play(Write(Text("DPO loss down", color=YELLOW).scale(0.22).next_to(axes, UP, buff=0.1)), run_time=0.7)
        self.wait(0.6)

        # Scene 4: OOM + gradient alerts
        alerts = VGroup(
            RoundedRectangle(width=2.4, height=0.7, corner_radius=0.1, color=RED),
            RoundedRectangle(width=2.4, height=0.7, corner_radius=0.1, color=ORANGE),
        ).arrange(DOWN, buff=0.25).shift(RIGHT * 2.8 + DOWN * 0.2)
        self.play(FadeIn(alerts), run_time=0.8)
        self.play(
            Write(Text("OOM risk", color=RED).scale(0.25).move_to(alerts[0])),
            Write(Text("grad spike", color=ORANGE).scale(0.25).move_to(alerts[1])),
            run_time=0.8,
        )
        self.play(*[Indicate(a, color=YELLOW) for a in alerts], run_time=0.9)

        # Scene 5: Mitigation and stable state
        self.play(FadeOut(VGroup(axes, loss_curve, margin_curve, alerts, *self.mobjects[1:])), run_time=0.8)
        fixes = VGroup(
            RoundedRectangle(width=2.0, height=0.62, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=2.0, height=0.62, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=2.0, height=0.62, corner_radius=0.08, color=PURPLE),
        ).arrange(RIGHT, buff=0.3).shift(UP * 0.2)
        names = ["smaller batch", "shorter seq", "clip + lower lr"]
        self.play(FadeIn(fixes), run_time=0.8)
        self.play(*[Write(Text(n, color=WHITE).scale(0.2).move_to(b)) for n, b in zip(names, fixes)], run_time=1.0)
        stable = RoundedRectangle(width=3.2, height=0.9, corner_radius=0.1, color=GREEN).shift(DOWN * 1.2)
        self.play(FadeIn(stable), Write(Text("stable DPO updates", color=GREEN).scale(0.3).move_to(stable)), run_time=0.9)
        self.play(Write(Text("Day 3 alignment loop complete", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
