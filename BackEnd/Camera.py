import pygame as py

class Camera:

    def __init__(self, screenWidth: int, screenHeight: int):
        self.screenCenter = py.Vector2(
            screenWidth / 2,
            screenHeight / 2
        )
        self.offset = py.Vector2(0, 0)

    def Update(self, playerPosition):
        """Centers the camera on the player."""
        self.offset = py.Vector2(playerPosition) - self.screenCenter

    def WorldToScreen(self, position) -> py.Vector2:
        """Determines where an object in your world should be drawn on your rendering surface."""
        return py.Vector2(position) - self.offset

    def ScreenToWorld(self, position) -> py.Vector2:
        """Converts screen coordinates to world coordinates.USE FOR MOUSE CLICK"""
        return py.Vector2(position) + self.offset