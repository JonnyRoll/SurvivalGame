from pygame import FRect

from BackEnd.Content.AContent import AContent
from BackEnd.Content.Entity.Player.APlayer import APlayer
from BackEnd.Weapon.AWeapon import AWeapon
import pygame as py


class BasicPlayer(APlayer):

    def __init__(self, rect : FRect, weapon : AWeapon):
        super().__init__(100, rect, 500, weapon, False)
        self.image.fill("white")

    def Attack(self, destination : py.Vector2):
        """Tells this player's weapon to attack in the direction of the given destination, the weapon will shoot based on the destination vector given to it"""
        # find the direction vector of the bullet
        directionVector = (destination - py.Vector2(self.rect.center)).normalize()
        return self.weapon.Attack(directionVector, self.rect.center)

    def Collides(self, allOtherContent: list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""
        pass

    def isAlive(self):
        pass

