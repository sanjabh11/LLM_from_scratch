from manim import *


class QualityDebugAnimation(Scene):
    def construct(self):
        self.camera.background_color = "#0F0F0F"

        title = Text("Quality Funnel and Debug Loop", color=WHITE).scale(0.56).to_edge(UP)
        self.play(Write(title), run_time=0.8)

        # Scene 1: quality funnel
        top = Polygon([-4, 1.2, 0], [0, 1.2, 0], [-0.9, -1.2, 0], [-3.1, -1.2, 0], color=BLUE)
        label = Text("Raw Dataset", color=BLUE).scale(0.28).move_to(top.get_top() + DOWN * 0.2)
        self.play(Create(top), Write(label), run_time=1.0)

        # Scene 2: filter layers
        l1 = Line([-3.7, 0.35, 0], [-0.3, 0.35, 0], color=TEAL)
        l2 = Line([-3.4, -0.3, 0], [-0.6, -0.3, 0], color=PURPLE)
        l3 = Line([-3.15, -0.9, 0], [-0.85, -0.9, 0], color=GREEN)
        t1 = Text("Dedup", color=TEAL).scale(0.22).next_to(l1, RIGHT, buff=0.08)
        t2 = Text("Decontam", color=PURPLE).scale(0.22).next_to(l2, RIGHT, buff=0.08)
        t3 = Text("Reward Filter", color=GREEN).scale(0.22).next_to(l3, RIGHT, buff=0.08)
        self.play(Create(l1), Write(t1), run_time=0.7)
        self.play(Create(l2), Write(t2), run_time=0.7)
        self.play(Create(l3), Write(t3), run_time=0.7)

        # Scene 3: alerts
        alerts = VGroup(
            Text("Drift", color=RED).scale(0.25),
            Text("Leakage", color=RED).scale(0.25),
            Text("Noise", color=RED).scale(0.25),
        ).arrange(DOWN, buff=0.2).shift(RIGHT * 2.4 + UP * 0.3)
        alert_box = SurroundingRectangle(alerts, color=RED, buff=0.15)
        self.play(Write(alerts), Create(alert_box), run_time=1.0)
        self.play(Circumscribe(alert_box, color=RED, fade_out=True), run_time=0.8)

        # Scene 4: debug loop
        triage = RoundedRectangle(width=2.2, height=0.7, corner_radius=0.08, color=YELLOW).shift(RIGHT * 3.2 + DOWN * 0.9)
        tt = Text("Debug Triage", color=YELLOW).scale(0.25).move_to(triage)
        loop = CurvedArrow(triage.get_left(), top.get_right() + DOWN * 0.4, angle=2.0, color=ORANGE)
        lt = Text("Patch filters", color=ORANGE).scale(0.22).next_to(loop, UP, buff=0.05)
        self.play(FadeIn(triage), Write(tt), run_time=0.8)
        self.play(Create(loop), Write(lt), run_time=0.8)

        # Scene 5: clean output
        out = RoundedRectangle(width=3.0, height=0.9, corner_radius=0.1, color=GREEN).shift(RIGHT * 2.7 + DOWN * 1.9)
        ot = Text("Clean, Ready Dataset", color=GREEN).scale(0.29).move_to(out)
        prov = Text("Provenance + readiness tag", color=WHITE).scale(0.25).next_to(out, DOWN, buff=0.12)
        self.play(FadeIn(out), Write(ot), run_time=0.9)
        self.play(Create(Arrow(top.get_right() + DOWN * 1.0, out.get_left(), buff=0.1, color=GRAY_B)), Write(prov), run_time=0.9)
        self.wait(1.2)
