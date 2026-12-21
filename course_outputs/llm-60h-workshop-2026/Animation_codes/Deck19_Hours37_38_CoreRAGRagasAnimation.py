from manim import *
import numpy as np


class CoreRAGRagasAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: query -> retriever -> top-k context
        title = Text("Core RAG Loop to Ragas Evidence", color=WHITE).scale(0.52).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        query = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 4.0)
        retr = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=TEAL).shift(LEFT * 1.2)
        topk = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=GREEN).shift(RIGHT * 1.6)
        self.play(FadeIn(query, retr, topk), run_time=0.9)
        self.play(
            Write(Text("query", color=BLUE).scale(0.22).move_to(query)),
            Write(Text("retriever", color=TEAL).scale(0.22).move_to(retr)),
            Write(Text("top-k ctx", color=GREEN).scale(0.22).move_to(topk)),
            run_time=0.9,
        )
        self.play(Create(Arrow(query.get_right(), retr.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(retr.get_right(), topk.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: context packing and generation
        pack = RoundedRectangle(width=2.3, height=0.7, corner_radius=0.08, color=PURPLE).shift(RIGHT * 4.1 + UP * 0.5)
        gen = RoundedRectangle(width=2.3, height=0.7, corner_radius=0.08, color=YELLOW_B).shift(RIGHT * 4.1 + DOWN * 0.5)
        self.play(FadeIn(pack, gen), run_time=0.8)
        self.play(
            Write(Text("pack", color=PURPLE).scale(0.2).move_to(pack)),
            Write(Text("generate", color=YELLOW_B).scale(0.2).move_to(gen)),
            run_time=0.8,
        )
        self.play(Create(Arrow(topk.get_right(), pack.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(pack.get_bottom(), gen.get_top(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: answer with citation traceability
        self.play(FadeOut(VGroup(query, retr, topk, pack, gen, *self.mobjects[1:])), run_time=0.8)
        ans = RoundedRectangle(width=3.2, height=1.0, corner_radius=0.1, color=BLUE_B).shift(LEFT * 1.8)
        cite = RoundedRectangle(width=2.8, height=1.0, corner_radius=0.1, color=GREEN_B).shift(RIGHT * 2.4)
        self.play(FadeIn(ans, cite), run_time=0.9)
        self.play(
            Write(Text("answer text", color=BLUE_B).scale(0.24).move_to(ans).shift(UP * 0.2)),
            Write(Text("source ids", color=GREEN_B).scale(0.22).move_to(cite).shift(UP * 0.2)),
            Write(Text("[doc3:sec2]", color=WHITE).scale(0.18).move_to(cite).shift(DOWN * 0.2)),
            run_time=1.0,
        )
        self.play(Create(Arrow(ans.get_right(), cite.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 4: Ragas metrics board
        self.play(FadeOut(VGroup(ans, cite, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=5.0, height=2.2, corner_radius=0.12, color=PURPLE_B)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("faithfulness: 0.78", color=GREEN).scale(0.22),
            Text("answer relevance: 0.81", color=TEAL_B).scale(0.22),
            Text("context precision: 0.69", color=YELLOW_B).scale(0.22),
            Text("context recall: 0.74", color=BLUE_B).scale(0.22),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12).move_to(board)
        self.play(Write(rows), run_time=1.0)
        self.wait(0.5)

        # Scene 5: optimization gate
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        weak = RoundedRectangle(width=2.8, height=0.74, corner_radius=0.1, color=RED).shift(LEFT * 2.6)
        gate = RoundedRectangle(width=2.8, height=0.74, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.6)
        self.play(FadeIn(weak, gate), run_time=0.9)
        self.play(
            Write(Text("weak metric", color=RED).scale(0.22).move_to(weak)),
            Write(Text("next action", color=GREEN).scale(0.22).move_to(gate)),
            run_time=0.8,
        )
        self.play(Create(Arrow(weak.get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 7 core RAG evidence ready", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
