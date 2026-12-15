# Example file showing a basic pygame "game loop"
import pygame as pg
import random
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    TITLE,
    BG,
    FPS,
)
from utils import randomColor, randomRadius, randomVector2
from box import Box

# pygame setup
pg.init()
screen: pg.Surface = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pg.time.Clock()
running: bool = True


# SETTINGS
box_group: pg.sprite.Group = pg.sprite.Group()

for x in range(10):
    position: pg.math.Vector2 = randomVector2(0, SCREEN_WIDTH)
    velocity: pg.math.Vector2 = randomVector2(2, 3)
    color: tuple[int, int, int] = randomColor()
    size: tuple[int, int] = (random.randint(10, 25), random.randint(10, 25))
    box = Box(position, velocity, color, size)
    box_group.add(box)


while running:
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

    # UPDATE
    box_group.update()

    # RENDER
    box_group.draw(screen)

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pg.quit()
