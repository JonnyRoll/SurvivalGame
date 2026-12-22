from BackEnd.Weapon.AWeapon import AWeapon
import pygame as py


class Gun(AWeapon):
    def __init__(self):
        super().__init__(10, 50, 5, 5, 5, False)


    def Attack(self, direction: py.Vector2):
        """Use the weapon and attacks towards the given direction"""


    def Reload(self):
        """Reloads this weapon, refilling its ammo to max capacity"""