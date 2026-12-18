import pygame as pg
from constants import (
    WHITE,
    SCALE,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)


class Ball(pg.sprite.Sprite):
    def __init__(
        self, image: pg.Surface, position: pg.math.Vector2, velocity: pg.math.Vector2
    ):
        pg.sprite.Sprite.__init__(self)
        self.image: pg.Surface = image
        self.rect = self.image.get_rect()
        self.position = position
        self.velocity = velocity
        self.rect.center = self.position
        self.offset = 20

    def update(self) -> None:
        self.position += self.velocity

        if (
            self.position.x > SCREEN_WIDTH - self.offset
            or self.position.x < self.offset
        ):
            self.velocity.x *= -1
        if (
            self.position.y > SCREEN_HEIGHT - self.offset
            or self.position.y < self.offset
        ):
            self.velocity.y *= -1

        self.rect.center = self.position
