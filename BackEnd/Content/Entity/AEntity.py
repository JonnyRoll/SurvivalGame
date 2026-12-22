import pygame as py
from BackEnd.Content.AContent import AContent


class AEntity(AContent):
    """this class is wheat every enemy or player will be"""
    
    def __init__(self, health : float, hitbox : py.FRect, speed : float, isInvincible : bool ):
        super().__init__(hitbox, speed)
        self.isInvincible = isInvincible
        self.health = health


    def TakeDamage(self, damageTaken: float):
        """Reduces the health of this entity by the given amount"""
        self.health -= damageTaken



        
