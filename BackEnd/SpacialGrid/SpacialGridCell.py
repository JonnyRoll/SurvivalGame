from BackEnd.Content.AContent import AContent
from pygame import FRect, Surface, SRCALPHA

class SpacialGridCell():

    def __init__(self):
        self.contentInCell = set()

    def Insert(self, newContent : AContent):
        """Adds the given content to the set of content in this cell"""
        self.contentInCell.add(newContent)

    def Remove(self, oldContent : AContent):
        """removes the given content form the set of content in this cell"""
        self.contentInCell.remove(oldContent)

    def GetEntities(self):
        """Returns all the content that is currently in this cell"""
        return self.contentInCell