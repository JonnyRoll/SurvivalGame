from abc import ABC

import pygame as py
from BackEnd.Content.AContent import AContent


class AEntity(AContent, ABC):
    """this class is wheat every enemy or player will be"""
    
    def __init__(self, health : float, rect : py.FRect, speed : float, isInvincible : bool ):
        super().__init__(rect, speed)
        self.isInvincible = isInvincible
        self.health = health

    def isDead(self) -> bool :
        """Checks if this entity should still be contained in the game"""
        return self.health <= 0

    def HitEntity(self, damageTaken: float) -> bool:
        """
        Reduces the entity's health by the given damage amount.
        If the entity dies, removes it from all sprite groups.
        Returns True if the entity is dead, otherwise False.
        """
        self.health -= damageTaken
        if wasEntityKilled := self.isDead():
            self.kill()
        return wasEntityKilled





        
