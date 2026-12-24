from BackEnd.Content.AContent import AContent
from pygame import FRect, Surface, SRCALPHA
from BackEnd.Content.Bullet import Bullet
from BackEnd.Content.Entity.Enemy.AEnemy import AEnemy


class SpacialGridCell():

    def __init__(self):
        self.enemies: set[AEnemy] = set()
        self.bullets: set[Bullet] = set()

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

    def GetEnemies(self):
        """Returns all the Enemies that is currently in this cell"""
        return self.enemies