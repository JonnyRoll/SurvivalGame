from abc import abstractmethod, ABC
from pygame import Vector2

class AWeapon(ABC):
    """This is the abstract class that all weapons will inherit from"""

    def __init__(self, damage : float, attackRange: float, maxAmmo : int, currAmmo : int, reloadTime : int, isReloading : bool):
        self.damage = damage
        self.attackRange = attackRange
        self.maxAmmo = maxAmmo
        self.currAmmo = currAmmo
        self.reloadTime = reloadTime # in milisecounds
        self.isReloading = isReloading

    @abstractmethod
    def Attack(self, direction : Vector2, staringPoint : tuple[float, float]):
        """Use the weapon and attacks towards the given direction starting from the given starting point"""

    @abstractmethod
    def StartReloading(self):
        """Starts Reloading this weapon by starting the async, refilling its ammo to max capacity"""

    def RefileAmmo(self):
        """refilles the currAmmo to the max ammo amount after the gun has finished relaoding"""
        self.currAmmo = self.maxAmmo
        self.isReloading = False

    def GetAmmoStats(self) -> tuple[int, int]:
        """Retrives the ammo stats of this weapon"""
        return (self.currAmmo, self.maxAmmo)

