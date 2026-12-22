from abc import abstractmethod
from pygame import Vector2, FRect
from BackEnd.Content.Entity.AEntity import AEntity


class AEnemy(AEntity):
    """This is the class that all enemies are"""

    def __init__(self, health : float, rect : FRect, speed : float, attackPower : int,  isInvincible : bool):
        super().__init__(health, rect, speed, isInvincible)
        self.attackPower = attackPower

    @abstractmethod
    def MovementVector(self, playerPosition : Vector2):
        """Determines the enemy's movement direction vector"""
