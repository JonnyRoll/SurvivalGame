from abc import ABC

import pygame as py
from BackEnd.Content.AContent import AContent


class AEntity(AContent, ABC):
    """this class is wheat every enemy or player will be"""
    
    def __init__(self, health : float, rect : py.FRect, speed : float, isInvincible : bool ):
        super().__init__(rect, speed)
        self.isInvincible = isInvincible
        self.health = health

    def isAlive(self) -> bool :
        """Checks if this entity should still be contained in the game"""
        return self.health > 0

    def TakeDamage(self, damageTaken: float):
        """Reduces the health of this entity by the given amount"""
        self.health -= damageTaken
        if not self.isAlive():
            self.kill()





        
