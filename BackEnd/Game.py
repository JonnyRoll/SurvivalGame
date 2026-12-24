import pygame as py
from pygame import FRect
import random
from BackEnd.Camera import Camera
from BackEnd.Content.AContent import AContent
from BackEnd.Content.Entity.Enemy.AEnemy import AEnemy
from BackEnd.Content.Entity.Enemy.BasicEnemy import BasicEnemy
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
        self.SCREENWIDTH = 1920
        self.SCREENHEIGHT = 1080

        self.WORLDWIDTH = 3000
        self.WORLDHEIGHT = 3000

        self.player = BasicPlayer(FRect(1500, 1500, 10, 10), Gun())

        self.spacialGrid = SpacialGrid(self.WORLDWIDTH, self.WORLDHEIGHT)

        self.clock = py.time.Clock()
        self.running = True

        self.screen = create_window(self.SCREENWIDTH, self.SCREENHEIGHT)
        self.renderSurface = py.Surface((self.SCREENWIDTH, self.SCREENHEIGHT))

        self.allEntities = py.sprite.Group()
        self.allEntities.add(self.player)

        self.enemyGroup = py.sprite.Group()
        self.bulletGroup = py.sprite.Group()

        self.camera = Camera(self.SCREENWIDTH, self.SCREENHEIGHT)

        self.SPAWN_INTERVAL = 1.0
        self.spawnTimer = 0.0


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


    def Run(self):
        """Control the game loop, will be called in every fram"""

        # the main loop (this runs every fram)
        while self.running:
            dt = self.clock.tick(60) / 1000.0

            for event in py.event.get():
                if event.type == py.QUIT:
                    self.running = False

            self.renderSurface.fill("black")
            self.GameLoop(dt)
            self.camera.Update(self.player.rect.center)
            self.Draw()

            self.screen.blit(self.scale_image(self.renderSurface), (0, 0))

            py.display.flip()

    def GameLoop(self, dt: float):
        """
        this method will be called at every fram after making sure we didn't close the game!
        each operation will be doe per fram and movement will happen based on time passed since last call
        """
        self.spawnTimer += dt
        # know when to spawn enemy
        if self.spawnTimer >= self.SPAWN_INTERVAL:
            self.SpawnEnemy()
            self.spawnTimer -= self.SPAWN_INTERVAL

        self.HandleUserInput(dt)
        self.MoveAllEntities(dt)

    def MoveAllEntities(self, dt : float):
        """Moves all the entities"""
        self.MoveEnemies(dt)

    def MoveEnemies(self, dt : float):
        """Moves all the enemies"""
        for enemy in self.enemyGroup:
            enemy : AEnemy
            newHitbox = enemy.NextPosition(self.player.GetPosition(), dt)

            if self.spacialGrid.EnemyCollision(newHitbox, enemy):
                continue
            else:
                self.MoveContent(enemy, newHitbox)

    def MoveContent(self, content : AContent, newHitbox : FRect):
        """updates the given contents position to the given hitbox, moving the player and updating its position on the spacial grid"""
        old = self.spacialGrid.FindCell(content.rect)
        new = self.spacialGrid.FindCell(newHitbox)

        changedCell = old is not new

        if changedCell:
            self.spacialGrid.Remove(content)

        content.Move(newHitbox)

        if changedCell:
            self.spacialGrid.Insert(content)


    def Draw(self):
        """Draws all the entries that are currently in the game"""
        # display all entity in the group
        for entity in self.allEntities:
            position = self.camera.WorldToScreen(entity.rect.topleft)
            self.renderSurface.blit(entity.image, position)
            #screenPosition = py.Vector2(entity.rect.topleft) - self.camera.offset
            #py.draw.rect(self.screen, "red",
            #             py.FRect(screenPosition, entity.rect.size), 1)

    def HandleUserInput(self, dt : float):
        """Handles all the events that happened in the current fram"""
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
            newHitBox = self.player.NextPosition(playerVelocity.normalize(), dt)
            self.player.Move(newHitBox)


    def CollisionHandling(self):
        """Handles the collision between all content in the game"""

    def RemoveDeadEntity(self):
        """Removes all the dead entity's from the spacial grid"""

    def SpawnEnemy(self):
        """Spawns an enemy on the board and places him in the correct grid in the spacial grid"""
        enemyRect = self.FindSpawnCoordinates(32, 32) # enemy are 40x40 pixels and thus will have a hit bix that size

        if enemyRect is not None:
            enemy = BasicEnemy(enemyRect)
            self.allEntities.add(enemy)
            self.enemyGroup.add(enemy)
            self.spacialGrid.Insert(enemy)


    def FindSpawnCoordinates(self, width : int , height : int) -> FRect | None:
        """Finds the spawn coordinates for a new enemy"""
        visibleArea = self.camera.GetVisibleArea()

        for attempt in range(20):
            x = random.randint(0, self.WORLDWIDTH - width)
            y = random.randint(0, self.WORLDHEIGHT - height)

            possibleRect = py.FRect(x, y, width, height)

            if possibleRect.colliderect(visibleArea):
                continue

            if self.spacialGrid.EnemyCollision(possibleRect):
                continue

            return possibleRect
        return None




# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()