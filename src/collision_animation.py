from manim import *
from collision import CollisionSystem
from typing import Callable

config.tex_template.add_to_preamble(r"\usepackage{siunitx}")


def animate_system(
    scene: Scene,
    system: CollisionSystem,
    x_range: list[float] = [-10.0, 10.0, 1.0],
    draw_center_of_mass: bool = False,
    highlight_center_of_mass: bool = False,
    show_energy: bool = False,
    should_clean_up: bool = True,
    quick: bool = False,
) -> Callable[[], None] | None:
    dummy_hash_mobject = Dot((0.0, system.hash(), 0.0), fill_opacity=0.0)
    scene.add(dummy_hash_mobject)  # Cache the system's state to cache bust the animation properly

    animations = []
    nl = NumberLine(x_range=x_range, length=10, include_numbers=True)

    # Make the circles for each object
    object_renders = VGroup()
    velocity_arrows = VGroup()
    for obj in system.instants[0].objs:
        box = Rectangle(
            width=2 * nl.n2p(obj.radius)[0],
            height=2 * nl.n2p(obj.radius)[0] * obj.mass,
            color=obj.color,
            fill_color=obj.color,
            fill_opacity=0.4,
        )
        mass_label = MathTex(r"\qty{%.0f}{\kilo\gram}" % obj.mass).scale(0.4)
        mass_label.move_to(box.get_center())
        object_render = VDict({"box": box, "label": mass_label})
        object_render.move_to(
            (
                nl.n2p(obj.position)[0],
                nl.n2p(obj.radius)[0] * obj.mass,
                0.0,
            )
        )
        object_renders.add(object_render)
        velocity_arrow = Arrow(
            start=(
                object_render.get_right()
                if obj.velocity >= 0
                else object_render.get_left()
            ),
            end=(
                object_render.get_right()
                if obj.velocity >= 0
                else object_render.get_left()
            )
            + RIGHT * nl.n2p(obj.velocity)[0],
            buff=0.0,
        ).set_color(obj.color)
        velocity_arrows.add(velocity_arrow)
    animations.append(Write(nl))
    animations.append(Create(velocity_arrows))
    animations.append(Create(object_renders))

    # Make the center of mass
    com_dot = Dot(color=GREEN, radius=0.15).move_to(
        nl.n2p(system.instants[0].center_of_mass())
    )
    
    if draw_center_of_mass:
        animations.append(Create(com_dot))

    t_tracker = ValueTracker(0.0)

    def label_tex(instant: CollisionSystem.Instant):
        text = r"t = \qty{%.2f}{\second}" % instant.time
        if show_energy:
            text += r"\\"
            text += r"KE = \qty{%.2f}{\joule}" % instant.total_kinetic_energy()
        return MathTex(text).move_to(DOWN * 2)

    # Make a label for t (to avoid rendering a bunch of LaTeX, normal text is used)
    label_t = label_tex(system.instants[0]).move_to(DOWN * 2)
    if quick:
        animations.append(Create(label_t))
        scene.play(*animations)
    else:
        scene.play(*animations)
        scene.play(Write(label_t))

    if highlight_center_of_mass:
        com_circle = Circle(color=GREEN, radius=0.5).move_to(com_dot)
        scene.play(Create(com_circle))
        com_circle_small = Circle(color=GREEN, radius=0.1).move_to(com_dot)
        scene.play(Transform(com_circle, com_circle_small))
        scene.remove(com_circle)

    def at(t_val):
        # Find the instant immediately before t_val
        for i in range(len(system.instants) - 1):
            if system.instants[i].time <= t_val < system.instants[i + 1].time:
                return system.instants[i]
        return system.instants[-1]

    def label_t_updater(label):
        label.become(label_tex(at(t_tracker.get_value())).move_to(DOWN * 2))

    def object_renders_updater(object_renders):
        for i, object_render in enumerate(object_renders):
            object_render.move_to(
                (
                    nl.n2p(at(t_tracker.get_value()).objs[i].position)[0],
                    object_render.get_center()[1],
                    0.0,
                )
            )

    def velocity_arrows_updater(velocity_arrows):
        for i, velocity_arrow in enumerate(velocity_arrows):
            velocity = at(t_tracker.get_value()).objs[i].velocity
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
        dot.move_to(nl.n2p(at(t_tracker.get_value()).center_of_mass()))

    object_renders.add_updater(object_renders_updater)
    velocity_arrows.add_updater(velocity_arrows_updater)
    label_t.add_updater(label_t_updater)
    if draw_center_of_mass:
        com_dot.add_updater(com_updater)
    scene.play(
        t_tracker.animate.set_value(system.instants[-1].time),
        run_time=system.instants[-1].time,
        rate_func=linear
    )
    object_renders.remove_updater(object_renders_updater)
    velocity_arrows.remove_updater(velocity_arrows_updater)
    label_t.remove_updater(label_t_updater)
    if draw_center_of_mass:
        com_dot.remove_updater(com_updater)

    scene.wait(1)

    def clean_up():
        animations = [
            Unwrite(nl),
            FadeOut(object_renders),
            FadeOut(velocity_arrows),
            FadeOut(label_t),
        ]
        if draw_center_of_mass:
            animations.append(FadeOut(com_dot))
        scene.play(*animations)
        scene.remove(dummy_hash_mobject)

    if should_clean_up:
        clean_up()
    else:
        return clean_up
