from manim import *
import numpy as np


class AdvancedRetrievalToolsAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: baseline vs HyDE branch
        title = Text("HyDE Branching to Tool-Validated Output", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        query = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=BLUE).shift(LEFT * 4.0)
        base = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=TEAL).shift(LEFT * 1.2 + UP * 0.6)
        hyde = RoundedRectangle(width=2.2, height=0.72, corner_radius=0.1, color=PURPLE).shift(LEFT * 1.2 + DOWN * 0.6)
        self.play(FadeIn(query, base, hyde), run_time=0.9)
        self.play(
            Write(Text("query", color=BLUE).scale(0.22).move_to(query)),
            Write(Text("baseline", color=TEAL).scale(0.2).move_to(base)),
            Write(Text("HyDE", color=PURPLE).scale(0.22).move_to(hyde)),
            run_time=0.9,
        )
        self.play(Create(Arrow(query.get_right(), base.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(query.get_right(), hyde.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 2: hybrid fusion and rerank
        fusion = RoundedRectangle(width=2.4, height=0.74, corner_radius=0.1, color=GREEN).shift(RIGHT * 1.8)
        rerank = RoundedRectangle(width=2.4, height=0.74, corner_radius=0.1, color=YELLOW_B).shift(RIGHT * 4.2)
        self.play(FadeIn(fusion, rerank), run_time=0.8)
        self.play(
            Write(Text("hybrid fusion", color=GREEN).scale(0.2).move_to(fusion)),
            Write(Text("rerank", color=YELLOW_B).scale(0.2).move_to(rerank)),
            run_time=0.8,
        )
        self.play(Create(Arrow(base.get_right(), fusion.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(hyde.get_right(), fusion.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(fusion.get_right(), rerank.get_left(), buff=0.08, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 3: generator invokes tool
        self.play(FadeOut(VGroup(query, base, hyde, fusion, rerank, *self.mobjects[1:])), run_time=0.8)
        ctx = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=TEAL_B).shift(LEFT * 3.8)
        gen = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=BLUE_B)
        tool = RoundedRectangle(width=2.3, height=0.72, corner_radius=0.1, color=ORANGE).shift(RIGHT * 3.8)
        self.play(FadeIn(ctx, gen, tool), run_time=0.9)
        self.play(
            Write(Text("context", color=TEAL_B).scale(0.22).move_to(ctx)),
            Write(Text("generator", color=BLUE_B).scale(0.22).move_to(gen)),
            Write(Text("tool call", color=ORANGE).scale(0.22).move_to(tool)),
            run_time=0.9,
        )
        self.play(Create(Arrow(ctx.get_right(), gen.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(gen.get_right(), tool.get_left(), buff=0.08, color=GRAY_B)), Create(Arrow(tool.get_bottom(), gen.get_bottom(), buff=1.4, color=GRAY_B)), run_time=0.9)
        self.wait(0.5)

        # Scene 4: postprocess schema + citations
        post = RoundedRectangle(width=3.0, height=0.76, corner_radius=0.1, color=GREEN_B).shift(LEFT * 1.8 + DOWN * 1.4)
        cite = RoundedRectangle(width=3.0, height=0.76, corner_radius=0.1, color=PURPLE_B).shift(RIGHT * 1.8 + DOWN * 1.4)
        self.play(FadeIn(post, cite), run_time=0.8)
        self.play(
            Write(Text("schema validator", color=GREEN_B).scale(0.2).move_to(post)),
            Write(Text("citation checker", color=PURPLE_B).scale(0.2).move_to(cite)),
            run_time=0.8,
        )
        self.play(Create(Arrow(gen.get_bottom(), post.get_top(), buff=0.08, color=GRAY_B)), Create(Arrow(post.get_right(), cite.get_left(), buff=0.08, color=GRAY_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: readiness gate
        self.play(FadeOut(VGroup(ctx, gen, tool, post, cite, *self.mobjects[1:])), run_time=0.8)
        stable = RoundedRectangle(width=2.9, height=0.76, corner_radius=0.1, color=GREEN).shift(LEFT * 2.6)
        nextm = RoundedRectangle(width=2.9, height=0.76, corner_radius=0.1, color=BLUE).shift(RIGHT * 2.6)
        self.play(FadeIn(stable, nextm), run_time=0.9)
        self.play(
            Write(Text("tool flow stable", color=GREEN).scale(0.22).move_to(stable)),
            Write(Text("agent module next", color=BLUE).scale(0.22).move_to(nextm)),
            run_time=0.8,
        )
        self.play(Create(Arrow(stable.get_right(), nextm.get_left(), buff=0.08, color=GRAY_B)), run_time=0.7)
        self.play(Write(Text("Day 7 advanced retrieval complete", color=WHITE).scale(0.26).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
