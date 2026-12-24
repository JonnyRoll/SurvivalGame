from abc import abstractmethod
from pygame import Vector2, FRect
from BackEnd.Content.Entity.AEntity import AEntity


class AEnemy(AEntity):
    """This is the class that all enemies are"""

    def __init__(self, health : float, rect : FRect, speed : float, attackPower : int,  isInvincible : bool):
        super().__init__(health, rect, speed, isInvincible)
        self.attackPower = attackPower

    def MovementVector(self, playerPosition : tuple) -> Vector2 :
        """Determines the enemy's movement direction vector"""
        direction = Vector2(playerPosition) - self.rect.center

        if direction.length_squared() > 0:
            return direction.normalize()
        return  Vector2(0,0)

