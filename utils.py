import pygame as pg
import random
from constants import BALL_SCALE


def randomColor() -> tuple[int, int, int]:
    return tuple(random.randint(0, 255) for _ in range(3))


def randomVector2(min: int, max: int) -> pg.math.Vector2:
    x: int = random.randint(min, max)
    y: int = random.randint(min, max)
    return pg.math.Vector2(x, y)


def randomRadius(min: int, max: int) -> int:
    return random.randint(min, max)


# helped function to scale image
def scale_img(image: pg.Surface, scale: int) -> pg.Surface:
    w = image.get_width() * scale
    h = image.get_height() * scale
    return pg.transform.scale(image, (w, h))


def randomImage() -> pg.Surface:
    index: int = random.randint(1, 5)
    original: pg.Surface = pg.image.load(f"assets/images/ball{index}.png").convert_alpha()
    image = pg.transform.scale(original, (32, 32))
    return image
