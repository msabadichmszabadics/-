from ursina import *
import random
import math

app = Ursina()

window.title = 'Tetvek befőttesüvegben'
window.borderless = False

camera.position = (0, 0, -18)
camera.look_at((0, 0, 0))

DirectionalLight()
AmbientLight(color=color.rgba(180,180,180,255))


JAR_RADIUS = 4
JAR_HEIGHT = 8


# Üveg (drótvázas henger helyett gyűrűkből)
rings = []

for y in range(-40,41):
    h = y/10
    ring = Entity(
        model='circle',
        scale=(JAR_RADIUS*2,JAR_RADIUS*2,1),
        rotation_x=90,
        y=h,
        color=color.rgba(150,220,255,40)
    )
    rings.append(ring)


# Tető
lid = Entity(
    model='cube',
    scale=(JAR_RADIUS*2.1,0.3,JAR_RADIUS*2.1),
    y=JAR_HEIGHT/2+0.15,
    color=color.brown
)

# Alj
bottom = Entity(
    model='cube',
    scale=(JAR_RADIUS*2,0.2,JAR_RADIUS*2),
    y=-JAR_HEIGHT/2-0.1,
    color=color.light_gray
)


class Louse(Entity):

    def __init__(self):
        super().__init__(
            model='sphere',
            color=color.black,
            scale=(0.18,0.08,0.10)
        )

        while True:
            x=random.uniform(-JAR_RADIUS+0.3,JAR_RADIUS-0.3)
            z=random.uniform(-JAR_RADIUS+0.3,JAR_RADIUS-0.3)

            if x*x+z*z < (JAR_RADIUS-0.3)**2:
                break

        self.position=Vec3(
            x,
            random.uniform(-JAR_HEIGHT/2+0.3,JAR_HEIGHT/2-0.3),
            z
        )

        self.velocity=Vec3(
            random.uniform(-1,1),
            random.uniform(-1,1),
            random.uniform(-1,1)
        ).normalized()*0.8


lice=[]

for i in range(120):
    lice.append(Louse())


def update():

    # Befőttesüveg forgása
    for r in rings:
        r.rotation_y += 15*time.dt

    lid.rotation_y += 15*time.dt
    bottom.rotation_y += 15*time.dt


    for bug in lice:

        # Véletlen irányváltozás
        bug.velocity += Vec3(
            random.uniform(-0.5,0.5),
            random.uniform(-0.5,0.5),
            random.uniform(-0.5,0.5)
        ) * time.dt

        if bug.velocity.length() > 1:
            bug.velocity = bug.velocity.normalized()

        bug.position += bug.velocity * 2 * time.dt


        # Oldalfal
        r = math.sqrt(bug.x**2 + bug.z**2)

        if r > JAR_RADIUS-0.1:

            n = Vec3(bug.x,0,bug.z).normalized()

            d = bug.velocity.dot(n)

            bug.velocity = bug.velocity - n*(2*d)

            bug.x = n.x*(JAR_RADIUS-0.1)
            bug.z = n.z*(JAR_RADIUS-0.1)


        # Tető/alj

        if bug.y > JAR_HEIGHT/2-0.1:
            bug.y = JAR_HEIGHT/2-0.1
            bug.velocity.y *= -1

        if bug.y < -JAR_HEIGHT/2+0.1:
            bug.y = -JAR_HEIGHT/2+0.1
            bug.velocity.y *= -1

        if bug.velocity.length() > 0:
            bug.look_at(bug.position + bug.velocity)


EditorCamera()

app.run()
