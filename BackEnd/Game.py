import pygame as py
from pygame import FRect
from BackEnd.Content.Entity.Player.BasicPlayer import BasicPlayer
from BackEnd.SpacialGrid.SpacialGrid import SpacialGrid
from BackEnd.Weapon.Gun import Gun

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
        self.player = BasicPlayer(FRect(960, 540, 10, 10), Gun())
        self.spacialGrid = SpacialGrid(self.SCREENWIDTH, self.SCREENHEIGHT)
        self.clock = py.time.Clock()
        self.running = True
        self.screen = create_window(1920, 1080)
        self.allEntities = py.sprite.Group()
        self.allEntities.add(self.player)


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

        # display all entity in the group
        for entity in self.allEntities:
            self.screen.blit(entity.image, entity.rect.topleft)


    def Run(self):
        """Control the game loop, will be called in every fram"""

        # the main loop (this runs every fram)
        while self.running:
            dt = self.clock.tick(60) / 1000.0  # see how many seconds elapsed ( has to called inside the loop)
            self.screen.fill("black")
            self.HandleInput(dt)

            self.GameLoop(dt)
            py.display.flip() # displays the information
            self.clock.tick(60)

    def HandleInput(self, dt : float):
        """Handles all the events that happened in the current fram"""
        for event in py.event.get():
            if event.type == py.QUIT:
                self.running = False
        self.PlayerMovement(dt)

    def PlayerMovement(self, dt : float):
        """Moves the player based on which key is pressed"""
        key = py.key.get_pressed()
        playerVelocity: py.Vector2 = py.Vector2(0, 0)
        if key[py.K_w]:
            playerVelocity.y -= 1
        if key[py.K_s]:
            playerVelocity.y += 1
        if key[py.K_a]:
            playerVelocity.x -= 1
        if key[py.K_d]:
            playerVelocity.x += 1

        if playerVelocity.length_squared() > 0:
            self.player.Move(playerVelocity.normalize(), dt)


    def CollisionHandling(self):
        """Handles the collision between all content in the game"""

    def RemoveDeadEntity(self):
        """Removes all the dead entity's from the spacial grid"""

    def SpawnEnemy(self):
        """Spawns an enemy on the board and places him in the correct grid in the spacial grid"""



# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()