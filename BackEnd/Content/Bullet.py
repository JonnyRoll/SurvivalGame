import pygame as py
from BackEnd.Content.AContent import AContent


class Bullet(AContent):
    """All bullets are an instance of this class"""

    def __init__(self, rect : py.FRect, speed : float, direction : py.Vector2, rangeRemaining : float, damage : float):
        super().__init__(rect, speed)
        self.direction = direction
        self.rangeRemaining = rangeRemaining
        self.damage = float

