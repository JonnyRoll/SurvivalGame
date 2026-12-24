from abc import abstractmethod
from pygame import Vector2, FRect
from BackEnd.Content.Entity.AEntity import AEntity
from BackEnd.Weapon.AWeapon import AWeapon


class APlayer(AEntity):
    """This is the class that all enemies are"""

    def __init__(self, health : float, rect : FRect, speed : float, weapon : AWeapon ,  isInvincible : bool):
        super().__init__(health, rect, speed, isInvincible)
        self.weapon = weapon

    @abstractmethod
    def Attack(self, position : tuple[int, int]):
        """Tells this player's weapon to attack in the direction of the given position"""

    def GetPosition(self):
        """returns the center vector associated with the player position"""
        return self.rect.center

    def Reload(self):
        """Tells this player to reload their weapon"""
        self.weapon.Reload()

    def MovementVector(self, destination: py.Vector2) -> py.Vector2:
        return destination
