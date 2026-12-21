from manim import *
import numpy as np


class TransformerCoreAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        # Scene 1: Decoder block skeleton
        title = Text("Decoder to Sampling", color=WHITE).scale(0.58).to_edge(UP)
        emb = RoundedRectangle(width=2.2, height=0.65, corner_radius=0.08, color=BLUE)
        emb_t = Text("Embeddings", color=BLUE).scale(0.3).move_to(emb)
        attn = RoundedRectangle(width=2.8, height=0.8, corner_radius=0.08, color=TEAL).next_to(emb, DOWN, buff=0.35)
        attn_t = Text("Masked Self-Attention", color=TEAL).scale(0.28).move_to(attn)
        ffn = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=PURPLE).next_to(attn, DOWN, buff=0.35)
        ffn_t = Text("Feed Forward", color=PURPLE).scale(0.3).move_to(ffn)
        ln = RoundedRectangle(width=2.0, height=0.55, corner_radius=0.08, color=GREEN).next_to(ffn, DOWN, buff=0.35)
        ln_t = Text("LayerNorm", color=GREEN).scale(0.28).move_to(ln)
        flow = VGroup(
            Arrow(emb.get_bottom(), attn.get_top(), buff=0.06, color=GRAY_B),
            Arrow(attn.get_bottom(), ffn.get_top(), buff=0.06, color=GRAY_B),
            Arrow(ffn.get_bottom(), ln.get_top(), buff=0.06, color=GRAY_B),
        )
        self.play(Write(title), FadeIn(emb), Write(emb_t), run_time=1.0)
        self.play(FadeIn(attn), Write(attn_t), Create(flow[0]), run_time=1.0)
        self.play(FadeIn(ffn), Write(ffn_t), Create(flow[1]), run_time=0.9)
        self.play(FadeIn(ln), Write(ln_t), Create(flow[2]), run_time=0.9)
        self.wait(0.8)

        # Scene 2: Positional signal overlay
        pos = Axes(x_range=[0, 8, 1], y_range=[-1.4, 1.4, 1], x_length=5.2, y_length=2.0, axis_config={"color": GRAY_B})
        pos.shift(RIGHT * 3.1 + DOWN * 0.6)
        s1 = pos.plot(lambda x: np.sin(x), x_range=[0, 8], color=YELLOW)
        s2 = pos.plot(lambda x: np.cos(0.7 * x), x_range=[0, 8], color=BLUE_B)
        ptxt = Text("Positional signals", color=YELLOW).scale(0.27).next_to(pos, UP, buff=0.1)
        self.play(Create(pos), Create(s1), Create(s2), Write(ptxt), run_time=1.4)
        self.wait(0.7)

        # Scene 3: Multi-head split and merge
        self.play(FadeOut(VGroup(emb, emb_t, attn, attn_t, ffn, ffn_t, ln, ln_t, flow, pos, s1, s2, ptxt)), run_time=0.8)
        token = RoundedRectangle(width=1.9, height=0.65, corner_radius=0.08, color=BLUE).shift(LEFT * 4)
        token_t = Text("Token", color=BLUE).scale(0.28).move_to(token)
        heads = VGroup(*[RoundedRectangle(width=1.4, height=0.55, corner_radius=0.08, color=c) for c in [TEAL, PURPLE, GREEN]])
        heads.arrange(DOWN, buff=0.45).shift(LEFT * 1.2)
        ht = VGroup(
            Text("Head 1", color=TEAL).scale(0.24).move_to(heads[0]),
            Text("Head 2", color=PURPLE).scale(0.24).move_to(heads[1]),
            Text("Head 3", color=GREEN).scale(0.24).move_to(heads[2]),
        )
        merge = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=YELLOW).shift(RIGHT * 2.7)
        merge_t = Text("Concat + Project", color=YELLOW).scale(0.26).move_to(merge)
        links = VGroup(
            Arrow(token.get_right(), heads[0].get_left(), buff=0.08, color=TEAL_B),
            Arrow(token.get_right(), heads[1].get_left(), buff=0.08, color=PURPLE_B),
            Arrow(token.get_right(), heads[2].get_left(), buff=0.08, color=GREEN_B),
            Arrow(heads[0].get_right(), merge.get_left(), buff=0.08, color=TEAL_B),
            Arrow(heads[1].get_right(), merge.get_left(), buff=0.08, color=PURPLE_B),
            Arrow(heads[2].get_right(), merge.get_left(), buff=0.08, color=GREEN_B),
        )
        self.play(FadeIn(token), Write(token_t), run_time=0.7)
        self.play(FadeIn(heads), Write(ht), Create(links[:3]), run_time=1.0)
        self.play(FadeIn(merge), Write(merge_t), Create(links[3:]), run_time=1.0)
        self.wait(0.7)

        # Scene 4: Autoregressive loop
        self.play(FadeOut(VGroup(token, token_t, heads, ht, merge, merge_t, links)), run_time=0.7)
        seq = VGroup(*[RoundedRectangle(width=0.9, height=0.52, corner_radius=0.06, color=BLUE_C) for _ in range(5)]).arrange(RIGHT, buff=0.16)
        seq.shift(UP * 0.4)
        seq_t = VGroup(*[Text(t, color=BLUE_C).scale(0.22).move_to(b) for t, b in zip(["The", "model", "predicts", "next", "?"], seq)])
        loop_arrow = CurvedArrow(seq[-1].get_bottom() + DOWN * 0.1, seq[0].get_bottom() + DOWN * 0.1, angle=-2.2, color=GRAY_B)
        loop_t = Text("Append and repeat", color=WHITE).scale(0.27).next_to(loop_arrow, DOWN, buff=0.05)
        self.play(FadeIn(seq), Write(seq_t), run_time=1.0)
        self.play(Create(loop_arrow), Write(loop_t), run_time=1.0)
        self.wait(0.7)

        # Scene 5: Greedy vs top-p
        self.play(FadeOut(VGroup(seq, seq_t, loop_arrow, loop_t)), run_time=0.7)
        left_title = Text("Greedy", color=TEAL).scale(0.34).move_to(LEFT * 2.7 + UP * 1.5)
        right_title = Text("Top-p", color=PURPLE).scale(0.34).move_to(RIGHT * 2.7 + UP * 1.5)
        probs = [0.42, 0.24, 0.18, 0.10, 0.06]
        l_bars = VGroup(*[Rectangle(width=0.45, height=2.4 * p, color=TEAL, fill_opacity=0.65) for p in probs]).arrange(RIGHT, buff=0.12).move_to(LEFT * 2.7 + DOWN * 0.1)
        r_bars = VGroup(*[Rectangle(width=0.45, height=2.4 * p, color=PURPLE, fill_opacity=0.65) for p in probs]).arrange(RIGHT, buff=0.12).move_to(RIGHT * 2.7 + DOWN * 0.1)
        pick = SurroundingRectangle(l_bars[0], color=YELLOW, buff=0.04)
        nuc = SurroundingRectangle(VGroup(r_bars[0], r_bars[1], r_bars[2]), color=YELLOW, buff=0.06)
        end = Text("Control randomness to balance quality and diversity", color=WHITE).scale(0.3).to_edge(DOWN)
        self.play(Write(left_title), Write(right_title), FadeIn(l_bars), FadeIn(r_bars), run_time=1.2)
        self.play(Create(pick), Create(nuc), run_time=1.0)
        self.play(Write(end), run_time=0.8)
        self.wait(1.2)
