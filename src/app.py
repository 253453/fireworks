
import random
import tkinter as tk

from src.models.firework import Firework
from src.renderers.renderer import BACKGROUND


WIDTH = 1000
HEIGHT = 700


class App:
    """Главное приложение для анимации фейерверков."""

    def __init__(self):
        """Создаёт окно приложения и настраивает анимацию."""
        self.root = tk.Tk()
        self.root.title("Фейерверки")
        self.root.geometry(f"{WIDTH}x{HEIGHT}")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            self.root,
            width=WIDTH,
            height=HEIGHT,
            bg="#050814",
            highlightthickness=0,
        )
        self.canvas.pack()

        self.fireworks = []
        self.particles = []

        self.canvas.bind("<Button-1>", self.mouse_click)

    def mouse_click(self, event):
        """Создаёт фейерверк в точке нажатия мыши."""
        self.fireworks.append(
            Firework(
                WIDTH,
                HEIGHT,
                x=event.x,
                target_y=event.y,
            )
        )

    def animate(self):
        """Обновляет и отрисовывает все объекты анимации."""
        self.canvas.delete("all")

        if random.random() < 0.025:
            self.fireworks.append(
                Firework(WIDTH, HEIGHT)
            )

        for firework in self.fireworks[:]:
            firework.update(self.particles)
            firework.draw(self.canvas)

            if firework.exploded:
                self.fireworks.remove(firework)

        for particle in self.particles[:]:
            particle.update()
            particle.draw(self.canvas)

            if particle.life <= 0:
                self.particles.remove(particle)

        self.root.after(16, self.animate)

    def run(self):
        """Запускает главный цикл приложения."""
        self.animate()
        self.root.mainloop()
