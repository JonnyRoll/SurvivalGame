from abc import abstractmethod
from pygame import FRect, time
from BackEnd.Content.Entity.AEntity import AEntity
from BackEnd.Weapon.AWeapon import AWeapon
from BackEnd.Events import END_INVINCIBILITY

class APlayer(AEntity):
    """This is the class that all enemies are"""

    def __init__(self, health : float, rect : FRect, speed : float, weapon : AWeapon ,  isInvincible : bool):
        super().__init__(health, rect, speed, isInvincible)
        self.weapon = weapon

    @abstractmethod
    def Attack(self, position : tuple[int, int]):
        """Tells this player's weapon to attack in the direction of the given position"""

    def setInvincable(self, invicabilityTime : int = 1000):
        """Makes this player invincable, and starts the timer to turn player invincability off
        :param invicabilityTime total time player will be invincable, base 1 secound
        """
        self.isInvincible = True
        time.set_timer(END_INVINCIBILITY, invicabilityTime, loops=1)


    def Reload(self):
        """Tells this player to reload their weapon"""
        self.weapon.Reload()

    def MovementVector(self, destination: py.Vector2) -> py.Vector2:
        return destination
