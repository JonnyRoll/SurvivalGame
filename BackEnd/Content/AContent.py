from abc import ABC, abstractmethod
import pygame as py

class AContent(ABC):
    """Is what every content on the board is"""

    def __init__(self, hitbox : py.FRect, speed : float):
        """The contractor which will define what variables this call has"""
        self.hitbox = hitbox
        self.speed = speed

    @abstractmethod
    def Move(self, direction : py.Vector2, dt : float):
        """
        Moves this content in the given direction.
        The content will move a distance bes on the given dt, time passed since last call, and it's speed
        """


    @abstractmethod
    def Collides(self, allOtherContent : list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""


    @abstractmethod
    def Draw(self):
        """Draws the image associated with this content"""


    @abstractmethod
    def isAlive(self):
        """Checks if this content should still be contained in the game"""



