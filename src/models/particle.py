
import math
import random

from src.renderers.renderer import (
    fade_color,
    rgb_to_hex,
)

GRAVITY = 0.04


class Particle:
    """Модель отдельной частицы фейерверка."""

    def __init__(self, x, y, color):
        """Инициализирует частицу и задаёт её начальные параметры."""
        self.x = x
        self.y = y

        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(1.5, 5.5)

        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed

        self.color = color
        self.alpha = random.uniform(0.5, 1.0)

        self.life = random.randint(40, 100)
        self.max_life = self.life

        self.size = random.randint(1, 3)

    def update(self):
        """Обновляет положение, скорость и время жизни частицы."""
        self.vy += GRAVITY

        self.x += self.vx
        self.y += self.vy

        self.vx *= 0.99
        self.vy *= 0.99

        self.life -= 1

    def draw(self, canvas):
        """Отрисовывает частицу с учётом её затухания."""
        if self.life <= 0:
            return

        life_alpha = self.life / self.max_life
        alpha = self.alpha * life_alpha

        color = fade_color(self.color, alpha)

        canvas.create_oval(
            self.x - self.size,
            self.y - self.size,
            self.x + self.size,
            self.y + self.size,
            fill=rgb_to_hex(color),
            outline="",
        )
