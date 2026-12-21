from manim import *
import numpy as np


class IntegrationEvalSecurityAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: integrated loop
        title = Text("Integration Flow to Quality-Security Evidence Gate", color=WHITE).scale(0.42).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        agent = RoundedRectangle(width=2.0, height=0.66, corner_radius=0.08, color=BLUE).shift(LEFT * 4.0)
        rag = RoundedRectangle(width=2.0, height=0.66, corner_radius=0.08, color=TEAL).shift(LEFT * 1.4)
        tools = RoundedRectangle(width=2.0, height=0.66, corner_radius=0.08, color=ORANGE).shift(RIGHT * 1.2)
        model = RoundedRectangle(width=2.0, height=0.66, corner_radius=0.08, color=PURPLE).shift(RIGHT * 3.8)
        self.play(FadeIn(agent, rag, tools, model), run_time=0.9)
        self.play(
            Write(Text("agent", color=BLUE).scale(0.2).move_to(agent)),
            Write(Text("RAG", color=TEAL).scale(0.2).move_to(rag)),
            Write(Text("tools", color=ORANGE).scale(0.2).move_to(tools)),
            Write(Text("scientist", color=PURPLE).scale(0.18).move_to(model)),
            run_time=0.9,
        )
        self.play(Create(Arrow(agent.get_right(), rag.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(rag.get_right(), tools.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(tools.get_right(), model.get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 2: trace and schema checks
        trace = RoundedRectangle(width=3.6, height=0.9, corner_radius=0.1, color=BLUE_B).shift(LEFT * 1.8 + DOWN * 1.4)
        schema = RoundedRectangle(width=3.0, height=0.9, corner_radius=0.1, color=GREEN_B).shift(RIGHT * 2.6 + DOWN * 1.4)
        self.play(FadeIn(trace, schema), run_time=0.8)
        self.play(
            Write(Text("trace logs", color=BLUE_B).scale(0.2).move_to(trace)),
            Write(Text("schema checks", color=GREEN_B).scale(0.2).move_to(schema)),
            run_time=0.8,
        )
        self.play(Create(Arrow(model.get_bottom(), trace.get_top(), buff=0.08, color=GRAY_B)), Create(Arrow(trace.get_right(), schema.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: Ragas + security probes
        self.play(FadeOut(VGroup(agent, rag, tools, model, trace, schema, *self.mobjects[1:])), run_time=0.8)
        ragas = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.1, color=TEAL_B).shift(LEFT * 2.6)
        sec = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.1, color=RED_B).shift(RIGHT * 2.6)
        self.play(FadeIn(ragas, sec), run_time=0.9)
        self.play(
            Write(Text("Ragas eval", color=TEAL_B).scale(0.22).move_to(ragas)),
            Write(Text("security probes", color=RED_B).scale(0.2).move_to(sec)),
            run_time=0.8,
        )
        self.wait(0.5)

        # Scene 4: mitigation and re-test board
        self.play(FadeOut(VGroup(ragas, sec, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=5.2, height=2.1, corner_radius=0.12, color=GREEN)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("quality delta: +0.05", color=TEAL_B).scale(0.2),
            Text("security findings: down", color=GREEN_B).scale(0.2),
            Text("re-test pass: yes", color=GREEN).scale(0.2),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(board)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 5: deployment gate
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        secure = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        deploy = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(secure, deploy), run_time=0.9)
        self.play(
            Write(Text("integration verified", color=GREEN).scale(0.18).move_to(secure)),
            Write(Text("final deploy", color=BLUE).scale(0.22).move_to(deploy)),
            run_time=0.8,
        )
        self.play(Create(Arrow(secure.get_right(), deploy.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 10 integration stage complete", color=WHITE).scale(0.24).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
