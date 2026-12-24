from abc import ABC, abstractmethod
import pygame as py

class AContent(py.sprite.Sprite, ABC):
    """Is what every content on the board is"""

    def __init__(self, rect : py.FRect, speed : float):
        """The contractor which will define what variables this call has"""
        super().__init__()
        self.rect = rect
        self.speed = speed
        self.image = py.Surface((32, 32)) # the size of the content this should change for bullets

    def Center(self):
        """Gives the center of this content, in other words it's position"""
        return  self.rect.center

    def Move(self, newRect: py.FRect):
        """
        Moves this content to the given rect position.
        """
        self.rect = newRect

    @abstractmethod
    def MovementVector(self, destination: py.Vector2) -> py.Vector2:
        """Find the direction vector for the content to move towards the destination"""

    def NextPosition(self, direction: py.Vector2, dt: float) -> py.FRect:
        """Finds the new hitbox for this content"""
        movement = direction * self.speed * dt

        return self.rect.move(movement.x, movement.y)

    @abstractmethod
    def Collides(self, allOtherContent : list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""

    @abstractmethod
    def isAlive(self):
        """Checks if this content should still be contained in the game"""

    def GetPosition(self):
        """returns the center vector associated with the player position"""
        return self.rect.center



