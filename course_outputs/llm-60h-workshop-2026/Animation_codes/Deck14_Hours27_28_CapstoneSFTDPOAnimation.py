from manim import *
import numpy as np


class CapstoneSFTDPOAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: SFT loop with monitoring signals
        title = Text("Capstone SFT to DPO Alignment Loop", color=WHITE).scale(0.52).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        loop = VGroup(
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=PURPLE),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=GREEN),
        ).arrange(RIGHT, buff=0.3).shift(UP * 0.6)
        names = ["forward", "loss", "backward", "step"]

        self.play(FadeIn(loop), run_time=0.9)
        self.play(*[Write(Text(n, color=WHITE).scale(0.2).move_to(b)) for n, b in zip(names, loop)], run_time=0.9)
        self.play(*[Create(Arrow(loop[i].get_right(), loop[i + 1].get_left(), buff=0.08, color=GRAY_B)) for i in range(3)], run_time=0.8)

        axes = Axes(x_range=[0, 20, 5], y_range=[0, 2.2, 0.4], x_length=4.2, y_length=2.0, axis_config={"color": GRAY_B}).shift(LEFT * 2.2 + DOWN * 1.3)
        loss_curve = axes.plot(lambda x: 1.8 * np.exp(-x / 8) + 0.25, x_range=[0, 20], color=YELLOW)
        self.play(Create(axes), Create(loss_curve), run_time=1.0)
        self.wait(0.5)

        # Scene 2: checkpoint selection via trends
        chk_a = RoundedRectangle(width=2.0, height=0.64, corner_radius=0.08, color=BLUE_B).shift(RIGHT * 2.8 + UP * 0.3)
        chk_b = RoundedRectangle(width=2.0, height=0.64, corner_radius=0.08, color=GREEN_B).shift(RIGHT * 2.8 + DOWN * 0.6)
        self.play(FadeIn(chk_a, chk_b), run_time=0.8)
        self.play(
            Write(Text("ckpt-200", color=BLUE_B).scale(0.2).move_to(chk_a)),
            Write(Text("ckpt-400", color=GREEN_B).scale(0.2).move_to(chk_b)),
            run_time=0.8,
        )
        self.play(Create(Arrow(axes.get_right(), chk_b.get_left(), buff=0.08, color=GREEN_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 3: chosen/rejected pairs into DPO update
        self.play(FadeOut(VGroup(loop, axes, loss_curve, chk_a, chk_b, *self.mobjects[1:])), run_time=0.8)
        prompt = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 3.8)
        chosen = RoundedRectangle(width=2.3, height=0.64, corner_radius=0.08, color=GREEN).shift(LEFT * 0.6 + UP * 0.5)
        rejected = RoundedRectangle(width=2.3, height=0.64, corner_radius=0.08, color=RED).shift(LEFT * 0.6 + DOWN * 0.5)
        dpo = RoundedRectangle(width=2.6, height=1.0, corner_radius=0.1, color=PURPLE).shift(RIGHT * 3.0)
        self.play(FadeIn(prompt, chosen, rejected, dpo), run_time=0.9)
        self.play(
            Write(Text("Prompt", color=BLUE).scale(0.23).move_to(prompt)),
            Write(Text("chosen", color=GREEN).scale(0.2).move_to(chosen)),
            Write(Text("rejected", color=RED).scale(0.2).move_to(rejected)),
            Write(Text("DPO update", color=PURPLE).scale(0.23).move_to(dpo)),
            run_time=1.0,
        )
        self.play(
            Create(Arrow(prompt.get_right(), chosen.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(prompt.get_right(), rejected.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(chosen.get_right(), dpo.get_left(), buff=0.08, color=GREEN_B)),
            Create(Arrow(rejected.get_right(), dpo.get_left(), buff=0.08, color=RED_B)),
            run_time=1.0,
        )
        self.wait(0.5)

        # Scene 4: stability alerts + mitigations
        alerts = VGroup(
            RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=RED),
            RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=ORANGE),
        ).arrange(DOWN, buff=0.2).shift(RIGHT * 2.9 + DOWN * 1.3)
        fixes = RoundedRectangle(width=2.8, height=0.64, corner_radius=0.08, color=TEAL).shift(LEFT * 2.8 + DOWN * 1.3)
        self.play(FadeIn(alerts, fixes), run_time=0.8)
        self.play(
            Write(Text("OOM", color=RED).scale(0.2).move_to(alerts[0])),
            Write(Text("NaN spike", color=ORANGE).scale(0.2).move_to(alerts[1])),
            Write(Text("smaller batch + clip", color=TEAL).scale(0.2).move_to(fixes)),
            run_time=0.9,
        )
        self.play(*[Indicate(a, color=YELLOW) for a in alerts], run_time=0.7)
        self.wait(0.5)

        # Scene 5: aligned checkpoint to finalization
        self.play(FadeOut(VGroup(prompt, chosen, rejected, dpo, alerts, fixes, *self.mobjects[1:])), run_time=0.8)
        aligned = RoundedRectangle(width=2.8, height=0.78, corner_radius=0.1, color=GREEN).shift(LEFT * 2.8)
        final = RoundedRectangle(width=2.8, height=0.78, corner_radius=0.1, color=BLUE_B).shift(RIGHT * 2.8)
        self.play(FadeIn(aligned, final), run_time=0.9)
        self.play(
            Write(Text("Aligned ckpt", color=GREEN).scale(0.23).move_to(aligned)),
            Write(Text("Finalization", color=BLUE_B).scale(0.23).move_to(final)),
            run_time=0.9,
        )
        self.play(Create(Arrow(aligned.get_right(), final.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.play(Write(Text("Day 5 build stage complete", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
