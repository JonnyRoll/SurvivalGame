import pygame as py
from BackEnd.Content.Bullet import Bullet
from BackEnd.Content.Entity.Enemy.AEnemy import AEnemy


class SpacialGridCell():

    def __init__(self):
        self.enemies: py.sprite.Group = py.sprite.Group()
        self.bullets: py.sprite.Group = py.sprite.Group()

    def InsertEnemy(self, newEnemy : AEnemy):
        """Adds the given enemy to the set of content in this cell"""
        self.enemies.add(newEnemy)

    def InsertBullet(self, newContent : Bullet):
        """Adds the given Bullet to the set of content in this cell"""
        self.bullets.add(newContent)

    def RemoveEnemy(self, oldEnemy : AEnemy):
        """removes the given enemy form the set of content in this cell"""
        self.enemies.remove(oldEnemy)

    def RemoveBullet(self, oldBullet: Bullet):
        """removes the given bullet form the set of content in this cell"""
        self.bullets.remove(oldBullet)