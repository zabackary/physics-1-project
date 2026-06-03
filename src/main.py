from copy import deepcopy, copy

from manim import *
from manim_voiceover import VoiceoverScene
from manim_voiceover.services.gtts import GTTSService
import numpy as np

config.tex_template.add_to_preamble(r"\usepackage{siunitx}")


class OpeningScene(VoiceoverScene):
    def construct(self):
        self.set_speech_service(GTTSService())

        t1 = Text("What are collisions?")
        self.play(Write(t1))
        self.wait(1)

        self.next_section(skip_animations=True)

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
        self.set_speech_service(GTTSService())

        with self.voiceover("But what is momentum?"):
            t3 = MarkupText(
                "We must first start by examining <b>momentum</b>.",
            )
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
            "For example, if an object were to have mass 1 kg and velocity 2 m/s in the left -- negative -- direction, it would have a momentum of negative one."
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
    class CollisionObject:
        def __init__(
            self,
            mass: float,
            velocity: float,
            position: float,
            color: ManimColor,
            radius: float = 0.5,
        ):
            self.mass = mass
            self.velocity = velocity
            self.position = position
            self.color = color
            self.radius = radius

        def momentum(self):
            return self.mass * self.velocity

    @staticmethod
    def center_of_mass(objects: list["MomentumConservationScene.CollisionObject"]):
        total_mass = sum(obj.mass for obj in objects)
        if total_mass == 0:
            return 0
        return sum(obj.mass * obj.position for obj in objects) / total_mass

    class CollisionSystem:
        def __init__(
            self, objects: list["MomentumConservationScene.CollisionObject"], cor=1
        ):
            self.objects = objects
            self.cor = (
                cor  # Coefficient of restitution, 1 for perfectly elastic collisions
            )

        def total_momentum(self):
            return sum(obj.mass * obj.velocity for obj in self.objects)

        def step(self, dt: float):
            for obj in self.objects:
                obj.position += obj.velocity * dt

            for i in range(len(self.objects)):
                for j in range(i + 1, len(self.objects)):
                    if (
                        abs(self.objects[i].position - self.objects[j].position)
                        < self.objects[i].radius + self.objects[j].radius
                    ):
                        # Collision detected
                        m1, v1 = self.objects[i].mass, self.objects[i].velocity
                        m2, v2 = self.objects[j].mass, self.objects[j].velocity
                        # we didn't study coefficient of restitution, but here's the math anyways courtesy of Google
                        new_v1 = (m1 - self.cor * m2) / (m1 + m2) * v1 + (
                            1 + self.cor
                        ) * m2 / (m1 + m2) * v2
                        new_v2 = (m2 - self.cor * m1) / (m1 + m2) * v2 + (
                            1 + self.cor
                        ) * m1 / (m1 + m2) * v1
                        self.objects[i].velocity = new_v1
                        self.objects[j].velocity = new_v2

        def center_of_mass(self):
            return MomentumConservationScene.center_of_mass(self.objects)

    def construct(self):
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

        dt = 0.01

        def generate_system(
            system: "MomentumConservationScene.CollisionSystem", length: float = 6.0
        ) -> tuple[np.ndarray, list[list["MomentumConservationScene.CollisionObject"]]]:
            ts = np.arange(0.0, length, dt)
            objects: list[list["MomentumConservationScene.CollisionObject"]] = [
                [] for _ in system.objects
            ]
            for _ in ts:
                for i, obj in enumerate(system.objects):
                    objects[i].append(copy(obj))
                system.step(dt)
            return ts, objects

        def animate_system(
            generated_system: tuple[
                np.ndarray, list[list["MomentumConservationScene.CollisionObject"]]
            ],
            x_range: list[float] = [-10.0, 10.0, 1.0],
            draw_center_of_mass: bool = False,
            highlight_center_of_mass: bool = False,
        ):
            ts, objects = generated_system
            nl = NumberLine(x_range=x_range, length=10, include_numbers=True)

            # Make the circles for each object
            object_renders = VGroup()
            velocity_arrows = VGroup()
            for obj in objects:
                box = Rectangle(
                    width=2 * nl.n2p(obj[0].radius)[0],
                    height=2 * nl.n2p(obj[0].radius)[0] * obj[0].mass,
                    color=obj[0].color,
                    fill_color=obj[0].color,
                    fill_opacity=0.4,
                )
                mass_label = MathTex(r"\qty{%.0f}{\kilo\gram}" % obj[0].mass).scale(0.4)
                mass_label.move_to(box.get_center())
                object_render = VDict({"box": box, "label": mass_label})
                object_render.move_to(
                    (
                        nl.n2p(obj[0].position)[0],
                        nl.n2p(obj[0].radius)[0] * obj[0].mass,
                        0.0,
                    )
                )
                object_renders.add(object_render)
                velocity_arrow = Arrow(
                    start=(
                        object_render.get_right()
                        if obj[0].velocity >= 0
                        else object_render.get_left()
                    ),
                    end=(
                        object_render.get_right()
                        if obj[0].velocity >= 0
                        else object_render.get_left()
                    )
                    + RIGHT * nl.n2p(obj[0].velocity)[0],
                    buff=0.0,
                    stroke_width=1.0,
                ).set_color(obj[0].color)
                velocity_arrows.add(velocity_arrow)
            self.play(Write(nl), Create(velocity_arrows), Create(object_renders))

            # Make the center of mass
            com_dot = Dot(color=GREEN, radius=0.15).move_to(
                nl.n2p(
                    MomentumConservationScene.center_of_mass(
                        [obj[0] for obj in objects]
                    )
                )
            )
            if draw_center_of_mass:
                self.play(Create(com_dot))
            if highlight_center_of_mass:
                com_circle = Circle(color=GREEN, radius=0.5).move_to(com_dot)
                self.play(Create(com_circle))
                com_circle_small = Circle(color=GREEN, radius=0.1).move_to(com_dot)
                self.play(Transform(com_circle, com_circle_small))
                self.remove(com_circle)

            t_tracker = ValueTracker(0.0)

            # Make a label for t (to avoid rendering a bunch of LaTeX, normal text is used)
            label_t = MathTex(r"t = \qty{0.00}{\second}").move_to(DOWN * 2)
            label_t.add_updater(
                lambda m: m.become(
                    MathTex(r"t = \qty{%.2f}{\second}" % t_tracker.get_value()).move_to(
                        DOWN * 2
                    )
                )
            )
            self.play(Write(label_t))

            def at(t_val, object_ts):
                idx = min(int(t_val / dt), len(object_ts) - 1)
                return object_ts[idx]

            def object_renders_updater(object_renders):
                for i, object_render in enumerate(object_renders):
                    object_render.move_to(
                        (
                            nl.n2p(at(t_tracker.get_value(), objects[i]).position)[0],
                            object_render.get_center()[1],
                            0.0,
                        )
                    )

            def velocity_arrows_updater(velocity_arrows):
                for i, velocity_arrow in enumerate(velocity_arrows):
                    velocity = at(t_tracker.get_value(), objects[i]).velocity
                    velocity_arrow.put_start_and_end_on(
                        (
                            object_renders[i].get_right()
                            if velocity >= 0
                            else object_renders[i].get_left()
                        ),
                        (
                            object_renders[i].get_right()
                            if velocity >= 0
                            else object_renders[i].get_left()
                        )
                        + RIGHT * nl.n2p(velocity)[0],
                    )

            def com_updater(dot):
                dot.move_to(
                    nl.n2p(
                        MomentumConservationScene.center_of_mass(
                            [
                                objects[i][
                                    min(
                                        int(t_tracker.get_value() / dt),
                                        len(objects[i]) - 1,
                                    )
                                ]
                                for i in range(len(objects))
                            ]
                        )
                    )
                )

            object_renders.add_updater(object_renders_updater)
            velocity_arrows.add_updater(velocity_arrows_updater)
            if draw_center_of_mass:
                com_dot.add_updater(com_updater)
            self.play(
                t_tracker.animate.set_value(ts[-1]), run_time=ts[-1], rate_func=linear
            )
            object_renders.remove_updater(object_renders_updater)
            velocity_arrows.remove_updater(velocity_arrows_updater)
            if draw_center_of_mass:
                com_dot.remove_updater(com_updater)

            self.wait(1)
            animations = [
                Unwrite(nl),
                FadeOut(object_renders),
                FadeOut(velocity_arrows),
                FadeOut(label_t),
            ]
            if draw_center_of_mass:
                animations.append(FadeOut(com_dot))
            self.play(*animations)

        # Run the simulation for 0<=t<=10 and record the CollisionObject at each step
        system = self.CollisionSystem(
            [
                self.CollisionObject(
                    mass=1.0, velocity=0.5, position=-3.0, color=RED, radius=0.2
                ),
                self.CollisionObject(
                    mass=2.0, velocity=-1.5, position=4.0, color=BLUE, radius=0.2
                ),
            ]
        )
        generated_system_1 = generate_system(system, length=5)

        with self.voiceover(
            "Let's look at an example collision of two objects. You can see that the boxes 'bounce' off each other at around t=3 seconds, which is when the collision happens."
        ):
            self.play(
                momentum_conservation_eq.animate.to_edge(UR, buff=0.2)
                .scale(0.4)
                .set_color(GREEN)
            )
            animate_system(generated_system_1, x_range=[-5, 5, 1])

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
                x_values=generated_system_1[0],
                y_values=[obj.position for obj in generated_system_1[1][0]],
                line_color=RED,
                add_vertex_dots=False,
            )
            graph_B = ax.plot_line_graph(
                x_values=generated_system_1[0],
                y_values=[obj.position for obj in generated_system_1[1][1]],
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
                x_values=generated_system_1[0],
                y_values=[obj.momentum() for obj in generated_system_1[1][0]],
                line_color=RED,
                add_vertex_dots=False,
            )
            graph_B_momentum = ax.plot_line_graph(
                x_values=generated_system_1[0],
                y_values=[obj.momentum() for obj in generated_system_1[1][1]],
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
                lambda t: system.total_momentum(), x_range=[0, 5], color=GREEN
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
            dot = Dot(color=GREEN).move_to(ax.c2p(0, system.total_momentum()))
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
                generated_system_1,
                x_range=[-5, 5, 1],
                draw_center_of_mass=True,
                highlight_center_of_mass=True,
            )

        with self.voiceover(
            "This is even true when there are more than two objects colliding, like in this example!"
        ):
            system_with_three_objects = self.CollisionSystem(
                [
                    self.CollisionObject(
                        mass=1.0, velocity=0.5, position=-5.0, color=RED, radius=0.2
                    ),
                    self.CollisionObject(
                        mass=2.0, velocity=-1.5, position=3.0, color=BLUE, radius=0.2
                    ),
                    self.CollisionObject(
                        mass=1.5, velocity=1.0, position=-2.0, color=YELLOW, radius=0.2
                    ),
                ]
            )
            animated_system_3 = generate_system(system_with_three_objects, length=5)
            animate_system(
                animated_system_3, x_range=[-6, 6, 1], draw_center_of_mass=True
            )

        self.play(
            Unwrite(t_center_of_mass),
        )
