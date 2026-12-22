from abc import ABC, abstractmethod
import pygame as py

class AContent(py.sprite.Sprite, ABC):
    """Is what every content on the board is"""

    def __init__(self, rect : py.FRect, speed : float):
        """The contractor which will define what variables this call has"""
        super().__init__()
        self.rect = rect
        self.speed = speed
        self.image = py.Surface((40, 40))

    def Center(self):
        """Gives the center of this content, in other words it's position"""
        return  self.rect.center

    def Move(self, direction: py.Vector2, dt: float):
        """
        Moves this content in the given direction.
        The content will move a distance bes on the given dt, time passed since last call, and it's speed
        """
        self.rect.move_ip(direction.x * self.speed * dt, direction.y * self.speed * dt)

    @abstractmethod
    def Collides(self, allOtherContent : list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""

    @abstractmethod
    def isAlive(self):
        """Checks if this content should still be contained in the game"""



