from typing import Callable

from manim import *

# from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService

from collision_animation import animate_system
from collision import CollisionObject, CollisionSystem
from fake_voiceover import FakeVoiceoverScene

VoiceoverScene = FakeVoiceoverScene


class OpeningScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        self.set_speech_service(GTTSService())

        with self.voiceover("What are collisions?"):
            t1 = Text("What are collisions?")
            self.play(Write(t1))
        self.wait(1)

        with self.voiceover(
            "Collisions happen all the time in our everyday lives, but today, we'll use a simpler definition: collisions are when two objects 'hit' each other."
        ):
            t2 = Text(
                "Collisions occur when two objects 'hit' each other.", font_size=18
            )
            self.play(Transform(t1, t2))

        with self.voiceover(
            "When the two boxes collide, they will exert forces on each other, causing their _momentum_ to change."
        ):

            box_1 = Rectangle(
                width=2, height=2, color=RED, fill_color=RED, fill_opacity=0.4
            ).shift(LEFT * 4)
            box_2 = Rectangle(
                width=2, height=2, color=BLUE, fill_color=BLUE, fill_opacity=0.4
            ).shift(RIGHT * 3)
            self.play(t1.animate.shift(UP * 3), Create(box_1), Create(box_2))

            self.play(
                box_1.animate(rate_function=rate_functions.ease_out_bounce).align_to(ORIGIN, RIGHT),  # type: ignore
                box_2.animate(rate_function=rate_functions.ease_out_bounce).align_to(ORIGIN, LEFT),  # type: ignore
            )

        self.play(FadeOut(t1), FadeOut(box_1), FadeOut(box_2))


class MomentumExplanationScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        self.set_speech_service(GTTSService())

        with self.voiceover("But what is momentum?"):
            t3 = MarkupText(
                "We must first start by examining <b>momentum</b>.",
            ).scale(0.9)
            self.play(SpiralIn(t3))
            self.wait(2)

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
            "For example, if an object were to have mass 2 kg and velocity 3 m/s in the left -- negative -- direction, it would have a momentum of negative six."
        ):
            object = Rectangle(
                width=2, height=2, color=RED, fill_color=RED, fill_opacity=0.4
            ).move_to(DOWN * 2)
            self.play(Create(object))

            t_mass_label = (
                MathTex(r"m = \qty{2}{\kilo\gram} }}").move_to(object).scale(0.5)
            )
            velocity_arrow = Arrow(
                start=object.get_left(), end=object.get_left() + LEFT * 2, buff=0
            ).set_color(RED)
            self.play(GrowArrow(velocity_arrow))
            t_velocity_label = (
                MathTex(r"v = \qty{-3}{\metre\per\second}")
                .scale(0.5)
                .move_to(velocity_arrow.get_center() + UP * 0.5)
            )
            self.play(Write(t_velocity_label), Write(t_mass_label))
            self.wait(1)

            momentum_eq_example = MathTex(
                r"{{ p }} = {{ \qty{2}{\kilo\gram} }} \cdot {{ \qty{-3}{\metre\per\second} }}"
            ).scale(2)
            self.play(TransformMatchingTex(momentum_eq, momentum_eq_example))
            self.wait(1)

            momentum_eq_solved = MathTex(
                r"{{ p }} = {{ \qty{-6}{\kilo\gram\metre\per\second} }}"
            ).scale(2)
            self.play(TransformMatchingTex(momentum_eq_example, momentum_eq_solved))

            self.play(
                object.animate(rate_func=rate_functions.ease_out_cubic).shift(  # type: ignore
                    LEFT * 12
                ),
                FadeOut(velocity_arrow),
                FadeOut(t_velocity_label),
                FadeOut(t_mass_label),
            )

        self.play(Unwrite(t3), FadeOut(momentum_eq_solved))


class MomentumConservationScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        dt = 0.001
        self.set_speech_service(GTTSService())

        with self.voiceover(
            "Now, the special thing about momentum is that it is conserved in collisions."
        ):
            t_momentum_conserved = MarkupText(
                "Momentum is <b>conserved</b> in collisions."
            )
            self.play(Write(t_momentum_conserved))

        with self.voiceover(
            "What does that mean? It means that the total momentum of the system before the collision is the same as after the collision."
        ):
            self.play(t_momentum_conserved.animate.to_edge(UP, buff=1).scale(0.8))
            momentum_conservation_eq = MathTex(
                r"\sum p_{initial} = \sum p_{final}"
            ).scale(2)
            self.play(Write(momentum_conservation_eq))
            self.wait()
            self.play(
                FadeOut(t_momentum_conserved),
            )

        # Run the simulation for 0<=t<=10 and record the CollisionObject at each step
        system = CollisionSystem(
            [
                CollisionObject(
                    mass=1.0, velocity=0.5, position=-3.0, color=RED, radius=0.2
                ),
                CollisionObject(
                    mass=2.0, velocity=-1.5, position=4.0, color=BLUE, radius=0.2
                ),
            ]
        )
        system.simulate(5, dt)

        with self.voiceover(
            "Let's look at an example collision of two objects. You can see that the boxes 'bounce' off each other at around t=3 seconds, which is when the collision happens."
        ):
            self.play(
                momentum_conservation_eq.animate.to_edge(UR, buff=0.2)
                .scale(0.4)
                .set_color(GREEN)
            )
            animate_system(self, system, x_range=[-5, 5, 1])

        with self.voiceover(
            "Here's a graph of that collision, where the x-axis is time and the y-axis is position."
        ):
            ax = Axes(
                x_range=[0, 5, 1],
                y_range=[-5, 5, 1],
                x_length=9,
                y_length=7,
                axis_config={"include_numbers": True},
            )
            labels = ax.get_axis_labels(
                x_label=r"t (\unit{\second})", y_label=r"x (\unit{\metre})"
            )
            self.play(Create(ax), Create(labels))

            graph_A = ax.plot_line_graph(
                x_values=[instant.time for instant in system.instants],
                y_values=[instant.objs[0].position for instant in system.instants],
                line_color=RED,
                add_vertex_dots=False,
            )
            graph_B = ax.plot_line_graph(
                x_values=[instant.time for instant in system.instants],
                y_values=[instant.objs[1].position for instant in system.instants],
                line_color=BLUE,
                add_vertex_dots=False,
            )
            self.play(Create(graph_A), Create(graph_B))

        with self.voiceover(
            "But what happens if we look at the momentum instead of the position?"
        ):
            new_labels = ax.get_axis_labels(
                x_label=r"t (\unit{\second})",
                y_label=r"p (\unit{\kilo\gram\metre\per\second})",
            )
            self.play(
                graph_A.animate.set_stroke(opacity=0.1),
                graph_B.animate.set_stroke(opacity=0.1),
                Transform(labels, new_labels),
            )

            graph_A_momentum = ax.plot_line_graph(
                x_values=[instant.time for instant in system.instants],
                y_values=[instant.objs[0].momentum() for instant in system.instants],
                line_color=RED,
                add_vertex_dots=False,
            )
            graph_B_momentum = ax.plot_line_graph(
                x_values=[instant.time for instant in system.instants],
                y_values=[instant.objs[1].momentum() for instant in system.instants],
                line_color=BLUE,
                add_vertex_dots=False,
            )

            self.play(Create(graph_A_momentum), Create(graph_B_momentum))

        with self.voiceover(
            "I've added the momenta of the two objects together and graphed that in green."
        ):
            self.play(
                FadeOut(graph_A),
                FadeOut(graph_B),
                graph_A_momentum.animate.set_stroke(opacity=0.1),
                graph_B_momentum.animate.set_stroke(opacity=0.1),
            )
            graph_total_momentum = ax.plot(
                # we use the first instant's total momentum because momentum is conserved
                lambda t: system.instants[0].total_momentum(),
                x_range=[0, 5],
                color=GREEN,
            )
            self.play(Create(graph_total_momentum))

        with self.voiceover(
            "Notice how the total momentum is constant, even during the collision? It's conserved."
        ) as tracking:
            t_conservation_observed = MarkupText(
                "Total momentum is <b>constant</b> during the collision.",
                font_size=18,
            ).to_edge(DOWN, buff=0.5)
            # animate a dot tracing along the total momentum graph to show that it's constant
            dot = Dot(color=GREEN).move_to(
                ax.c2p(0, system.instants[0].total_momentum())
            )
            self.play(Create(dot))
            self.play(
                MoveAlongPath(dot, graph_total_momentum),
                Write(t_conservation_observed),
                run_time=tracking.duration,
            )
            self.play(FadeOut(dot))
            self.play(
                FadeOut(t_conservation_observed),
                FadeOut(graph_A_momentum),
                FadeOut(graph_B_momentum),
                FadeOut(graph_total_momentum),
                FadeOut(labels),
                FadeOut(ax),
                FadeOut(momentum_conservation_eq),
            )

        with self.voiceover(
            "We can also look at it from the lense of the center of mass, because it turns out, because momentum is conserved, the center of mass of a system will never change its velocity unless there is an outside force."
        ):
            t_center_of_mass = MarkupText("The <b>center of mass</b>")
            self.play(Write(t_center_of_mass))
            self.play(t_center_of_mass.animate.to_edge(UP, buff=1).scale(0.8))
            animate_system(
                self,
                system,
                x_range=[-5, 5, 1],
                draw_center_of_mass=True,
                highlight_center_of_mass=True,
            )

        with self.voiceover(
            "This is even true when there are more than two objects colliding, like in this example!"
        ):
            system_with_three_objects = CollisionSystem(
                [
                    CollisionObject(
                        mass=1.0, velocity=0.5, position=-5.0, color=RED, radius=0.2
                    ),
                    CollisionObject(
                        mass=2.0, velocity=-1.5, position=3.0, color=BLUE, radius=0.2
                    ),
                    CollisionObject(
                        mass=1.5, velocity=1.0, position=-2.0, color=YELLOW, radius=0.2
                    ),
                ]
            )
            system_with_three_objects.simulate(5, dt)
            animate_system(
                self,
                system_with_three_objects,
                x_range=[-6, 6, 1],
                draw_center_of_mass=True,
            )

        self.play(
            Unwrite(t_center_of_mass),
        )


class ElasticAndInelasticScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        dt = 0.001
        self.set_speech_service(GTTSService())

        with self.voiceover(
            "We've only looked at one type of collision so far, but as you may have noticed, it's possible for objects to stick together after a collision, "
            "or for them to lose energy in other ways like deformation, heat, sound, and more."
        ):
            t_types_of_collisions = Text("Types of collisions")
            self.play(Write(t_types_of_collisions))

        self.play(t_types_of_collisions.animate.to_edge(UP, buff=0.5).scale(0.8))

        with self.voiceover(
            "There are two types of collisions: elastic collisions and inelastic collisions."
        ):
            t_elastic = MarkupText("<b>Elastic</b> collisions")
            t_inelastic = MarkupText("<b>Inelastic</b> collisions")
            self.play(Write(t_elastic))
            self.wait(2)
            self.play(Transform(t_elastic, t_inelastic))
            self.wait(1)
            self.play(FadeOut(t_elastic))

        with self.voiceover(
            "We already looked at elastic collisions, where the objects bounce off each other and no kinetic energy is lost. But what about inelastic collisions?"
        ):
            self.wait(2)
            t_inelastic_explanation = MarkupText(
                "In <b>inelastic</b> collisions, the objects stick together and kinetic energy is lost."
            ).scale(0.5)
            self.play(Write(t_inelastic_explanation))

        self.play(Unwrite(t_inelastic_explanation))

        with self.voiceover(
            "Watch the kinetic energy meter at the bottom. This time, I've made the blocks stick together, a completely inelastic collision."
        ):
            system_inelastic = CollisionSystem(
                [
                    CollisionObject(
                        mass=1.0, velocity=0.5, position=-3.0, color=RED, radius=0.2
                    ),
                    CollisionObject(
                        mass=2.0, velocity=-1.5, position=4.0, color=BLUE, radius=0.2
                    ),
                ],
                cor=0.0,
            )
            system_inelastic.simulate(5.0, dt)
            clean_up_inelastic: Callable[[], None] = animate_system(
                self,
                system_inelastic,
                x_range=[-5, 5, 1],
                draw_center_of_mass=True,
                show_energy=True,
                should_clean_up=False,
            )  # type: ignore

        with self.voiceover(
            "Did you catch that? The center of mass still moved at a constant velocity, but the kinetic energy dropped from 2 J to 1 J when the blocks collided and stuck."
        ):
            t_inelastic_observation = (
                MarkupText(
                    "The center of mass still moves at a constant velocity, but kinetic energy is lost."
                )
                .scale(0.5)
                .to_edge(DOWN, buff=0.5)
            )
            self.play(Write(t_inelastic_observation))
            self.wait(3)
            clean_up_inelastic()
            self.play(FadeOut(t_inelastic_observation))

        with self.voiceover(
            "Most collisions are not perfectly elastic or inelastic, because it's very hard for objects to collide without losing any kinetic energy, like this one."
        ):
            system_semi_inelastic = CollisionSystem(
                [
                    CollisionObject(
                        mass=1.5, velocity=0.5, position=-2.0, color=RED, radius=0.2
                    ),
                    CollisionObject(
                        mass=1.0, velocity=-1.5, position=2.0, color=BLUE, radius=0.2
                    ),
                ],
                cor=0.5,
            )
            system_semi_inelastic.simulate(5.0, 0.005)
            animate_system(
                self,
                system_semi_inelastic,
                x_range=[-5, 5, 1],
                draw_center_of_mass=True,
                show_energy=True,
                quick=True,
            )

        with self.voiceover(
            "Energy is still conserved, but the kinetic energy changes to other types of energy."
        ):
            # Some boxes with KE written in them morphing into boxes with heat/sound energy written in them
            box_kinetic = Rectangle(
                width=1.5, height=1.5, color=BLUE, fill_color=BLUE, fill_opacity=0.4
            ).shift(LEFT + UP)
            box_heat = Rectangle(
                width=1.5, height=1.5, color=BLUE, fill_color=BLUE, fill_opacity=0.4
            ).shift(LEFT + DOWN)
            circle_heat = Circle(
                color=RED, fill_color=RED, fill_opacity=0.4, radius=0.75
            ).move_to(box_heat)
            box_sound = Rectangle(
                width=1.5, height=1.5, color=BLUE, fill_color=BLUE, fill_opacity=0.4
            ).shift(RIGHT + UP)
            circle_sound = Circle(
                color=YELLOW, fill_color=YELLOW, fill_opacity=0.4, radius=0.75
            ).move_to(box_sound)
            box_kinetic_2 = Rectangle(
                width=1.5, height=1.5, color=BLUE, fill_color=BLUE, fill_opacity=0.4
            ).shift(RIGHT + DOWN)
            ke_label = Text("Kinetic").scale(0.5).move_to(box_kinetic)
            heat_label = Text("Kinetic").scale(0.5).move_to(box_heat)
            sound_label = Text("Kinetic").scale(0.5).move_to(box_sound)
            ke_label_2 = Text("Kinetic").scale(0.5).move_to(box_kinetic_2)
            self.play(
                Create(box_kinetic),
                Create(box_heat),
                Create(box_sound),
                Create(box_kinetic_2),
                Write(ke_label),
                Write(heat_label),
                Write(sound_label),
                Write(ke_label_2),
            )
            self.wait(4)
            self.play(
                Transform(heat_label, Text("Heat").scale(0.5).move_to(box_heat)),
                Transform(sound_label, Text("Sound").scale(0.5).move_to(box_sound)),
                Transform(box_heat, circle_heat),
                Transform(box_sound, circle_sound),
            )
            self.wait(3)
            self.play(
                FadeOut(box_kinetic),
                Unwrite(ke_label),
                FadeOut(box_kinetic_2),
                Unwrite(ke_label_2),
                FadeOut(box_heat),
                Unwrite(heat_label),
                FadeOut(box_sound),
                Unwrite(sound_label),
            )

        self.play(
            Unwrite(t_types_of_collisions),
        )


class WorkedOutProblemScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        self.set_speech_service(GTTSService())

        with self.voiceover(
            "Let's work out a problem together. Two objects are moving towards "
            "each other. One object, approaching from the left, has a speed of "
            "9 meters per second and a mass of 4 kilograms. The other object, "
            "approaching from the right, has a speed of 1 meter per second and "
            "a mass of 6 kilograms. The objects collide and stick together. What "
            "is the velocity of the combined object after the collision?"
        ) as tracking:
            problem_statement = Tex(
                r"\begin{minipage}{0.8\textwidth}"
                r"Two objects are moving towards each other. One object, approaching "
                r"from the left, has a speed of {{ \qty{9}{\metre\per\second} }} and a mass "
                r"of {{ \qty{4}{\kilo\gram} }}. The other object, approaching from the right, "
                r"has a speed of {{ \qty{1}{\metre\per\second} }} and a mass of "
                r"{{ \qty{6}{\kilo\gram} }}. The objects collide and stick together.\\",
                r"What is the velocity of the combined object after the collision?",
                r"\end{minipage}",
                color=BLACK,
            ).scale(0.8)
            paper = always_redraw(
                lambda: SurroundingRectangle(
                    problem_statement,
                    color=WHITE,
                    fill_color=WHITE,
                    fill_opacity=0.9,
                    buff=0.3,
                    corner_radius=0.1,
                )
            )
            self.play(DrawBorderThenFill(paper, run_time=2))  # type: ignore
            question_part = next(
                submob
                for submob in problem_statement
                if submob.tex_string
                == "What is the velocity of the combined object after the collision?"
            )
            setup_parts = [part for part in problem_statement if part != question_part]
            self.play(Write(VGroup(*setup_parts), run_time=5))
            self.wait(tracking.duration - 2 - 5 - 2)
            self.play(Write(question_part, run_time=2))

        with self.voiceover(
            "Pause the video and try to solve the problem on your own."
        ):
            self.wait(10)

        with self.voiceover("Welcome back! Let's try to solve this together."):
            pass

        with self.voiceover(
            "First, let's identify the givens. We know the masses and velocities of both objects before the collision."
        ):
            givens = (
                MathTex(
                    r"\begin{aligned}"
                    r"m_1 &= {{ \qty{4}{\kilo\gram} }} \\"
                    r"v_{1i} &= {{ \qty{9}{\metre\per\second} }} \\"
                    r"m_2 &= {{ \qty{6}{\kilo\gram} }} \\"
                    r"v_{2i} &= {{ \qty{1}{\metre\per\second} }} \\"
                    r"\end{aligned}",
                    " ",
                )
                .scale(0.8)
                .to_edge(UL, buff=0.5)
            )
            transforming_problem_statement = problem_statement.copy()
            self.add(
                transforming_problem_statement[1],
                transforming_problem_statement[3],
                transforming_problem_statement[5],
                transforming_problem_statement[7],
            )
            self.play(
                ReplacementTransform(transforming_problem_statement[3], givens[1]),
                ReplacementTransform(transforming_problem_statement[1], givens[3]),
                ReplacementTransform(transforming_problem_statement[7], givens[5]),
                ReplacementTransform(transforming_problem_statement[5], givens[7]),
                FadeIn(givens[0]),
                FadeIn(givens[2]),
                FadeIn(givens[4]),
                FadeIn(givens[6]),
                problem_statement.animate.scale(0.75).to_edge(DOWN, buff=1.5),
            )
            self.add(givens)
            self.remove(transforming_problem_statement)

        with self.voiceover(
            "Wait, hold on. We're told that the second object is approaching from the right, so its velocity -- a vector -- should be negative."
        ):
            corrected_givens = (
                MathTex(
                    r"\begin{aligned}"
                    r"m_1 &= {{ \qty{4}{\kilo\gram} }} \\"
                    r"v_{1i} &= {{ \qty{9}{\metre\per\second} }} \\"
                    r"m_2 &= {{ \qty{6}{\kilo\gram} }} \\"
                    r"v_{2i} &= {{ \qty{-1}{\metre\per\second} }}"
                    r"\end{aligned}"
                )
                .scale(0.8)
                .to_edge(UL, buff=0.5)
            )
            self.play(
                TransformMatchingTex(
                    givens, corrected_givens, transform_mismatches=True
                )
            )

        with self.voiceover(
            "Let's also write what we're trying to find. Because the objects stick, we know the final velocity of both objects will be the same, called v_f."
        ):
            final_velocity = (
                MathTex(
                    r"\boldsymbol{v_f = v_{1f} = v_{2f} = \,?}",
                    color=GREEN_B,
                )
                .scale(0.8)
                .to_edge(UR, buff=0.5)
            )
            self.wait()
            self.play(Write(final_velocity))

        with self.voiceover(
            "Remember that momentum is always conserved, so let's set momentum initial equal to momentum final."
        ):
            momentum_conservation_eq_sum_p = MathTex(
                r"{{ \sum }} p_{i} = {{ \sum }} p_{f}"
            )
            momentum_conservation_eq_sum_mv = MathTex(
                r"{{ \sum }} {{ m }} {{ v }}_{i} = {{ \sum }} {{ m }} {{ v }}_{f}"
            )
            momentum_conservation_eq_full = MathTex(
                r"{{ m }}_1 v_{1i} + m_2 {{ v }}_{2i} = {{ m }}_1 v_{1f} + m_2 {{ v }}_{2f}"
            )
            self.play(
                FadeOut(paper, problem_statement), Write(momentum_conservation_eq_sum_p)
            )
            self.wait()
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_sum_p, momentum_conservation_eq_sum_mv
                )
            )
            self.wait()
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_sum_mv, momentum_conservation_eq_full
                )
            )
            # Replace the mob so we can animate with different parts
            self.remove(momentum_conservation_eq_full)
            self.add(
                momentum_conservation_eq_full_2 := MathTex(
                    r"{{ m_1 v_{1i} + m_2 v_{2i} }} = {{ m_1 }} v_{1f} +  {{ m_2 }} v_{2f}"
                )
            )

        with self.voiceover(
            "Since the objects stick, we can substitute v_f for v_{1f} and v_{2f} and factor."
        ):
            momentum_conservation_eq_substituted = MathTex(
                r"{{ m_1 v_{1i} + m_2 v_{2i} }} = {{ m_1 }} v_f + {{ m_2 }} {{ v_f }}"
            )
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_full_2,
                    momentum_conservation_eq_substituted,
                )
            )
            self.wait()
            momentum_conservation_eq_factored = MathTex(
                r"{{ m_1 v_{1i} + m_2 v_{2i} }} = ( {{ m_1 }} + {{ m_2 }}) {{ v_f }}"
            )
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_substituted,
                    momentum_conservation_eq_factored,
                )
            )

        with self.voiceover(
            "We're almost there! Let's just divide both sides by (m_1 + m_2) to solve for v_f."
        ):
            momentum_conservation_eq_solved = MathTex(
                r"{{ v_f }} = \frac{ {{ m_1 v_{1i} + m_2 v_{2i} }} }{ {{ m_1 }} + {{ m_2 }} }"
            )
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_factored, momentum_conservation_eq_solved
                )
            )

        with self.voiceover("Plug in the givens..."):
            momentum_conservation_eq_plugged_in = MathTex(
                r"{{ v_f }} = \frac{ {{ \qty{4}{\kilo\gram} \cdot \qty{9}{\metre\per\second} + \qty{6}{\kilo\gram} \cdot \qty{-1}{\metre\per\second} }} }{ {{ \qty{4}{\kilo\gram} }} + {{ \qty{6}{\kilo\gram} }} }"
            )
            self.play(
                FadeOut(corrected_givens),
                FadeOut(final_velocity),
                TransformMatchingTex(
                    momentum_conservation_eq_solved, momentum_conservation_eq_plugged_in
                ),
            )

        with self.voiceover(
            "And it looks like the final velocity is 3 m/s. Because it's positive, we know it moves to the right."
        ):
            momentum_conservation_eq_final = MathTex(
                r"{{ v_f }} = \qty{3}{\metre\per\second}"
            )
            self.play(
                TransformMatchingTex(
                    momentum_conservation_eq_plugged_in, momentum_conservation_eq_final
                )
            )

        with self.voiceover("Let's check out work with the simulation."):
            system = CollisionSystem(
                [
                    CollisionObject(
                        mass=4.0, velocity=9.0, position=-4.0, color=RED, radius=0.2
                    ),
                    CollisionObject(
                        mass=6.0, velocity=-1.0, position=4.0, color=BLUE, radius=0.2
                    ),
                ],
                cor=0.0,
            )
            system.simulate(5.0, dt=0.001)
            self.play(
                momentum_conservation_eq_final.animate.to_edge(UP, buff=0.5).scale(0.8),
            )
            animate_system(
                self,
                system,
                x_range=[-10, 10, 2],
                quick=True,
            )

        with self.voiceover(
            "The blocks collide, stick, and move to the right at 3 m/s just like we calculated!"
        ) as tracking:
            self.wait(tracking.duration - 2)
            self.play(Unwrite(momentum_conservation_eq_final, run_time=2))


