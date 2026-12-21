from manim import *
import numpy as np


class AgentDrillsAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: plan-act-observe loop
        title = Text("Agent Retrieval Loop to Drill-Based Remediation", color=WHITE).scale(0.46).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        plan = RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=BLUE_B).shift(LEFT * 2.6 + UP * 0.4)
        act = RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=TEAL_B).shift(ORIGIN + UP * 0.4)
        obs = RoundedRectangle(width=1.9, height=0.62, corner_radius=0.08, color=YELLOW_B).shift(RIGHT * 2.6 + UP * 0.4)
        self.play(FadeIn(plan, act, obs), run_time=0.9)
        self.play(
            Write(Text("plan", color=BLUE_B).scale(0.22).move_to(plan)),
            Write(Text("act", color=TEAL_B).scale(0.22).move_to(act)),
            Write(Text("observe", color=YELLOW_B).scale(0.22).move_to(obs)),
            run_time=0.9,
        )
        self.play(Create(Arrow(plan.get_right(), act.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(act.get_right(), obs.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(obs.get_top(), plan.get_top(), buff=1.35, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 2: trace state accumulation
        trace = RoundedRectangle(width=3.8, height=1.0, corner_radius=0.1, color=PURPLE).shift(DOWN * 1.1)
        self.play(FadeIn(trace), run_time=0.8)
        self.play(
            Write(Text("step traces + evidence state", color=PURPLE).scale(0.22).move_to(trace)),
            run_time=0.8,
        )
        self.play(Create(Arrow(act.get_bottom(), trace.get_top(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 3: drills reveal failures
        self.play(FadeOut(VGroup(plan, act, obs, trace, *self.mobjects[1:])), run_time=0.8)
        drills = VGroup(
            RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=BLUE),
        ).arrange(DOWN, buff=0.2).shift(LEFT * 2.8)
        fail = RoundedRectangle(width=3.2, height=1.8, corner_radius=0.1, color=RED).shift(RIGHT * 2.4)
        self.play(FadeIn(drills, fail), run_time=0.9)
        self.play(
            Write(Text("drill set", color=BLUE).scale(0.22).move_to(drills[1])),
            Write(Text("failure classes", color=RED).scale(0.24).move_to(fail).shift(UP * 0.45)),
            Write(Text("looping / wrong tool / bad cite", color=WHITE).scale(0.18).move_to(fail).shift(DOWN * 0.15)),
            run_time=1.0,
        )
        self.play(Create(Arrow(drills.get_right(), fail.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 4: remediation matrix
        self.play(FadeOut(VGroup(drills, fail, *self.mobjects[1:])), run_time=0.8)
        matrix = RoundedRectangle(width=5.2, height=2.2, corner_radius=0.12, color=GREEN_B)
        self.play(FadeIn(matrix), run_time=0.8)
        entries = VGroup(
            Text("looping -> tighten stop rule", color=GREEN).scale(0.2),
            Text("wrong tool -> route policy", color=TEAL_B).scale(0.2),
            Text("bad cite -> citation validator", color=YELLOW_B).scale(0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(matrix)
        self.play(Write(entries), run_time=0.9)
        self.wait(0.5)

        # Scene 5: post-fix readiness gate
        self.play(FadeOut(VGroup(matrix, entries, *self.mobjects[1:])), run_time=0.8)
        before = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=ORANGE).shift(LEFT * 2.6)
        after = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.6)
        self.play(FadeIn(before, after), run_time=0.9)
        self.play(
            Write(Text("pre-fix score", color=ORANGE).scale(0.22).move_to(before)),
            Write(Text("post-fix gate", color=GREEN).scale(0.22).move_to(after)),
            run_time=0.8,
        )
        self.play(Create(Arrow(before.get_right(), after.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 7 agent drills complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
