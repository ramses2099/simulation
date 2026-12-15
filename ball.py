import pygame as pg
from constants import (
    WHITE,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)


class Ball(pg.sprite.Sprite):
    def __init__(
        self,
        position: pg.math.Vector2,
        velocity: pg.math.Vector2,
        radius: int,
        color: tuple[int, int, int],
        width: int,
    ):
        pg.sprite.Sprite.__init__(self)
        self.position: pg.math.Vector2 = position
        self.velocity: pg.math.Vector2 = velocity
        self.radius = radius
        self.color = color
        self.width = width

    def draw(self, surface: pg.Surface) -> None:
        pg.draw.circle(surface, self.color, self.position, self.radius)
        pg.draw.circle(surface, WHITE, self.position, self.radius, self.width)

    def update(self) -> None:
        self.position += self.velocity

        if (
            self.position.x > SCREEN_WIDTH - self.radius
            or self.position.x < self.radius
        ):
            self.velocity.x *= -1
        if (
            self.position.y > SCREEN_HEIGHT - self.radius
            or self.position.y < self.radius
        ):
            self.velocity.y *= -1
