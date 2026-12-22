from pygame import FRect

from BackEnd.Content.AContent import AContent
from BackEnd.Content.Entity.Player.APlayer import APlayer
from BackEnd.Weapon.AWeapon import AWeapon
import pygame as py


class BasicPlayer(APlayer):

    def __init__(self, rect : FRect, weapon : AWeapon):
        super().__init__(100, rect, 100, weapon, False)
        self.image.fill("white")

    def Attack(self, position : tuple[int, int]):
        """Tells this player's weapon to attack in the direction of the given position"""
        return

    def Move(self, direction: py.Vector2, dt: float):
        """
        Moves this content in the given direction.
        The content will move a distance bes on the given dt, time passed since last call, and it's speed
        """
        self.rect.move_ip(direction.x * self.speed * dt, direction.y * self.speed * dt)

    def Collides(self, allOtherContent: list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""
        pass

    def isAlive(self):
        pass