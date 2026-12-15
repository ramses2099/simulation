import pygame as pg
import random


def randomColor() -> tuple[int, int, int]:
    return tuple(random.randint(0, 255) for _ in range(3))


def randomVector2(min: int, max: int) -> pg.math.Vector2:
    x: int = random.randint(min, max)
    y: int = random.randint(min, max)
    return pg.math.Vector2(x, y)


def randomRadius(min: int, max: int) -> int:
    return random.randint(min, max)
