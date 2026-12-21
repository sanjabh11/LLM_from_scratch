from manim import *


class PostTrainingDataAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        title = Text("Instruction Data Factory", color=WHITE).scale(0.58).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # Scene 1: seed prompts
        seeds = VGroup(*[RoundedRectangle(width=2.0, height=0.55, corner_radius=0.08, color=BLUE) for _ in range(3)]).arrange(DOWN, buff=0.25).shift(LEFT * 4)
        st = Text("Seed Prompts", color=BLUE).scale(0.28).next_to(seeds, UP, buff=0.1)
        gen = RoundedRectangle(width=2.5, height=1.0, corner_radius=0.1, color=TEAL).shift(LEFT * 0.8)
        gt = Text("Generation Engine", color=TEAL).scale(0.27).move_to(gen)
        self.play(FadeIn(seeds), Write(st), FadeIn(gen), Write(gt), run_time=1.0)
        self.play(*[Create(Arrow(s.get_right(), gen.get_left(), buff=0.1, color=GRAY_B)) for s in seeds], run_time=1.0)

        # Scene 2: schema + safety gates
        schema = RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=PURPLE).shift(RIGHT * 2.4 + UP * 0.55)
        safety = RoundedRectangle(width=2.2, height=0.62, corner_radius=0.08, color=GREEN).shift(RIGHT * 2.4 + DOWN * 0.55)
        self.play(FadeIn(schema, safety), run_time=0.8)
        self.play(Write(Text("Schema", color=PURPLE).scale(0.24).move_to(schema)), Write(Text("Safety", color=GREEN).scale(0.24).move_to(safety)), run_time=0.8)
        self.play(Create(Arrow(gen.get_right(), schema.get_left(), buff=0.1, color=GRAY_B)), Create(Arrow(gen.get_right(), safety.get_left(), buff=0.1, color=GRAY_B)), run_time=0.8)

        # Scene 3: duplicate collapse
        dup_nodes = VGroup(*[Dot(color=BLUE_B, radius=0.06) for _ in range(12)]).arrange_in_grid(3, 4, buff=0.25).shift(DOWN * 1.8 + LEFT * 0.8)
        cluster = SurroundingRectangle(VGroup(dup_nodes[1], dup_nodes[5], dup_nodes[9]), color=YELLOW, buff=0.08)
        self.play(FadeIn(dup_nodes), run_time=0.7)
        self.play(Create(cluster), Write(Text("Near-duplicates", color=YELLOW).scale(0.24).next_to(cluster, DOWN, buff=0.06)), run_time=0.8)

        # Scene 4: scoring and selection
        score = RoundedRectangle(width=2.3, height=0.75, corner_radius=0.08, color=ORANGE).shift(RIGHT * 3.5 + DOWN * 1.8)
        sct = Text("Reward + Quality", color=ORANGE).scale(0.23).move_to(score)
        self.play(FadeIn(score), Write(sct), run_time=0.8)
        self.play(Create(Arrow(cluster.get_right(), score.get_left(), buff=0.1, color=GRAY_B)), run_time=0.7)

        # Scene 5: final dataset
        final = RoundedRectangle(width=3.2, height=0.9, corner_radius=0.1, color=GREEN).shift(RIGHT * 1.2)
        ft = Text("Curated Training Set", color=GREEN).scale(0.3).move_to(final)
        end = Text("Blend synthetic + organic, then train", color=WHITE).scale(0.28).to_edge(DOWN)
        self.play(FadeIn(final), Write(ft), run_time=0.9)
        self.play(Create(Arrow(score.get_top(), final.get_bottom(), buff=0.1, color=GRAY_B)), Write(end), run_time=0.9)
        self.wait(1.2)
