"""Draws the icon. handheld.py and extended.py draw the games."""
import pygame

from device import Device
from panel import BLACK, RED


class Board(Device):
    CASE, TRIM = (52, 46, 40), (226, 206, 160)


def draw_icon(big: pygame.Surface) -> None:
    pygame.draw.rect(big, (206, 200, 186), (0, 0, 1024, 1024),
                     border_radius=180)
    pygame.draw.rect(big, BLACK, (90, 90, 844, 844), border_radius=80)
    board = Board()
    board.brightness = "bright"
    for x in range(4):
        for y in range(4):
            place = (236 + x * 184, 236 + y * 184)
            if (x, y) == (2, 1):
                pygame.draw.circle(big, (90, 40, 44), place, 40, 8)
            else:
                board.light(big, place, "dot", RED, 50)
