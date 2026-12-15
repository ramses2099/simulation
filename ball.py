import pygame as pg
from constants import WHITE


class Ball(pg.sprite.Sprite):
    def __init__(
        self,
        position: pg.math.Vector2,
        radius: int,
        color: tuple[int, int, int],
        width: int,
    ):
        pg.sprite.Sprite.__init__(self)
        self.position: pg.math.Vector2 = position
        self.radius = radius
        self.color = color
        self.width = width

    def draw(self, surface: pg.Surface) -> None:
        pg.draw.circle(surface, self.color, self.position, self.radius)
        pg.draw.circle(surface, WHITE, self.position, self.radius, self.width)

    def update(self) -> None:
        pass
