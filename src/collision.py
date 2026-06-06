from copy import deepcopy

from manim import ManimColor


class CollisionObject:
    mass: float
    velocity: float
    position: float
    color: ManimColor
    radius: float

    """ Internal implementation detail of collision engine """
    last_collided_with: "CollisionObject | None"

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

        self.last_collided_with = None

    def momentum(self):
        return self.mass * self.velocity

    def kinetic_energy(self):
        return 0.5 * self.mass * self.velocity**2


class CollisionSystem:
    class Instant:
        def __init__(self, time: float, objs: list[CollisionObject]):
            self.time = time
            self.objs = objs

        def center_of_mass(self):
            total_mass = sum(obj.mass for obj in self.objs)
            if total_mass == 0:
                return 0
            return sum(obj.mass * obj.position for obj in self.objs) / total_mass

        def total_momentum(self):
            return sum(obj.mass * obj.velocity for obj in self.objs)

        def total_kinetic_energy(self):
            return sum(obj.kinetic_energy() for obj in self.objs)

    objects: list[CollisionObject]
    cor: float
    instants: list[Instant]

    def __init__(self, objects: list[CollisionObject], cor: float = 1.0):
        self.objects = objects
        self.cor = cor  # Coefficient of restitution, 1 for perfectly elastic collisions
        self.instants = [self.Instant(0, deepcopy(objects))]

    def _step(self, dt: float):
        for obj in self.objects:
            obj.position += obj.velocity * dt

        for i in range(len(self.objects)):
            for j in range(i + 1, len(self.objects)):
                if (
                    abs(self.objects[i].position - self.objects[j].position)
                    < self.objects[i].radius + self.objects[j].radius
                ) and ( # Prevent multiple collisions in a row between the same objects due to numerical issues
                    self.objects[i].last_collided_with != self.objects[j] and self.objects[j].last_collided_with != self.objects[i]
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

                    self.objects[i].last_collided_with = self.objects[j]
                    self.objects[j].last_collided_with = self.objects[i]

    def simulate(self, total_time: float, dt: float):
        time = 0
        while time < total_time:
            self._step(dt)
            self.instants.append(
                self.Instant(
                    time,
                    deepcopy(self.objects),
                )
            )
            time += dt
    
    def hash(self):
        """ Returns a hash of the system's state for caching purposes. """
        return hash(
            tuple(
                (obj.mass, obj.velocity, obj.position, obj.color, obj.radius)
                for obj in self.objects
            )
        )