class OutroScene(VoiceoverScene):
    def construct(self):
        config.tex_template.add_to_preamble(r"\usepackage{siunitx}")
        self.set_speech_service(GTTSService())

        with self.voiceover("Thank you for listening!"):
            t_the_end = Tex(r"\textit{The End}").scale(2)
            self.play(Write(t_the_end, run_time=3))
            self.wait(0.5)

            t_animated_with = (
                Text("Animated with", color=LIGHT_GRAY)
                .scale(0.4)
                .next_to(t_the_end, DOWN, buff=1.0)
            )
            manim_banner = ManimBanner().scale(0.3).next_to(t_animated_with, DOWN)

            t_produced_for = (
                Text("Produced for", color=LIGHT_GRAY)
                .scale(0.4)
                .next_to(t_the_end, DOWN, buff=1.0)
                .shift(RIGHT * 2)
            )
            t_produced_for_text = (
                Text("Physics 1, AP (LaPoint)")
                .scale(0.5)
                .next_to(t_produced_for, DOWN, buff=0.4)
            )
            t_produced_for_school = (
                Text("Christian Academy in Japan")
                .scale(0.4)
                .next_to(t_produced_for_text, DOWN, buff=0.15)
            )

            self.play(manim_banner.create())
            self.play(Write(t_animated_with), manim_banner.expand())
            self.wait(1.5)
            self.play(
                t_animated_with.animate(  # type: ignore
                    rate_func=rate_functions.ease_in_out_back
                ).shift(LEFT * 2),
                manim_banner.animate(rate_func=rate_functions.ease_in_out_back).shift(  # type: ignore
                    LEFT * 2
                ),
            )
            self.play(
                Write(t_produced_for),
                Write(t_produced_for_text),
                Write(t_produced_for_school),
            )
            self.wait(3)
            self.play(
                Unwrite(t_the_end),
                Unwrite(t_animated_with),
                Unwrite(manim_banner),
                Unwrite(t_produced_for),
                Unwrite(t_produced_for_text),
                Unwrite(t_produced_for_school),
            )
            self.wait(1)
