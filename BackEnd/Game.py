import pygame as py

from BackEnd.Content.Entity.Player.BasicPlayer import BasicPlayer
from BackEnd.SpacialGrid.SpacialGrid import SpacialGrid


py.init()
def create_window(width, height):
    """Creates a window relative to the size of the screen we are on (scales it) """
    w, h = py.display.get_desktop_sizes()[0]
    scale = min(w / width, h / height) * 0.85

    return py.display.set_mode(
        (int(width * scale), int(height * scale))
    )

class Game():
    """This is the game class, and instance of this will make the game run"""

    def __init__(self):
        self.SCREENHEIGHT = 1920
        self.SCREENWIDTH = 1080
        self.player = 1
        self.spacialGrid = SpacialGrid(self.SCREENWIDTH, self.SCREENHEIGHT)
        self.clock = py.time.Clock()
        self.running = True
        self.screen = create_window(1920, 1080)


    def scale_image(self, image):
        """
        Rescales the given image to fit withing this screen
        """
        w, h = image.get_size()
        sw, sh = self.screen.get_size()

        scale = min(sw / w, sh / h)

        return py.transform.scale(
            image, (int(w * scale), int(h * scale))
        )

    def GameLoop(self, dt : float):
        """
        this method will be called at every fram after making sure we didn't close the game!
        each operation will be doe per fram and movement will happen based on time passed since last call
        """
        pass


    def Run(self):
        """Control the game loop, will be called in every fram"""

        # the main loop (this runs every fram)
        while self.running:
            dt = self.clock.tick(60) / 1000.0  # see how many seconds elapsed ( has to called inside the loop)

            self.HandleInput()

            self.GameLoop(dt)
            py.display.flip() # displays the information
            self.clock.tick(60)

    def HandleInput(self):
        """Handles all the events that happened in the current fram"""
        for event in py.event.get():
            if event.type == py.QUIT:
                self.running = False

    def CollisionHandling(self):
        """Handles the collision between all content in the game"""

    def RemoveDeadEntity(self):
        """Removes all the dead entity's from the spacial grid"""

# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()