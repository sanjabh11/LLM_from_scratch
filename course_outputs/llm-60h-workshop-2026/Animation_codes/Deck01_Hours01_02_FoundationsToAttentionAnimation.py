from manim import *


class FoundationsToAttentionAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Course bridge (Hours 1 -> 2)
        title = Text("Hours 1-2: Foundations to Attention", color=WHITE).scale(0.6).to_edge(UP)
        nodes = VGroup(
            RoundedRectangle(width=2.6, height=0.8, corner_radius=0.12, color=BLUE),
            RoundedRectangle(width=2.6, height=0.8, corner_radius=0.12, color=TEAL),
            RoundedRectangle(width=2.6, height=0.8, corner_radius=0.12, color=PURPLE),
        ).arrange(RIGHT, buff=0.6).move_to(ORIGIN + DOWN * 0.4)
        labels = VGroup(
            Text("Python + Tensors", color=BLUE).scale(0.34).move_to(nodes[0]),
            Text("NN Training Loop", color=TEAL).scale(0.34).move_to(nodes[1]),
            Text("Tokenization + Attention", color=PURPLE).scale(0.32).move_to(nodes[2]),
        )
        arrows = VGroup(
            Arrow(nodes[0].get_right(), nodes[1].get_left(), buff=0.1, color=GRAY_B),
            Arrow(nodes[1].get_right(), nodes[2].get_left(), buff=0.1, color=GRAY_B),
        )
        self.play(Write(title), run_time=1.0)
        self.play(Create(nodes), run_time=1.2)
        self.play(Write(labels), Create(arrows), run_time=1.2)
        self.wait(1.0)

        # Scene 2: Tensor to neural layer flow
        tensor = Matrix(
            [["1.2", "0.4", "-0.8"], ["0.7", "-0.1", "0.9"]],
            left_bracket="[",
            right_bracket="]",
            element_alignment_corner=ORIGIN,
        ).scale(0.55).to_edge(LEFT).shift(DOWN * 0.2)
        tensor_label = Text("Batch Tensor", color=BLUE).scale(0.34).next_to(tensor, DOWN, buff=0.2)

        layer1 = VGroup(*[Dot(color=TEAL, radius=0.08) for _ in range(4)]).arrange(DOWN, buff=0.33).move_to(LEFT * 0.3)
        layer2 = VGroup(*[Dot(color=TEAL, radius=0.08) for _ in range(3)]).arrange(DOWN, buff=0.42).move_to(RIGHT * 1.2)
        edges = VGroup()
        for a in layer1:
            for b in layer2:
                edges.add(Line(a.get_center(), b.get_center(), color=GRAY_C, stroke_opacity=0.5))
        nn_label = Text("Forward Pass", color=TEAL).scale(0.34).next_to(layer2, DOWN, buff=0.4)

        in_arrow = Arrow(tensor.get_right(), layer1.get_left(), buff=0.12, color=BLUE_B)
        out_arrow = Arrow(layer2.get_right(), RIGHT * 3.5, buff=0.12, color=GREEN)
        out_text = Text("Prediction", color=GREEN).scale(0.32).next_to(out_arrow, UP, buff=0.1)

        self.play(FadeOut(labels), FadeOut(nodes), FadeOut(arrows), run_time=0.8)
        self.play(FadeIn(tensor), Write(tensor_label), run_time=1.0)
        self.play(Create(in_arrow), FadeIn(layer1), run_time=1.0)
        self.play(Create(edges), FadeIn(layer2), Write(nn_label), run_time=1.2)
        self.play(Create(out_arrow), Write(out_text), run_time=0.8)
        self.wait(0.8)

        # Scene 3: Loss and gradient descent intuition
        self.play(
            FadeOut(VGroup(tensor, tensor_label, layer1, layer2, edges, in_arrow, out_arrow, out_text, nn_label)),
            run_time=0.8,
        )
        plane = NumberPlane(
            x_range=[-4, 4, 1],
            y_range=[-2, 4, 1],
            x_length=6.5,
            y_length=4.2,
            background_line_style={"stroke_color": GRAY_E, "stroke_width": 1, "stroke_opacity": 0.35},
            axis_config={"color": GRAY_B},
        ).shift(DOWN * 0.3)
        curve = FunctionGraph(lambda x: 0.20 * (x + 2.2) ** 2 - 1.1, x_range=[-3.8, 2.0], color=YELLOW)
        ball = Dot(curve.point_from_proportion(0.05), color=RED, radius=0.09)
        loss_label = Text("Loss decreases with better updates", color=YELLOW).scale(0.33).next_to(plane, UP, buff=0.18)
        self.play(Create(plane), Create(curve), Write(loss_label), run_time=1.2)
        self.play(MoveAlongPath(ball, curve), run_time=2.0, rate_func=smooth)
        self.wait(0.8)

        # Scene 4: Tokenization and BPE merges
        self.play(FadeOut(VGroup(plane, curve, ball, loss_label)), run_time=0.8)
        sentence = Text("large language models learn patterns", color=WHITE).scale(0.42).to_edge(UP)
        tok1 = VGroup(*[RoundedRectangle(width=1.1, height=0.5, corner_radius=0.08, color=BLUE_C) for _ in range(5)]).arrange(
            RIGHT, buff=0.15
        ).move_to(UP * 0.3)
        tok1_labels = VGroup(
            Text("large", color=BLUE_C).scale(0.25).move_to(tok1[0]),
            Text("language", color=BLUE_C).scale(0.21).move_to(tok1[1]),
            Text("mod", color=BLUE_C).scale(0.25).move_to(tok1[2]),
            Text("els", color=BLUE_C).scale(0.25).move_to(tok1[3]),
            Text("...", color=BLUE_C).scale(0.28).move_to(tok1[4]),
        )
        merge_arrow = Arrow(UP * -0.1 + LEFT * 1.3, DOWN * 1.0 + LEFT * 0.3, color=TEAL)
        tok2 = RoundedRectangle(width=2.2, height=0.55, corner_radius=0.08, color=TEAL).move_to(DOWN * 1.3 + LEFT * 0.1)
        tok2_label = Text("model", color=TEAL).scale(0.33).move_to(tok2)
        bpe = Text("BPE merges frequent pairs", color=TEAL).scale(0.32).next_to(tok2, DOWN, buff=0.2)
        self.play(Write(sentence), run_time=0.8)
        self.play(Create(tok1), Write(tok1_labels), run_time=1.2)
        self.play(Create(merge_arrow), TransformFromCopy(tok1[2], tok2), run_time=1.0)
        self.play(Write(tok2_label), Write(bpe), run_time=0.9)
        self.wait(0.7)

        # Scene 5: Q-K-V and attention matrix
        self.play(FadeOut(VGroup(sentence, tok1, tok1_labels, merge_arrow, tok2, tok2_label, bpe)), run_time=0.8)
        token_vec = Matrix([["0.8"], ["-0.2"], ["1.1"], ["0.5"]]).scale(0.55).to_edge(LEFT).shift(UP * 0.2)
        token_label = Text("Token Embedding", color=WHITE).scale(0.3).next_to(token_vec, DOWN, buff=0.2)
        q_box = RoundedRectangle(width=1.3, height=0.6, corner_radius=0.08, color=BLUE).move_to(LEFT * 1.0 + UP * 1.6)
        k_box = RoundedRectangle(width=1.3, height=0.6, corner_radius=0.08, color=TEAL).move_to(LEFT * 1.0 + UP * 0.7)
        v_box = RoundedRectangle(width=1.3, height=0.6, corner_radius=0.08, color=PURPLE).move_to(LEFT * 1.0 + DOWN * 0.2)
        q_text = Text("Query", color=BLUE).scale(0.28).move_to(q_box)
        k_text = Text("Key", color=TEAL).scale(0.28).move_to(k_box)
        v_text = Text("Value", color=PURPLE).scale(0.28).move_to(v_box)
        arrows_qkv = VGroup(
            Arrow(token_vec.get_right(), q_box.get_left(), buff=0.1, color=BLUE_B),
            Arrow(token_vec.get_right(), k_box.get_left(), buff=0.1, color=TEAL_B),
            Arrow(token_vec.get_right(), v_box.get_left(), buff=0.1, color=PURPLE_B),
        )

        score_matrix = Matrix([["2.1", "0.7", "1.4"], ["0.5", "2.3", "0.9"], ["1.0", "1.2", "2.0"]]).scale(0.5).move_to(
            RIGHT * 2.3 + UP * 0.5
        )
        score_title = Text("Attention Scores", color=YELLOW).scale(0.3).next_to(score_matrix, UP, buff=0.15)
        softmax_text = Text("Softmax -> weights sum to 1", color=GREEN).scale(0.3).next_to(score_matrix, DOWN, buff=0.2)
        final_line = Text("Tokens attend to what matters most", color=WHITE).scale(0.34).to_edge(DOWN)

        self.play(FadeIn(token_vec), Write(token_label), run_time=1.0)
        self.play(Create(arrows_qkv), FadeIn(q_box), FadeIn(k_box), FadeIn(v_box), Write(q_text), Write(k_text), Write(v_text), run_time=1.6)
        self.play(FadeIn(score_matrix), Write(score_title), run_time=1.0)
        self.play(Circumscribe(score_matrix, color=YELLOW, fade_out=True), run_time=0.8)
        self.play(Write(softmax_text), Write(final_line), run_time=1.0)
        self.wait(1.2)
