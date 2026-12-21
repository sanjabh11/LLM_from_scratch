from manim import *
import numpy as np


class ServerEdgeOllamaAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: server vs edge vs hybrid paths
        title = Text("Runtime Topology Decision to Ollama Local Serve", color=WHITE).scale(0.46).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        req = RoundedRectangle(width=2.0, height=0.68, corner_radius=0.08, color=BLUE).shift(LEFT * 4.1)
        server = RoundedRectangle(width=2.0, height=0.68, corner_radius=0.08, color=TEAL).shift(LEFT * 1.4 + UP * 0.7)
        edge = RoundedRectangle(width=2.0, height=0.68, corner_radius=0.08, color=GREEN).shift(LEFT * 1.4 + DOWN * 0.7)
        hybrid = RoundedRectangle(width=2.0, height=0.68, corner_radius=0.08, color=PURPLE).shift(RIGHT * 1.4)
        self.play(FadeIn(req, server, edge, hybrid), run_time=0.9)
        self.play(
            Write(Text("workload", color=BLUE).scale(0.2).move_to(req)),
            Write(Text("server", color=TEAL).scale(0.2).move_to(server)),
            Write(Text("edge", color=GREEN).scale(0.2).move_to(edge)),
            Write(Text("hybrid", color=PURPLE).scale(0.2).move_to(hybrid)),
            run_time=0.9,
        )
        self.play(Create(Arrow(req.get_right(), server.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(req.get_right(), edge.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(req.get_right(), hybrid.get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 2: decision matrix
        matrix = RoundedRectangle(width=3.8, height=1.8, corner_radius=0.1, color=BLUE_B).shift(RIGHT * 3.3)
        self.play(FadeIn(matrix), run_time=0.8)
        self.play(
            Write(Text("latency / privacy / cost", color=WHITE).scale(0.2).move_to(matrix).shift(UP * 0.25)),
            Write(Text("best: hybrid", color=GREEN).scale(0.22).move_to(matrix).shift(DOWN * 0.35)),
            run_time=0.9,
        )
        self.wait(0.5)

        # Scene 3: Ollama local serve flow
        self.play(FadeOut(VGroup(req, server, edge, hybrid, matrix, *self.mobjects[1:])), run_time=0.8)
        pull = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=ORANGE).shift(LEFT * 3.2)
        serve = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=TEAL_B)
        local = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=GREEN_B).shift(RIGHT * 3.2)
        self.play(FadeIn(pull, serve, local), run_time=0.9)
        self.play(
            Write(Text("model pull", color=ORANGE).scale(0.2).move_to(pull)),
            Write(Text("ollama serve", color=TEAL_B).scale(0.2).move_to(serve)),
            Write(Text("local API", color=GREEN_B).scale(0.2).move_to(local)),
            run_time=0.9,
        )
        self.play(Create(Arrow(pull.get_right(), serve.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(serve.get_right(), local.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 4: local benchmark/resources
        bench = RoundedRectangle(width=3.0, height=1.2, corner_radius=0.1, color=YELLOW_B).shift(LEFT * 2.2 + DOWN * 1.4)
        res = RoundedRectangle(width=3.0, height=1.2, corner_radius=0.1, color=RED_B).shift(RIGHT * 2.2 + DOWN * 1.4)
        self.play(FadeIn(bench, res), run_time=0.8)
        self.play(
            Write(Text("latency/tok-s", color=YELLOW_B).scale(0.2).move_to(bench)),
            Write(Text("CPU/RAM/GPU", color=RED_B).scale(0.2).move_to(res)),
            run_time=0.8,
        )
        self.play(Create(Arrow(local.get_bottom(), bench.get_top(), buff=0.08, color=GRAY_B)), Create(Arrow(local.get_bottom(), res.get_top(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: readiness gate
        self.play(FadeOut(VGroup(pull, serve, local, bench, res, *self.mobjects[1:])), run_time=0.8)
        stable = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        nextm = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(stable, nextm), run_time=0.9)
        self.play(
            Write(Text("local runtime stable", color=GREEN).scale(0.2).move_to(stable)),
            Write(Text("security module", color=BLUE).scale(0.22).move_to(nextm)),
            run_time=0.8,
        )
        self.play(Create(Arrow(stable.get_right(), nextm.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 9 runtime stage complete", color=WHITE).scale(0.25).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
