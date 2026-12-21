from manim import *


class DebugSamplingAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        title = Text("Decode, Sample, Debug", color=WHITE).scale(0.58).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # Scene 1: decode pipeline
        blocks = VGroup(
            RoundedRectangle(width=1.9, height=0.6, corner_radius=0.08, color=BLUE),
            RoundedRectangle(width=1.9, height=0.6, corner_radius=0.08, color=TEAL),
            RoundedRectangle(width=1.9, height=0.6, corner_radius=0.08, color=PURPLE),
            RoundedRectangle(width=1.9, height=0.6, corner_radius=0.08, color=GREEN),
        ).arrange(RIGHT, buff=0.35).shift(UP * 0.4)
        txt = VGroup(
            Text("Prompt", color=BLUE).scale(0.24).move_to(blocks[0]),
            Text("Decoder", color=TEAL).scale(0.24).move_to(blocks[1]),
            Text("Logits", color=PURPLE).scale(0.24).move_to(blocks[2]),
            Text("Token", color=GREEN).scale(0.24).move_to(blocks[3]),
        )
        arrows = VGroup(*[Arrow(blocks[i].get_right(), blocks[i + 1].get_left(), buff=0.08, color=GRAY_B) for i in range(3)])
        self.play(Create(blocks), Write(txt), run_time=1.0)
        self.play(Create(arrows), run_time=0.9)
        self.wait(0.7)

        # Scene 2: sampling controls
        temp = NumberLine(x_range=[0.2, 1.6, 0.2], length=4.2, color=TEAL).shift(LEFT * 2.5 + DOWN * 1.1)
        knob = Dot(temp.n2p(0.9), color=YELLOW)
        kbox = RoundedRectangle(width=2.3, height=0.65, corner_radius=0.08, color=PURPLE).shift(RIGHT * 2.4 + DOWN * 1.1)
        kt = Text("top-k / top-p", color=PURPLE).scale(0.26).move_to(kbox)
        tt = Text("temperature", color=TEAL).scale(0.24).next_to(temp, UP, buff=0.1)
        self.play(Create(temp), FadeIn(knob), FadeIn(kbox), Write(kt), Write(tt), run_time=1.1)
        self.play(knob.animate.move_to(temp.n2p(1.3)), run_time=0.8)
        self.play(knob.animate.move_to(temp.n2p(0.5)), run_time=0.8)
        self.wait(0.6)

        # Scene 3: error states
        self.play(FadeOut(VGroup(temp, knob, kbox, kt, tt)), run_time=0.6)
        errs = VGroup(
            RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=RED),
            RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=ORANGE),
            RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=RED_E),
        ).arrange(DOWN, buff=0.35).shift(DOWN * 0.3)
        et = VGroup(
            Text("Repetition Loop", color=RED).scale(0.25).move_to(errs[0]),
            Text("Topic Drift", color=ORANGE).scale(0.25).move_to(errs[1]),
            Text("OOM Risk", color=RED_E).scale(0.25).move_to(errs[2]),
        )
        self.play(FadeIn(errs), Write(et), run_time=1.1)
        self.play(*[Indicate(e, color=YELLOW) for e in errs], run_time=1.0)
        self.wait(0.6)

        # Scene 4: triage
        self.play(FadeOut(VGroup(errs, et)), run_time=0.6)
        root = RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=BLUE).shift(LEFT * 3.2)
        root_t = Text("Symptom", color=BLUE).scale(0.26).move_to(root)
        mid = RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=TEAL)
        mid_t = Text("Root Cause", color=TEAL).scale(0.26).move_to(mid)
        fix = RoundedRectangle(width=2.3, height=0.68, corner_radius=0.08, color=GREEN).shift(RIGHT * 3.2)
        fix_t = Text("Fix", color=GREEN).scale(0.26).move_to(fix)
        self.play(FadeIn(root, mid, fix), Write(root_t), Write(mid_t), Write(fix_t), run_time=1.0)
        self.play(Create(Arrow(root.get_right(), mid.get_left(), buff=0.1, color=GRAY_B)), Create(Arrow(mid.get_right(), fix.get_left(), buff=0.1, color=GRAY_B)), run_time=0.8)
        self.wait(0.7)

        # Scene 5: stable state
        self.play(FadeOut(VGroup(root, root_t, mid, mid_t, fix, fix_t, *self.mobjects[1:])), run_time=0.7)
        stable = RoundedRectangle(width=4.8, height=1.0, corner_radius=0.1, color=GREEN).shift(DOWN * 0.1)
        st = Text("Stable Generation Restored", color=GREEN).scale(0.34).move_to(stable)
        check = Text("Validated settings + clean outputs", color=WHITE).scale(0.28).next_to(stable, DOWN, buff=0.2)
        self.play(FadeIn(stable), Write(st), run_time=0.9)
        self.play(Write(check), Circumscribe(stable, color=YELLOW, fade_out=True), run_time=1.0)
        self.wait(1.2)
