from abc import abstractmethod, ABC
from pygame import Vector2, FRect

class AWeapon(ABC):
    """This is the abstract class that all weapons will inherit from"""

    def __init__(self, damage : float, attackRange: float, maxAmmo : int, currAmmo : int, reloadTime : float, isReloading : bool):
        self.damage = damage
        self.attackRange = attackRange
        self.maxAmmo = maxAmmo
        self.currAmmo = currAmmo
        self.reloadTime = reloadTime
        self.isReloading = isReloading

    @abstractmethod
    def Attack(self, direction : Vector2, staringPoint : tuple[float, float]):
        """Use the weapon and attacks towards the given direction starting from the given starting point"""

    @abstractmethod
    def Reload(self):
        """Reloads this weapon, refilling its ammo to max capacity"""

    def PerFrame(self):
        """This method will be called in each fram of the game"""

