import math
import numpy as np
from .SpacialGridCell import SpacialGridCell
from pygame import FRect, Surface, SRCALPHA
from ..Content.AContent import AContent
from ..Content.Entity.Enemy.AEnemy import AEnemy
from ..Content.Entity.Enemy.BasicEnemy import BasicEnemy


class SpacialGrid():

    def __init__(self, width : int, height : int):
        self.cellSize = 64
        self.spacialGrid= np.empty((math.ceil(height/ self.cellSize), math.ceil(width/ self.cellSize)), dtype=SpacialGridCell)
        # filling the spacial grid with individual instance of spacial grid cells
        for row in range(self.spacialGrid.shape[0]):
            for col in range(self.spacialGrid.shape[1]):
                self.spacialGrid[row, col] = SpacialGridCell()

        self.rows = self.spacialGrid.shape[0]
        self.cols = self.spacialGrid.shape[1]

    def GetCells(self, rect : FRect) -> list[SpacialGridCell]:
        """Returns a list of all the cells the given rect touches"""
        # stores all the cells the given rect is touching
        cellAccumulator = []

        startRow = max(0, math.floor(rect.top / self.cellSize))
        endRow = min(self.rows, math.ceil(rect.bottom / self.cellSize))

        startCol = max(0, math.floor(rect.left / self.cellSize))
        endCol = min(self.cols, math.ceil(rect.right / self.cellSize))

        for row in range(startRow, endRow):
            for col in range(startCol, endCol):
                cellAccumulator.append(self.spacialGrid[row,col])
        return cellAccumulator

    def InsertEnemy(self, newContent : AContent):
        """Insert the given content to the correct cell in the spacial grid"""
        contentCell = self.FindCell(newContent.rect)
        contentCell.InsertEnemy(newContent)


    def RemoveEnemy(self, oldContent : AContent):
        """Removes the given content from the cell it is in"""
        contentCell = self.FindCell(oldContent.rect)
        contentCell.RemoveEnemy(oldContent)

    def InsertBullet(self, newContent : AContent):
        """Insert the given content to the correct cell in the spacial grid"""
        contentCell = self.FindCell(newContent.rect)
        contentCell.InsertBullet(newContent)

    def RemoveBullet(self, oldContent : AContent):
        """Removes the given content from the cell it is in"""
        contentCell = self.FindCell(oldContent.rect)
        contentCell.RemoveBullet(oldContent)

    def FindCell(self, hitbox : FRect) -> SpacialGridCell:
        """Determines which cell the given content should be in"""
        x, y = hitbox.center # center coordinates of the given hitbox
        row = int(y // self.cellSize)
        col = int(x // self.cellSize)
        return self.spacialGrid[row, col]

    def AllEnemies(self, cells : list[SpacialGridCell]):
        """returns a set of all enemies within the list of spacial grid cells"""
        #all the content currently stored in the list of cells
        contentAccumulator = set()
        for cell in cells:
            contentAccumulator.update(cell.enemies)

        return contentAccumulator

    def EnemyCollision(self, newHitbox : FRect, exclusion : AEnemy | None = None) -> bool:
        """Checks if the given hit box collides with any enemy in this spacial grid"""
        searchArea = newHitbox.inflate(40, 40) # temporarily create a larger rectangle to find nearby enemies
        nearByEnemies = self.AllEnemies(self.GetCells(searchArea))
        for enemy in nearByEnemies:
            if enemy is exclusion:
                continue
            if enemy.rect.colliderect(newHitbox):
                return True

        return False





