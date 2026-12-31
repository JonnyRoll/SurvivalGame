import pygame as py
import random
from BackEnd.Camera import Camera
from BackEnd.Content.AContent import AContent
from BackEnd.Content.Bullet import Bullet
from BackEnd.Content.Entity.Enemy.AEnemy import AEnemy
from BackEnd.Content.Entity.Enemy.BasicEnemy import BasicEnemy
from BackEnd.Content.Entity.Player.BasicPlayer import BasicPlayer
from BackEnd.SpacialGrid.SpacialGrid import SpacialGrid
from BackEnd.Weapon.Gun import Gun
from BackEnd.Events import SPAWN_ENEMY, END_INVINCIBILITY, INCREASE_SCORE, RELOAD_AMMO

py.init()
def create_window(width, height):
    """Creates a window relative to the size of the screen we are on (scales it) """
    w, h = py.display.get_desktop_sizes()[0]
    scale = min(w / width, h / height) * 0.85

    return py.display.set_mode(
        (int(width * scale), int(height * scale))
    )

# text font
font = py.font.SysFont("Arial", 32)

class Game:
    """This is the game class, and instance of this will make the game run"""

    def __init__(self):
        # Region Variables
        self.SCREEN_WIDTH = 1920
        self.SCREEN_HEIGHT = 1080

        self.WORLD_WIDTH = 5300
        self.WORLD_HEIGHT = 5300

        self.screen = create_window(self.SCREEN_WIDTH, self.SCREEN_HEIGHT)
        self.renderSurface = py.Surface((self.SCREEN_WIDTH, self.SCREEN_HEIGHT))
        self.background = py.image.load("../Assest/Ground.png").convert()

        self.player : BasicPlayer = BasicPlayer(py.FRect(1500, 1500, 32, 32), Gun())
        self.playerBounds = py.FRect(500, 500, 4000, 4000)

        self.spacialGrid = SpacialGrid(self.WORLD_WIDTH, self.WORLD_HEIGHT)

        self.clock = py.time.Clock()
        self.running = True

        self.allEntities = py.sprite.Group()
        self.allEntities.add(self.player)

        self.enemyGroup = py.sprite.Group()
        self.bulletGroup = py.sprite.Group()

        self.camera = Camera(self.SCREEN_WIDTH, self.SCREEN_HEIGHT)

        self.score = 0
        # End Region

        # Region Event Timer
        py.time.set_timer(SPAWN_ENEMY, 250) # every 0.25 seconds an enemy will spawn
        py.time.set_timer(INCREASE_SCORE, 1000) # every 1 second the game score increases by 1

    # Region Scaling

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

    def scale_position(self, position):
        """Rescales coordinates to fit the actual window displayed on the screen"""
        x, y = position # the position passed (for the full 1920 x 1080)
        return (
            x * self.SCREEN_WIDTH / self.screen.get_width(),  # 1920 / the actual screen width
            y * self.SCREEN_HEIGHT / self.screen.get_height() # 1080 / the actual screen height
        )

    # End Region


    # Region Game Loop

    def Run(self):
        """Control the game loop, will be called in every fram"""

        # the main loop (this runs every fram)
        while self.running:
            dt = self.clock.tick(60) / 1000.0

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

        for event in py.event.get():
            if event.type == py.QUIT or (event.type == py.KEYDOWN and event.key == py.K_ESCAPE):
                self.running = False
            if event.type == SPAWN_ENEMY:
                self.SpawnEnemy()
            if event.type == END_INVINCIBILITY:
                self.player.isInvincible = False
            if event.type == INCREASE_SCORE:
                self.score += 1
            if event.type == RELOAD_AMMO:
                self.player.RefillAmmo()

        # checks if the player is dead
        if self.player.isDead():
            self.running = False

        self.HandleUserInput(dt)
        self.MoveAllNonPlayerContent(dt)
        self.EntityCollisions()



    # End Region


    # Region Non-Player Movement

    def MoveAllNonPlayerContent(self, dt : float):
        """Moves all the entities"""
        self.MoveEnemies(dt)
        self.MoveBullets(dt)

    def MoveEnemies(self, dt: float):
        """Moves all the enemies"""
        for enemy in self.enemyGroup:
            enemy: AEnemy
            playerPos = py.Vector2(self.player.GetPosition())
            enemyPos = py.Vector2(enemy.GetPosition())
            MovementVector = enemy.MovementVector(playerPos)

            # all possible direction the enemy can move towards
            possibleHitbox = [enemy.NextPosition(MovementVector, dt),
                              enemy.NextPosition(enemy.MovementVector(py.Vector2(enemyPos.x, playerPos.y)), dt),
                              enemy.NextPosition(enemy.MovementVector(py.Vector2(playerPos.x, enemyPos.y)), dt),
                              enemy.NextPosition(MovementVector.rotate(90), dt),
                              # allows enemy to move around the obstacle
                              enemy.NextPosition(MovementVector.rotate(-90), dt)
                              # allows enemy to move around the obstacle
                              ]

            # moves said enemy in the first direction that is available, if non-available enemy will not move
            for possiblePos in possibleHitbox:
                if not self.spacialGrid.EnemyCollision(possiblePos, enemy):
                    self.MoveContent(enemy, possiblePos)
                    break

    def MoveBullets(self, dt : float):
        """Moves all the bullets currently in the bullet group"""
        for bullet in self.bulletGroup:
            bullet : Bullet
            #next possible position for the bullet
            nextPosition = bullet.NextMove(dt)
            # if the bullet should still move
            if bullet.HasRangeLeft() and self.IsInSpatialGrid(nextPosition):
                self.MoveContent(bullet, nextPosition)
                bullet.ReduceRemainingRange(dt)
            else:
                bullet.kill()

    def IsInSpatialGrid(self, hitbox : py.FRect) -> bool:
        """Determines if the given hitbox is in the bounds of the spacial grid"""
        xAxis, yAxis = hitbox.center

        return 0 <= xAxis < self.WORLD_WIDTH and 0 <= yAxis < self.WORLD_HEIGHT

    def MoveContent(self, content : AContent, newHitbox : py.FRect):
        """updates the given contents position to the given hitbox, moving the player and updating its position on the spacial grid"""
        old = self.spacialGrid.FindCell(content.rect)
        new = self.spacialGrid.FindCell(newHitbox)

        changedCell = old is not new

        if changedCell:
            self.spacialGrid.RemoveEnemy(content) if isinstance(content, AEnemy) else self.spacialGrid.RemoveBullet(content)

        content.Move(newHitbox)

        if changedCell:
            self.spacialGrid.InsertEnemy(content) if isinstance(content, AEnemy) else self.spacialGrid.InsertBullet(content)

    # End Region

    # Region Player Input

    def HandleUserInput(self, dt : float):
        """Handles all the events that happened in the current fram"""
        self.PlayerMovement(dt)
        self.PlayerWeaponInput()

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
            newHitBox.clamp_ip(self.playerBounds)
            self.player.Move(newHitBox)

    def PlayerWeaponInput(self):
        """Handles all the inputs the player can make to their weapon"""
        key = py.key.get_pressed()
        if key[py.K_r]:
            self.player.Reload()
        # only true when mouse just got pressed
        if py.mouse.get_just_pressed()[0]:
            self.PlayerAttack()

    def PlayerAttack(self):
        """Player will attack when this function is called and stores the bullet (if created) it into the required groups"""
        bullet = self.player.Attack((self.camera.ScreenToWorld(self.scale_position(py.mouse.get_pos()))))
        # sword swing attack or None will not be stored, sword swing needs to be added
        if isinstance(bullet, Bullet):
            self.spacialGrid.InsertBullet(bullet)
            self.allEntities.add(bullet)
            self.bulletGroup.add(bullet)

    # End Region

    # Region Enemy Spawning

    def SpawnEnemy(self):
        """Spawns an enemy on the board and places him in the correct grid in the spacial grid"""
        enemyRect = self.FindSpawnCoordinates(32, 32) # enemy are 40x40 pixels and thus will have a hit bix that size

        if enemyRect is not None:
            enemy = BasicEnemy(enemyRect)
            self.allEntities.add(enemy)
            self.enemyGroup.add(enemy)
            self.spacialGrid.InsertEnemy(enemy)

    def FindSpawnCoordinates(self, width : int , height : int) -> py.FRect | None:
        """Finds the spawn coordinates for a new enemy"""
        visibleArea = self.camera.GetVisibleArea()

        for attempt in range(20):
            x = random.randint(-1000, self.WORLD_WIDTH - width)
            y = random.randint(-1000, self.WORLD_HEIGHT - height)

            possibleRect = py.FRect(x, y, width, height)

            if possibleRect.colliderect(visibleArea):
                continue

            if self.spacialGrid.EnemyCollision(possibleRect):
                continue

            return possibleRect
        return None

    # End Region

    # Region Display

    def Draw(self):
        """Highest level draw function, responsible for calling helpers to draw the respective section of the game"""
        self.renderSurface.fill("black")
        self.renderSurface.blit(self.background, self.camera.WorldToScreen((-500, -250)))
        self.DrawContent()
        self.DisplayScore()
        self.DisplayHealth()
        self.DisplayAmmo()

    def DrawContent(self):
        """Draws all the content that are currently in the game"""
        # display all entity in the group
        for entity in self.allEntities:
            position = self.camera.WorldToScreen(entity.rect.topleft)
            self.renderSurface.blit(entity.image, position)

    def DisplayScore(self):
        """Displays the score board of the game on the screen"""
        textScore = font.render(f"Score : {self.score}", True, "White")
        self.renderSurface.blit(textScore, (self.renderSurface.get_width() - 200,  0)) # use false so we keep the pixelated look

    def DisplayHealth(self):
        """Displays the current players health on the screen"""
        textHealth = font.render(f"Health :", True, "White")
        self.renderSurface.blit(textHealth)  # use false so we keep the pixelated look
        py.draw.rect(self.renderSurface, "black", ((textHealth.width + 5, 10), (400,20)))
        py.draw.rect(self.renderSurface, "green", ((textHealth.width + 5, 10), (self.player.health * 4, 20)))

    def DisplayAmmo(self):
        """Displays the current amount of ammo left in the players weapon"""
        ammoLeft , maxAmmo = self.player.GetAmmoStats()
        reloadingText = font.render("Reloading!", True, (255, 200, 0))
        ammoStats = font.render(f"Ammo : {ammoLeft}/{maxAmmo}", True, "White")
        self.renderSurface.blit(reloadingText if self.player.IsReloading() else ammoStats , (0, 30))  # use false so we keep the pixelated look

    # End Region

    # Region Entity Collision

    def EntityCollisions(self):
        """
        Handles the collision between all different content interactions with one another in the game
        The interaction are handled in the following order;
        1. Bullet with and Enemy
        2. Enemy with a player
        """
        self.BulletEnemyCollision()
        self.PlayerEnemyCollision()

    def PlayerEnemyCollision(self):
        """Handles collision between the player and the enemies on the board"""

        relevantCells = self.spacialGrid.GetCells(self.player.rect)

        for cell in relevantCells:
            hit = self.player.Collides(cell.enemies)
            if not (hit is None or self.player.isInvincible) :
                hit: AEnemy
                self.player.HitEntity(hit.attackPower)
                self.player.setInvincable()
                return

    def BulletEnemyCollision(self):
        """Handles collision between bullets shoot by the player and the enemies on the board"""
        for bullet in self.bulletGroup:
            bullet : Bullet
            relevantCells = self.spacialGrid.GetCells(bullet.rect)

            for cell in relevantCells:
                hitEnemy = bullet.Collides(cell.enemies)

                if hitEnemy is not None:
                    hitEnemy: AEnemy
                    self.score += 5 if  hitEnemy.HitEntity(bullet.damage) else 0
                    bullet.kill()
                    break # moves to the next bullet as this one already hit somthing

    # End Region





    def RemoveDeadEntity(self):
        """Removes all the dead entity's from the spacial grid"""


# This will run the game!
if __name__ == "__main__":
    game = Game()
    game.Run()