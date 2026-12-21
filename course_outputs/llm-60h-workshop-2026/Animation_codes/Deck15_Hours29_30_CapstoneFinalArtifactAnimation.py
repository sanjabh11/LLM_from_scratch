from manim import *
import numpy as np


class CapstoneFinalArtifactAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: aligned checkpoint into quantization and merge branches
        title = Text("Capstone Final Artifact and Evidence Gate", color=WHITE).scale(0.5).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        aligned = RoundedRectangle(width=2.4, height=0.75, corner_radius=0.1, color=GREEN).shift(LEFT * 4.0)
        quant = RoundedRectangle(width=2.4, height=0.75, corner_radius=0.1, color=ORANGE).shift(LEFT * 0.7 + UP * 0.7)
        merge = RoundedRectangle(width=2.4, height=0.75, corner_radius=0.1, color=PURPLE).shift(LEFT * 0.7 + DOWN * 0.7)
        self.play(FadeIn(aligned, quant, merge), run_time=0.9)
        self.play(
            Write(Text("Aligned ckpt", color=GREEN).scale(0.23).move_to(aligned)),
            Write(Text("Quantize", color=ORANGE).scale(0.23).move_to(quant)),
            Write(Text("Merge", color=PURPLE).scale(0.23).move_to(merge)),
            run_time=0.9,
        )
        self.play(
            Create(Arrow(aligned.get_right(), quant.get_left(), buff=0.08, color=GRAY_B)),
            Create(Arrow(aligned.get_right(), merge.get_left(), buff=0.08, color=GRAY_B)),
            run_time=0.8,
        )
        self.wait(0.5)

        # Scene 2: candidate benchmark board
        cand_a = RoundedRectangle(width=2.5, height=1.55, corner_radius=0.1, color=BLUE_B).shift(RIGHT * 2.9 + UP * 0.75)
        cand_b = RoundedRectangle(width=2.5, height=1.55, corner_radius=0.1, color=TEAL_B).shift(RIGHT * 2.9 + DOWN * 0.95)
        self.play(FadeIn(cand_a, cand_b), run_time=0.8)
        self.play(
            Write(Text("Candidate A", color=BLUE_B).scale(0.2).move_to(cand_a).shift(UP * 0.47)),
            Write(Text("Candidate B", color=TEAL_B).scale(0.2).move_to(cand_b).shift(UP * 0.47)),
            run_time=0.8,
        )
        stats_a = Text("quality 72.1\nlat 1.3s\nmem 9.8GB", color=WHITE).scale(0.18).move_to(cand_a).shift(DOWN * 0.1)
        stats_b = Text("quality 71.7\nlat 1.1s\nmem 8.7GB", color=WHITE).scale(0.18).move_to(cand_b).shift(DOWN * 0.1)
        self.play(Write(stats_a), Write(stats_b), run_time=1.0)
        self.wait(0.5)

        # Scene 3: final evaluation board and error buckets
        self.play(FadeOut(VGroup(aligned, quant, merge, cand_a, cand_b, stats_a, stats_b, *self.mobjects[1:])), run_time=0.8)
        eval_board = RoundedRectangle(width=4.8, height=2.1, corner_radius=0.12, color=GREEN_B).shift(LEFT * 2.0)
        buckets = VGroup(
            RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=ORANGE),
            RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=YELLOW),
            RoundedRectangle(width=2.1, height=0.62, corner_radius=0.08, color=RED_B),
        ).arrange(DOWN, buff=0.2).shift(RIGHT * 3.2)
        self.play(FadeIn(eval_board, buckets), run_time=0.9)
        self.play(
            Write(Text("Final eval\nbenchmark + demo prompts", color=WHITE).scale(0.21).move_to(eval_board)),
            Write(Text("factual", color=ORANGE).scale(0.2).move_to(buckets[0])),
            Write(Text("format", color=YELLOW).scale(0.2).move_to(buckets[1])),
            Write(Text("safety", color=RED_B).scale(0.2).move_to(buckets[2])),
            run_time=1.0,
        )
        self.wait(0.5)

        # Scene 4: decision gate with fallback option
        self.play(FadeOut(VGroup(eval_board, buckets, *self.mobjects[1:])), run_time=0.8)
        gate = RoundedRectangle(width=3.3, height=0.86, corner_radius=0.1, color=GREEN).shift(UP * 0.35)
        deploy = RoundedRectangle(width=2.6, height=0.68, corner_radius=0.09, color=GREEN_B).shift(LEFT * 2.5 + DOWN * 1.1)
        fallback = RoundedRectangle(width=2.6, height=0.68, corner_radius=0.09, color=RED_B).shift(RIGHT * 2.5 + DOWN * 1.1)
        self.play(FadeIn(gate, deploy, fallback), run_time=0.9)
        self.play(
            Write(Text("Evidence Gate", color=GREEN).scale(0.25).move_to(gate)),
            Write(Text("Deploy artifact", color=GREEN_B).scale(0.2).move_to(deploy)),
            Write(Text("Fallback runtime", color=RED_B).scale(0.2).move_to(fallback)),
            run_time=0.9,
        )
        self.play(Create(Arrow(gate.get_bottom(), deploy.get_top(), buff=0.08, color=GREEN_B)), Create(Arrow(gate.get_bottom(), fallback.get_top(), buff=0.08, color=RED_B)), run_time=0.8)
        self.wait(0.5)

        # Scene 5: reproducibility bundle export
        self.play(FadeOut(VGroup(gate, deploy, fallback, *self.mobjects[1:])), run_time=0.8)
        bundle = RoundedRectangle(width=4.0, height=2.2, corner_radius=0.12, color=BLUE_B)
        files = Text("configs\ncheckpoints\nmetrics\nreport", color=WHITE).scale(0.22).move_to(bundle)
        export = RoundedRectangle(width=3.2, height=0.62, corner_radius=0.08, color=GREEN).next_to(bundle, DOWN, buff=0.25)
        self.play(FadeIn(bundle, export), run_time=0.9)
        self.play(Write(Text("repro_bundle/", color=BLUE_B).scale(0.26).move_to(bundle).shift(UP * 0.75)), Write(files), run_time=0.9)
        self.play(Write(Text("export complete", color=GREEN).scale(0.22).move_to(export)), run_time=0.8)
        self.play(Write(Text("Day 5 capstone complete", color=WHITE).scale(0.28).to_edge(DOWN)), run_time=0.8)
        self.wait(1.1)
