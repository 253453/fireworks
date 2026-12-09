
import random

from src.models.particle import Particle
from src.renderers.renderer import (
    fade_color,
    random_color,
    rgb_to_hex,
)


class Firework:
    """Модель фейерверка с запуском и взрывом."""

    def __init__(self, width, height, x=None, target_y=None):
        """Инициализирует ракету и задаёт параметры полёта."""
        self.width = width
        self.height = height

        self.x = (
            x if x is not None
            else random.randint(100, width - 100)
        )

        self.y = height

        self.target_y = (
            target_y if target_y is not None
            else random.randint(100, 400)
        )

        self.speed = random.uniform(5, 8)
        self.color = random_color()
        self.alpha = random.uniform(0.6, 1.0)
        self.life = random.randint(80, 130)

        self.exploded = False

    def update(self, particles):
        """Обновляет полёт ракеты и запускает взрыв."""
        if self.exploded:
            return

        self.y -= self.speed
        self.life -= 1

        if self.y <= self.target_y or self.life <= 0:
            self.explode(particles)

    def explode(self, particles):
        """Создаёт частицы при взрыве фейерверка."""
        if self.exploded:
            return

        self.exploded = True

        count = random.randint(60, 120)

        for _ in range(count):
            particles.append(
                Particle(self.x, self.y, self.color)
            )

    def draw(self, canvas):
        """Отрисовывает ракету до момента взрыва."""
        if self.exploded:
            return

        color = fade_color(self.color, self.alpha)

        canvas.create_oval(
            self.x - 3,
            self.y - 3,
            self.x + 3,
            self.y + 3,
            fill=rgb_to_hex(color),
            outline="",
        )
