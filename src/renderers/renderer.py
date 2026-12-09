
import random


BACKGROUND = (5, 8, 20)


def random_color():
    """Генерирует случайный яркий цвет."""
    return (
        random.randint(120, 255),
        random.randint(120, 255),
        random.randint(120, 255),
    )


def rgb_to_hex(color):
    """Преобразует RGB-цвет в HEX-формат."""
    return "#%02x%02x%02x" % color


def fade_color(color, alpha):
    """Имитирует прозрачность смешиванием цвета с фоном."""
    return tuple(
        int(
            BACKGROUND[i]
            + (color[i] - BACKGROUND[i]) * alpha
        )
        for i in range(3)
    )
