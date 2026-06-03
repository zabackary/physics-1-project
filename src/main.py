from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService


class OpeningScene(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService())

        t1 = Text("What are collisions?")
        self.play(Write(t1))
        self.wait(1)

        self.next_section(skip_animations=True)

        t2 = Text("Collisions occur when two objects 'hit' each other.", font_size=18)
        self.play(Transform(t1, t2))

        self.wait(2)

        t3 = MarkupText(
            "To understand collisions, we must first start by examining <b>momentum</b>.",
            font_size=18,
        )
        self.play(FadeTransform(t1, t3))
        self.wait(2)

        self.next_section()

        with self.voiceover(
            "Momentum is a property of objects describing the product of its mass and velocity."
        ):
            t4 = Text(
                "Momentum is the product of an object's mass and velocity.",
                font_size=18,
            ).shift(UP * 3)
            self.play(Transform(t3, t4))

        with self.voiceover("It is measured in kilogram-meters-per-second."):
            momentum_eq = MathTex("{{ p }} = {{ m }} \\cdot {{ v }}").scale(2)
            self.play(Write(momentum_eq))

        with self.voiceover(
            "For example, if an object were to have mass 1 kg and velocity 2 m/s in the left -- negative -- direction, it would have a momentum of negative one."
        ):
            object = Rectangle(
                width=2, height=2, color=RED, fill_color=RED, fill_opacity=0.4
            ).move_to(DOWN * 2)
            self.play(Create(object))

            t_mass_label = MathTex("m = 1 kg").move_to(object).scale(0.5)
            velocity_arrow = Arrow(
                start=object.get_right(), end=object.get_right() + RIGHT * 2, buff=0
            ).set_color(RED)
            self.play(GrowArrow(velocity_arrow))
            t_velocity_label = (
                MathTex("v = 2 m/s")
                .scale(0.5)
                .move_to(velocity_arrow.get_center() + UP * 0.5)
            )
            self.play(Write(t_velocity_label), Write(t_mass_label))
            self.wait(2)

            momentum_eq_example = MathTex(
                "{{ p }} = {{ 1 kg }} \\cdot {{ 2 m/s }}"
            ).scale(2)
            self.play(TransformMatchingTex(momentum_eq, momentum_eq_example))
            self.wait(2)

            momentum_eq_solved = MathTex(
                r"{{ p }} = {{ 2 \unit{\kilo\gram\meter\per\second}}}"
            ).scale(2)

            self.play(
                object.animate(rate_func=rate_functions.ease_out_cubic).shift(  # type: ignore
                    RIGHT * 12
                ),
                FadeOut(velocity_arrow),
                FadeOut(t_velocity_label),
                FadeOut(t_mass_label),
            )
