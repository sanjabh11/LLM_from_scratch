from manim import *
import numpy as np


class FinalDemoRetrospectiveAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: deploy bundle with health checks
        title = Text("Deployment Launch to Final Demo Closure", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        bundle = RoundedRectangle(width=2.6, height=0.74, corner_radius=0.1, color=BLUE_B).shift(LEFT * 3.8)
        deploy = RoundedRectangle(width=2.6, height=0.74, corner_radius=0.1, color=TEAL).shift(LEFT * 0.8)
        health = RoundedRectangle(width=2.6, height=0.74, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.2)
        self.play(FadeIn(bundle, deploy, health), run_time=0.9)
        self.play(
            Write(Text("artifact bundle", color=BLUE_B).scale(0.18).move_to(bundle)),
            Write(Text("deploy", color=TEAL).scale(0.22).move_to(deploy)),
            Write(Text("health pass", color=GREEN).scale(0.2).move_to(health)),
            run_time=0.9,
        )
        self.play(Create(Arrow(bundle.get_right(), deploy.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(deploy.get_right(), health.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: demo workflow and evidence board
        demo = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.1, color=PURPLE).shift(LEFT * 2.4 + DOWN * 1.4)
        evidence = RoundedRectangle(width=3.4, height=1.2, corner_radius=0.1, color=YELLOW_B).shift(RIGHT * 2.3 + DOWN * 1.4)
        self.play(FadeIn(demo, evidence), run_time=0.8)
        self.play(
            Write(Text("live demo", color=PURPLE).scale(0.2).move_to(demo)),
            Write(Text("metrics + traces", color=YELLOW_B).scale(0.2).move_to(evidence)),
            run_time=0.8,
        )
        self.play(Create(Arrow(health.get_bottom(), demo.get_top(), buff=0.08, color=GRAY_B)), Create(Arrow(demo.get_right(), evidence.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: assessment scoring
        self.play(FadeOut(VGroup(bundle, deploy, health, demo, evidence, *self.mobjects[1:])), run_time=0.8)
        assess = RoundedRectangle(width=4.8, height=2.0, corner_radius=0.12, color=GREEN_B)
        self.play(FadeIn(assess), run_time=0.8)
        rows = VGroup(
            Text("technical: 4.6/5", color=GREEN).scale(0.2),
            Text("reliability: 4.4/5", color=TEAL_B).scale(0.2),
            Text("security: 4.3/5", color=YELLOW_B).scale(0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(assess)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 4: retrospective board
        self.play(FadeOut(VGroup(assess, rows, *self.mobjects[1:])), run_time=0.8)
        retro = RoundedRectangle(width=5.2, height=2.2, corner_radius=0.12, color=BLUE)
        self.play(FadeIn(retro), run_time=0.8)
        notes = VGroup(
            Text("wins", color=GREEN).scale(0.22).shift(LEFT * 1.6 + UP * 0.5),
            Text("gaps", color=ORANGE).scale(0.22).shift(LEFT * 1.6 + DOWN * 0.2),
            Text("next steps", color=TEAL_B).scale(0.22).shift(LEFT * 1.6 + DOWN * 0.9),
        )
        self.play(FadeIn(notes), run_time=0.8)
        self.wait(0.5)

        # Scene 5: full-program completion gate
        self.play(FadeOut(VGroup(retro, notes, *self.mobjects[1:])), run_time=0.8)
        done = RoundedRectangle(width=3.6, height=0.9, corner_radius=0.1, color=GREEN)
        self.play(FadeIn(done), run_time=0.9)
        self.play(Write(Text("60-Hour Program Complete", color=GREEN).scale(0.3).move_to(done)), run_time=0.9)
        self.play(Write(Text("final handoff closed", color=WHITE).scale(0.25).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
