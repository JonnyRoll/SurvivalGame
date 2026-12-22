import math
import numpy as np
from .SpacialGridCell import SpacialGridCell
from pygame import FRect, Surface, SRCALPHA
from ..Content.AContent import AContent


class SpacialGrid():

    def __init__(self, width : int, height : int):
        self.cellSize = 64
        self.spacialGrid= np.empty((math.ceil(height/ self.cellSize), math.ceil(width/ self.cellSize)), dtype=SpacialGridCell)
        # filling the spacial grid with individual instance of spacial grid cells
        for row in range(self.spacialGrid.shape[0]):
            for col in range(self.spacialGrid.shape[1]):
                self.spacialGrid[row, col] = SpacialGridCell()

    def GetCells(self, hitbox : FRect):
        """Returns a list of all the cells the given hitbox touches"""
        # stores all the cells the given hitbox is touching
        cellAccumulator = []
        for row in range(math.floor(hitbox.top / self.cellSize), math.ceil(hitbox.bottom / self.cellSize)):
            for col in range(math.floor(hitbox.left / self.cellSize), math.ceil(hitbox.right / self.cellSize)):
                cellAccumulator.append(self.spacialGrid[row,col])
        return cellAccumulator

    def Insert(self, newContent : AContent):
        """Insert the given content to the correct cell in the spacial grid"""
        contentCell = self.FindCell(newContent)
        contentCell.Insert(newContent)


    def Remove(self, oldContent : AContent):
        """Removes the given content from the cell it is in"""
        contentCell = self.FindCell(oldContent)
        contentCell.Remove(oldContent)

    def FindCell(self, content : AContent):
        """Determines which cell the given content should be in"""
        cellCoordinates = content.hitbox.center
        row = int(cellCoordinates[0] // self.cellSize)
        col = int(cellCoordinates[1] // self.cellSize)
        return self.spacialGrid[row, col]

    def AllContent(self, cells : list[SpacialGridCell]):
        """returns a list of all content within the list of spacial grid cells"""
        #all the content currently stored in the list of cells
        contentAccumulator = set()
        for cell in cells:
            contentAccumulator.update(cell.contentInCell)

        return contentAccumulator

    def AllContent(self):
        """returns a set of all the content in this special grid"""
        contentAccumulator = set()
        for cell in self.spacialGrid.flat:
            contentAccumulator.update(cell.contentInCell)

        return contentAccumulator


