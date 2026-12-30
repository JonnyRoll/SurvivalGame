import pygame as py

class Camera:

    def __init__(self, screenWidth: int, screenHeight: int):
        self.screenCenter = py.Vector2(
            screenWidth / 2,
            screenHeight / 2
        )
        self.offset = py.Vector2(0, 0)
        self.screenWidth = screenWidth
        self.screenHeight = screenHeight

    def Update(self, playerPosition):
        """Centers the camera on the player."""
        self.offset = py.Vector2(playerPosition) - self.screenCenter

    def WorldToScreen(self, position = (0,0)) -> py.Vector2:
        """Determines where an object in your world should be drawn on your rendering surface."""
        return py.Vector2(position) - self.offset

    def ScreenToWorld(self, position : tuple[int,int]) -> py.Vector2:
        """Converts screen coordinates to world coordinates.USE FOR MOUSE CLICK"""
        return py.Vector2(position) + self.offset

    def GetVisibleArea(self) -> py.FRect:
        """Returns the visible are, the window coordinates, as a rect"""
        return py.FRect(
            self.offset.x,
            self.offset.y,
            self.screenWidth,
            self.screenHeight
        )