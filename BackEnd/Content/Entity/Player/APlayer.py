from abc import ABC, abstractmethod
from typing import Tuple

from pygame import Vector2, FRect
from BackEnd.Content.Entity.AEntity import AEntity


class APlayer(AEntity):
    """This is the class that all enemies are"""

    def __init__(self, health : float, hitbox : FRect, speed : float, weapon ,  isInvincible : bool):
        super().__init__(health, hitbox, speed, isInvincible)
        self.weapon = weapon

    @abstractmethod
    def Attack(self, position : Tuple[int]):
        """Tells this player's weapon to attack in the direction of the given position"""

    def Reload(self):
        """Tells this player to reload their weapon"""
        #weapon.Reload()
