from manim import *
import numpy as np


class AgentPatternsReActAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: pattern selection map
        title = Text("Pattern Selection to ReAct Execution Trace", color=WHITE).scale(0.48).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        task = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 4.0)
        react = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=TEAL).shift(LEFT * 1.1 + UP * 0.6)
        planner = RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=PURPLE).shift(LEFT * 1.1 + DOWN * 0.6)
        self.play(FadeIn(task, react, planner), run_time=0.9)
        self.play(
            Write(Text("task", color=BLUE).scale(0.22).move_to(task)),
            Write(Text("ReAct", color=TEAL).scale(0.22).move_to(react)),
            Write(Text("planner", color=PURPLE).scale(0.2).move_to(planner)),
            run_time=0.9,
        )
        self.play(Create(Arrow(task.get_right(), react.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(task.get_right(), planner.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: ReAct loop
        loop = VGroup(
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=YELLOW_B),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=ORANGE),
            RoundedRectangle(width=1.8, height=0.62, corner_radius=0.08, color=GREEN_B),
        ).arrange(RIGHT, buff=0.3).shift(RIGHT * 3.0)
        self.play(FadeIn(loop), run_time=0.8)
        self.play(
            Write(Text("reason", color=WHITE).scale(0.18).move_to(loop[0])),
            Write(Text("act", color=WHITE).scale(0.18).move_to(loop[1])),
            Write(Text("observe", color=WHITE).scale(0.18).move_to(loop[2])),
            run_time=0.8,
        )
        self.play(Create(Arrow(loop[0].get_right(), loop[1].get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(loop[1].get_right(), loop[2].get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(loop[2].get_top(), loop[0].get_top(), buff=1.1, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 3: tool registry and validation
        self.play(FadeOut(VGroup(task, react, planner, loop, *self.mobjects[1:])), run_time=0.8)
        registry = RoundedRectangle(width=3.2, height=1.2, corner_radius=0.1, color=PURPLE_B).shift(LEFT * 2.2)
        action = RoundedRectangle(width=2.6, height=0.72, corner_radius=0.08, color=ORANGE).shift(RIGHT * 2.6 + UP * 0.35)
        valid = RoundedRectangle(width=2.6, height=0.72, corner_radius=0.08, color=GREEN).shift(RIGHT * 2.6 + DOWN * 0.55)
        self.play(FadeIn(registry, action, valid), run_time=0.9)
        self.play(
            Write(Text("tool registry", color=PURPLE_B).scale(0.22).move_to(registry)),
            Write(Text("action call", color=ORANGE).scale(0.2).move_to(action)),
            Write(Text("schema check", color=GREEN).scale(0.2).move_to(valid)),
            run_time=0.9,
        )
        self.play(Create(Arrow(action.get_left(), registry.get_right(), buff=0.08, color=GRAY_B)), Create(Arrow(action.get_bottom(), valid.get_top(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 4: trace log with error branch
        self.play(FadeOut(VGroup(registry, action, valid, *self.mobjects[1:])), run_time=0.8)
        trace = RoundedRectangle(width=4.6, height=2.1, corner_radius=0.12, color=BLUE_B).shift(LEFT * 1.0)
        err = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=RED).shift(RIGHT * 3.4 + DOWN * 0.2)
        self.play(FadeIn(trace, err), run_time=0.9)
        self.play(
            Write(Text("trace: step1 step2 step3", color=WHITE).scale(0.2).move_to(trace).shift(UP * 0.3)),
            Write(Text("retry branch", color=RED).scale(0.2).move_to(err)),
            run_time=0.9,
        )
        self.play(Create(Arrow(trace.get_right(), err.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 5: readiness gate
        self.play(FadeOut(VGroup(trace, err, *self.mobjects[1:])), run_time=0.8)
        stable = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        nextm = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(stable, nextm), run_time=0.9)
        self.play(
            Write(Text("ReAct stable", color=GREEN).scale(0.22).move_to(stable)),
            Write(Text("optimize runtime", color=BLUE).scale(0.22).move_to(nextm)),
            run_time=0.8,
        )
        self.play(Create(Arrow(stable.get_right(), nextm.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 8 agent module ready", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
