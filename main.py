# Example file showing a basic pygame "game loop"
import pygame as pg
import random
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    TITLE,
    PATH_IMAGES,
    BG,
    FPS,
)
from utils import randomVector2, randomImage
from ball import Ball
from entities import Player

# pygame setup
pg.init()
screen: pg.Surface = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pg.time.Clock()
running: bool = True

# SETTINGS
# image: pg.Surface = pg.image.load("assets/images/ball.png").convert_alpha()
# image = scale_img(image, BALL_SCALE)
# GROUPS
ball_group: pg.sprite.Group = pg.sprite.Group()
player_group: pg.sprite.GroupSingle = pg.sprite.GroupSingle()

for x in range(10):
    position: pg.math.Vector2 = randomVector2(20, SCREEN_WIDTH - 20)
    velocity: pg.math.Vector2 = randomVector2(2, 3)
    image: pg.Surface = randomImage()
    b1: Ball = Ball(image, randomVector2(0, SCREEN_WIDTH), randomVector2(2, 3))
    ball_group.add(b1)

b1: Ball = Ball(image, randomVector2(0, SCREEN_WIDTH), randomVector2(2, 3))
ball_group.add(b1)

p1: Player = Player("assets/images/ball1.png", (250, 250))
player_group.add(p1)

while running:
    dt: float = clock.tick(FPS) / 1000.0  # limits FPS to 60

    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_DOWN:
                moving_down = True
            if event.key == pg.K_UP:
                moving_up = True
            if event.key == pg.K_RIGHT:
                moving_right = True
            if event.key == pg.K_LEFT:
                moving_left = True

        if event.type == pg.KEYUP:
            if event.key == pg.K_DOWN:
                moving_down = False
            if event.key == pg.K_UP:
                moving_up = False
            if event.key == pg.K_RIGHT:
                moving_right = False
            if event.key == pg.K_LEFT:
                moving_left = False

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(BG)
    keys: pg.key.ScancodeWrapper = pg.key.get_pressed()

    # UPDATE
    ball_group.update()
    p1.update(dt, keys)

    # RENDER
    ball_group.draw(screen)
    player_group.draw(screen)

    # flip() the display to put your work on screen
    pg.display.flip()


pg.quit()
