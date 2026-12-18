import pygame as pg
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
)


class Actor(pg.sprite.Sprite):
    def __init__(
        self, image_path: str, pos: tuple[int, int], size: tuple[int, int] = (32, 32)
    ) -> None:
        pg.sprite.Sprite.__init__(self)
        raw = pg.image.load(image_path).convert_alpha()
        self.image = pg.transform.smoothscale(raw, size)
        self.rect = self.image.get_rect(center=pos)
        self.mask = pg.mask.from_surface(self.image)


class Player(Actor):
    def __init__(self, image_path, pos: tuple[int, int]) -> None:
        super().__init__(image_path, pos)
        self.speed = 300.0
        self.pos: pg.math.Vector2 = pg.math.Vector2(pos)

    def update(self, dt: float, keys: pg.key.ScancodeWrapper) -> None:
        move: pg.math.Vector2 = pg.math.Vector2(
            keys[pg.K_RIGHT] - keys[pg.K_LEFT], keys[pg.K_DOWN] - keys[pg.K_UP]
        )
        if move.length_squared() > 0:
            move = move.normalize() * self.speed * dt
            self.pos += move
            self.rect.center = (round(self.pos.x), round(self.pos.y))
            self.rect.clamp_ip(pg.Rect(0, 0, SCREEN_WIDTH, SCREEN_HEIGHT))
            self.pos.update(self.rect.center)


class Enemy(Actor):
    def __init__(self, image_path, pos: tuple[int, int], vel: tuple[int, int]) -> None:
        super().__init__(image_path, pos, (64, 64))
        self.pos: pg.math.Vector2 = pg.math.Vector2(pos)
        self.vel: pg.math.Vector2 = pg.math.Vector2(vel)
        self.offset: int = 20

    def update(self, dt: float) -> None:
        self.pos.x += self.vel.x * dt
        self.pos.y += self.vel.y * dt
        self.rect.center = (round(self.pos.x), round(self.pos.y))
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

        self.pos.update(self.rect.center)
