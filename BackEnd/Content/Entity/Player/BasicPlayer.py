from pygame import FRect
from BackEnd.Content.Entity.Player.APlayer import APlayer
from BackEnd.Weapon.AWeapon import AWeapon


class BasicPlayer(APlayer):

    def __init__(self, hitbox : FRect, weapon : AWeapon):
        super().__init__(100, hitbox, 50, weapon, False)

    def Attack(self, position : tuple[int, int]):
        """Tells this player's weapon to attack in the direction of the given position"""
        pass