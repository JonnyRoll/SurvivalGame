import pygame as py
from BackEnd.Content.AContent import AContent


class Bullet(AContent):
    """All bullets are an instance of this class"""

    def __init__(self, rect : py.FRect, speed : float, direction : py.Vector2, rangeRemaining : float, damage : float):
        super().__init__(rect, speed)
        self.direction = direction
        self.range = rangeRemaining
        self.damage = damage
        self.image = py.Surface((15,15))
        self.image.fill("yellow")

    def MovementVector(self, destination: py.Vector2) -> py.Vector2:
        """Find the direction vector for the content to move towards the destination"""

    def Collides(self, otherContent: list[AContent]) -> AContent | None:
        return self.rect.collideobjects(otherContent)


    def isAlive(self):
        """Checks if this content should still be contained in the game"""

    def NextMove(self, dt : float):
        """Computes the next move of the bullet"""
        return super().NextPosition(self.direction, dt)

    def ReduceRemainingRange(self, dt : float):
        """Reduces the range remaining for the bullet, as it has just moved a distance of speed * delta time """
        self.range -= self.speed * dt

    def HasRangeLeft(self) -> bool:
        """returns if the bullet still has range to travel"""
        return self.range > 0

