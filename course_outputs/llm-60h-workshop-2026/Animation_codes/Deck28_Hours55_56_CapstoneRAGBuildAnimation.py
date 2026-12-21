from manim import *
import numpy as np


class CapstoneRAGBuildAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: architecture lock and milestone gates
        title = Text("Capstone Architecture Lock to Custom RAG Baseline", color=WHITE).scale(0.44).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        arch = RoundedRectangle(width=3.8, height=1.2, corner_radius=0.12, color=BLUE_B).shift(LEFT * 2.2)
        gate = RoundedRectangle(width=2.6, height=0.78, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.7)
        self.play(FadeIn(arch, gate), run_time=0.9)
        self.play(
            Write(Text("capstone architecture", color=BLUE_B).scale(0.22).move_to(arch)),
            Write(Text("milestone gate", color=GREEN).scale(0.22).move_to(gate)),
            run_time=0.9,
        )
        self.play(Create(Arrow(arch.get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 2: ingest -> chunk -> index
        self.play(FadeOut(VGroup(arch, gate, *self.mobjects[1:])), run_time=0.8)
        ingest = RoundedRectangle(width=2.1, height=0.68, corner_radius=0.08, color=ORANGE).shift(LEFT * 3.8)
        chunk = RoundedRectangle(width=2.1, height=0.68, corner_radius=0.08, color=TEAL).shift(LEFT * 1.2)
        index = RoundedRectangle(width=2.1, height=0.68, corner_radius=0.08, color=PURPLE).shift(RIGHT * 1.4)
        self.play(FadeIn(ingest, chunk, index), run_time=0.9)
        self.play(
            Write(Text("ingest", color=ORANGE).scale(0.2).move_to(ingest)),
            Write(Text("chunk", color=TEAL).scale(0.2).move_to(chunk)),
            Write(Text("index", color=PURPLE).scale(0.2).move_to(index)),
            run_time=0.8,
        )
        self.play(Create(Arrow(ingest.get_right(), chunk.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(chunk.get_right(), index.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: retrieval context -> generation
        gen = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=GREEN_B).shift(RIGHT * 4.0)
        self.play(FadeIn(gen), run_time=0.7)
        self.play(Write(Text("generate", color=GREEN_B).scale(0.2).move_to(gen)), run_time=0.7)
        self.play(Create(Arrow(index.get_right(), gen.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.wait(0.5)

        # Scene 4: baseline quality/latency board
        self.play(FadeOut(VGroup(ingest, chunk, index, gen, *self.mobjects[1:])), run_time=0.8)
        board = RoundedRectangle(width=5.2, height=2.2, corner_radius=0.12, color=BLUE_B)
        self.play(FadeIn(board), run_time=0.8)
        rows = VGroup(
            Text("relevance: 0.74", color=TEAL_B).scale(0.21),
            Text("faithfulness: 0.77", color=GREEN).scale(0.21),
            Text("p95 latency: 2.3s", color=YELLOW_B).scale(0.21),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.14).move_to(board)
        self.play(Write(rows), run_time=0.9)
        self.wait(0.5)

        # Scene 5: readiness for integration stage
        self.play(FadeOut(VGroup(board, rows, *self.mobjects[1:])), run_time=0.8)
        base = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.5)
        nextm = RoundedRectangle(width=2.8, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.5)
        self.play(FadeIn(base, nextm), run_time=0.9)
        self.play(
            Write(Text("RAG baseline", color=GREEN).scale(0.22).move_to(base)),
            Write(Text("agent integration", color=BLUE).scale(0.2).move_to(nextm)),
            run_time=0.8,
        )
        self.play(Create(Arrow(base.get_right(), nextm.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 10 build stage started", color=WHITE).scale(0.25).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
