from manim import *
import numpy as np


class IngestionVectorDBAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: raw docs through parsing and chunking
        title = Text("Document Ingestion to Vector Retrieval", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        raw = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=RED).shift(LEFT * 4.0)
        parse = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=PURPLE).shift(LEFT * 1.3)
        chunk = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=TEAL).shift(RIGHT * 1.4)
        self.play(FadeIn(raw, parse, chunk), run_time=0.9)
        self.play(
            Write(Text("raw docs", color=RED).scale(0.22).move_to(raw)),
            Write(Text("parse", color=PURPLE).scale(0.22).move_to(parse)),
            Write(Text("chunk", color=TEAL).scale(0.22).move_to(chunk)),
            run_time=0.9,
        )
        self.play(Create(Arrow(raw.get_right(), parse.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(parse.get_right(), chunk.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: metadata and quality checks
        meta = RoundedRectangle(width=2.5, height=0.66, corner_radius=0.08, color=BLUE_B).shift(RIGHT * 4.0 + UP * 0.5)
        qcheck = RoundedRectangle(width=2.5, height=0.66, corner_radius=0.08, color=GREEN_B).shift(RIGHT * 4.0 + DOWN * 0.7)
        self.play(FadeIn(meta, qcheck), run_time=0.8)
        self.play(
            Write(Text("metadata tags", color=BLUE_B).scale(0.2).move_to(meta)),
            Write(Text("quality checks", color=GREEN_B).scale(0.2).move_to(qcheck)),
            run_time=0.8,
        )
        self.play(Create(Arrow(chunk.get_right(), meta.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(chunk.get_right(), qcheck.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 3: embeddings into vector space
        self.play(FadeOut(VGroup(raw, parse, chunk, meta, qcheck, *self.mobjects[1:])), run_time=0.8)
        dots = VGroup(*[Dot(color=TEAL_B).shift(np.array([np.random.uniform(-2.8, 2.8), np.random.uniform(-1.8, 1.8), 0])) for _ in range(16)])
        self.play(FadeIn(dots), run_time=0.9)
        embed = Text("embeddings", color=TEAL_B).scale(0.24).to_edge(LEFT).shift(UP * 1.5)
        self.play(Write(embed), run_time=0.7)
        query = Dot(color=YELLOW).shift(LEFT * 0.2 + UP * 0.1)
        self.play(FadeIn(query), run_time=0.6)
        self.play(*[Indicate(d, color=YELLOW) for d in sorted(dots, key=lambda d: np.linalg.norm(d.get_center() - query.get_center()))[:3]], run_time=1.0)
        self.wait(0.5)

        # Scene 4: Chroma index and top-k retrieval
        self.play(FadeOut(VGroup(dots, query, embed, *self.mobjects[1:])), run_time=0.8)
        chroma = RoundedRectangle(width=2.8, height=1.0, corner_radius=0.12, color=PURPLE_B).shift(LEFT * 0.7)
        result = RoundedRectangle(width=2.6, height=1.0, corner_radius=0.12, color=GREEN).shift(RIGHT * 3.1)
        self.play(FadeIn(chroma, result), run_time=0.8)
        self.play(
            Write(Text("Chroma DB", color=PURPLE_B).scale(0.24).move_to(chroma)),
            Write(Text("top-k chunks", color=GREEN).scale(0.22).move_to(result)),
            run_time=0.8,
        )
        self.play(Create(Arrow(chroma.get_right(), result.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: smoke test and readiness gate
        self.play(FadeOut(VGroup(chroma, result, *self.mobjects[1:])), run_time=0.8)
        smoke = RoundedRectangle(width=3.0, height=0.76, corner_radius=0.1, color=BLUE_B).shift(LEFT * 2.4)
        gate = RoundedRectangle(width=3.0, height=0.76, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.4)
        self.play(FadeIn(smoke, gate), run_time=0.9)
        self.play(
            Write(Text("retrieval smoke test", color=BLUE_B).scale(0.2).move_to(smoke)),
            Write(Text("index ready gate", color=GREEN).scale(0.22).move_to(gate)),
            run_time=0.8,
        )
        self.play(Create(Arrow(smoke.get_right(), gate.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 6 ingestion/index complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
