from manim import *
import numpy as np


class SecurityGarakAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: attack surface map
        title = Text("Threat Model to Garak Re-Test Loop", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        core = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 3.8)
        prompt = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=RED).shift(LEFT * 1.1 + UP * 0.8)
        tool = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=ORANGE).shift(LEFT * 1.1)
        data = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=PURPLE).shift(LEFT * 1.1 + DOWN * 0.8)
        self.play(FadeIn(core, prompt, tool, data), run_time=0.9)
        self.play(
            Write(Text("LLM app", color=BLUE).scale(0.22).move_to(core)),
            Write(Text("prompt", color=RED).scale(0.2).move_to(prompt)),
            Write(Text("tools", color=ORANGE).scale(0.2).move_to(tool)),
            Write(Text("data", color=PURPLE).scale(0.2).move_to(data)),
            run_time=0.9,
        )
        self.play(Create(Arrow(core.get_right(), prompt.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(core.get_right(), tool.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(core.get_right(), data.get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 2: risk matrix prioritization
        axes = Axes(x_range=[0, 10, 2], y_range=[0, 10, 2], x_length=3.8, y_length=2.8, axis_config={"color": GRAY_B}, tips=False).shift(RIGHT * 2.8)
        p1 = Dot(axes.c2p(8.0, 8.5), color=RED)
        p2 = Dot(axes.c2p(6.0, 6.5), color=ORANGE)
        p3 = Dot(axes.c2p(3.0, 4.0), color=YELLOW_B)
        self.play(Create(axes), FadeIn(p1, p2, p3), run_time=1.0)
        self.play(Write(Text("priority risks", color=RED).scale(0.2).next_to(axes, UP, buff=0.05)), run_time=0.7)
        self.wait(0.5)

        # Scene 3: Garak probes run
        self.play(FadeOut(VGroup(core, prompt, tool, data, axes, p1, p2, p3, *self.mobjects[1:])), run_time=0.8)
        garak = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.1, color=TEAL).shift(LEFT * 2.9)
        findings = RoundedRectangle(width=3.2, height=1.3, corner_radius=0.1, color=RED_B).shift(RIGHT * 2.2)
        self.play(FadeIn(garak, findings), run_time=0.9)
        self.play(
            Write(Text("Garak probes", color=TEAL).scale(0.22).move_to(garak)),
            Write(Text("findings: high/med/low", color=RED_B).scale(0.2).move_to(findings)),
            run_time=0.9,
        )
        self.play(Create(Arrow(garak.get_right(), findings.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 4: mitigations + re-test
        mitigate = RoundedRectangle(width=2.8, height=0.72, corner_radius=0.1, color=GREEN).shift(LEFT * 2.2 + DOWN * 1.4)
        retest = RoundedRectangle(width=2.8, height=0.72, corner_radius=0.1, color=BLUE_B).shift(RIGHT * 2.2 + DOWN * 1.4)
        self.play(FadeIn(mitigate, retest), run_time=0.8)
        self.play(
            Write(Text("apply controls", color=GREEN).scale(0.2).move_to(mitigate)),
            Write(Text("re-test", color=BLUE_B).scale(0.22).move_to(retest)),
            run_time=0.8,
        )
        self.play(Create(Arrow(findings.get_bottom(), mitigate.get_top(), buff=0.08, color=GRAY_B)), Create(Arrow(mitigate.get_right(), retest.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: security gate
        self.play(FadeOut(VGroup(garak, findings, mitigate, retest, *self.mobjects[1:])), run_time=0.8)
        secure = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        nextm = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(secure, nextm), run_time=0.9)
        self.play(
            Write(Text("security baseline", color=GREEN).scale(0.2).move_to(secure)),
            Write(Text("final review", color=BLUE).scale(0.22).move_to(nextm)),
            run_time=0.8,
        )
        self.play(Create(Arrow(secure.get_right(), nextm.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 9 security stage complete", color=WHITE).scale(0.25).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
