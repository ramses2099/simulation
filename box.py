import pygame as pg
from constants import (  
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)


class Box(pg.sprite.Sprite):
    def __init__(
        self,
        position: pg.math.Vector2,
        velocity: pg.math.Vector2,
        color: tuple[int, int, int],
        size: tuple[int, int],
    ):
        pg.sprite.Sprite.__init__(self)
        self.position: pg.math.Vector2 = position
        self.velocity: pg.math.Vector2 = velocity
        self.size: tuple[int, int] = size
        self.image = pg.Surface(size)
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.center = self.position

    def update(self) -> None:
        self.position += self.velocity

        if (
            self.position.x > SCREEN_WIDTH - self.size[0]
            or self.position.x < self.size[0]
        ):
            self.velocity.x *= -1
        if (
            self.position.y > SCREEN_HEIGHT - self.size[1]
            or self.position.y < self.size[1]
        ):
            self.velocity.y *= -1

        self.rect.center = self.position
