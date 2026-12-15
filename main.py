# Example file showing a basic pygame "game loop"
import pygame as pg
from constants import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    TITLE,
    BG,
    FPS,
)

from ball import Ball

# pygame setup
pg.init()
screen: pg.Surface = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pg.display.set_caption(TITLE)
# create clock for maintaining frame rate
clock = pg.time.Clock()
running: bool = True


# SETTINGS
b1 = Ball(pg.math.Vector2(250, 250), pg.math.Vector2(2.5, 2), 25, (255, 0, 0), 3)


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
    b1.update()

    # RENDER
    b1.draw(screen)

    # flip() the display to put your work on screen
    pg.display.flip()

    clock.tick(FPS)  # limits FPS to 60

pg.quit()
