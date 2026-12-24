from pygame import FRect, Vector2
from BackEnd.Content.AContent import AContent
from BackEnd.Content.Entity.Enemy.AEnemy import AEnemy



class BasicEnemy(AEnemy):

    def __init__(self, rect : FRect):
        super().__init__(25, rect, 400, 10, False)
        self.image.fill("Green")

    def Attack(self, position : tuple[int, int]):
        """Tells this player's weapon to attack in the direction of the given position"""
        return

    def Collides(self, allOtherContent: list[AContent]):
        """Checks if this content collides with any of the other contents from the given list of contents"""
        pass

    def isAlive(self):
        pass
