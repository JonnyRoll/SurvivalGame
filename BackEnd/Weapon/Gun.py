from BackEnd.Content.Bullet import Bullet
from BackEnd.Weapon.AWeapon import AWeapon
from BackEnd.Events import RELOAD_AMMO
import pygame as py


class Gun(AWeapon):
    def __init__(self):
        super().__init__(10, 900, 20, 20, 3000, False)


    def Attack(self, direction: py.Vector2, staringPoint : tuple[float, float]):
        if self.isReloading:
            return None

        self.currAmmo -= 1
        bullet = Bullet(py.FRect(staringPoint, (15,15)),600 , direction, self.attackRange, self.damage)
        if self.currAmmo <= 0:
            self.StartReloading()
        return bullet

    def StartReloading(self):
        self.isReloading = True
        py.time.set_timer(RELOAD_AMMO, self.reloadTime, 1)  # Reloading will take 3 Seconds