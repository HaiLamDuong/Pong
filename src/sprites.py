from abc import abstractmethod
from random import choice, uniform

from settings import *


class GameObject(pygame.sprite.Sprite):
    def __init__(self, size, color, pos, speed, groups):
        super().__init__(groups)
        self.info = {"size": size, "color": color}
        self.createImage()
        self.rect = self.image.get_frect(center=pos)
        self.oldRect = self.rect.copy()

        # Movement
        self.direction = pygame.math.Vector2()
        self.speed = speed

    def createImage(self):
        self.image = pygame.surface.Surface(self.info["size"])
        self.image.fill(self.info["color"])


class Paddle(GameObject):
    def __init__(self, *args):
        super().__init__(*args)

    def createImage(self):
        self.image = pygame.Surface(self.info["size"], pygame.SRCALPHA)
        pygame.draw.rect(
            self.image,
            self.info["color"],
            pygame.FRect((0, 0), self.info["size"]),
            0,
            10,
        )
        self.shadowSurf = self.image.copy()
        pygame.draw.rect(
            self.shadowSurf,
            COLORS["paddle shadow"],
            pygame.FRect((0, 0), self.info["size"]),
            0,
            10,
        )

    @abstractmethod
    def getDirection(self):
        pass

    def move(self, dt):
        self.rect.center += self.direction * self.speed * dt
        self.rect.top = 0 if self.rect.top < 0 else self.rect.top
        self.rect.bottom = (
            WINDOW_HEIGHT if self.rect.bottom > WINDOW_HEIGHT else self.rect.bottom
        )

    def update(self, dt):
        self.getDirection()
        self.oldRect = self.rect.copy()
        self.move(dt)


class Player(Paddle):
    def __init__(self, *args):
        super().__init__(*args)

    def getDirection(self):
        keys = pygame.key.get_pressed()
        self.direction.y = int(keys[pygame.K_DOWN]) - int(keys[pygame.K_UP])


class Opponent(Paddle):
    def __init__(self, ball, *args):
        super().__init__(*args)
        self.ball = ball

    def getDirection(self):
        self.direction.y = 1 if self.rect.centery < self.ball.rect.centery else -1


class Ball(GameObject):
    def __init__(self, paddleSprites, updateScore, *args):
        super().__init__(*args)
        self.paddleSprites = paddleSprites
        self.updateScore = updateScore
        self.direction.x, self.direction.y = choice((-1, 1)), uniform(
            0.7, 0.8
        ) * choice((-1, 1))
        # Timer
        self.speedModifier = 0
        self.startTime = pygame.time.get_ticks()
        self.duration = 1000

    def createImage(self):
        self.image = pygame.Surface(self.info["size"], pygame.SRCALPHA)
        pygame.draw.circle(
            self.image,
            self.info["color"],
            (self.info["size"][0] / 2, self.info["size"][1] / 2),
            self.info["size"][0] / 2,
        )
        self.shadowSurf = self.image.copy()
        pygame.draw.circle(
            self.shadowSurf,
            COLORS["ball shadow"],
            (self.info["size"][0] / 2, self.info["size"][1] / 2),
            self.info["size"][0] / 2,
        )

    def wallCollision(self):
        if self.rect.top <= 0:
            self.rect.top = 0
            self.direction.y *= -1
        if self.rect.bottom >= WINDOW_HEIGHT:
            self.rect.bottom = WINDOW_HEIGHT
            self.direction.y *= -1
        if self.rect.left <= 0 or self.rect.right >= WINDOW_WIDTH:
            self.updateScore("player" if self.rect.left <= 0 else "opponent")
            self.reset()
        # if self.rect.bottom >= WINDOW_HEIGHT or self.rect.top <= 0:
        #     self.direction.y *= -1
        # if self.rect.right >= WINDOW_WIDTH or self.rect.left <= 0:
        #     self.direction.x *= -1

    def move(self, dt):
        self.rect.centerx += self.direction.x * self.speed * dt * self.speedModifier
        self.collision("horizontal")
        self.rect.centery += self.direction.y * self.speed * dt * self.speedModifier
        self.collision("vertical")

    def timer(self):
        if pygame.time.get_ticks() - self.startTime >= self.duration:
            self.speedModifier = 1
        else:
            self.speedModifier = 0

    def collision(self, direction):
        for sprite in self.paddleSprites:
            if not sprite.rect.colliderect(self.rect):
                continue
            if direction == "horizontal":
                if (
                    self.rect.right >= sprite.rect.left
                    and self.oldRect.right <= sprite.oldRect.left
                ):
                    self.rect.right = sprite.rect.left
                    self.direction.x *= -1
                if (
                    self.rect.left <= sprite.rect.right
                    and self.oldRect.left >= sprite.oldRect.right
                ):
                    self.rect.left = sprite.rect.right
                    self.direction.x *= -1
            else:
                if (
                    self.rect.top <= sprite.rect.bottom
                    and self.oldRect.top >= sprite.oldRect.bottom
                ):
                    self.rect.top = sprite.rect.bottom
                    self.direction.y *= -1
                if (
                    self.rect.bottom >= sprite.rect.top
                    and self.oldRect.bottom <= sprite.oldRect.top
                ):
                    self.rect.bottom = sprite.rect.top
                    self.direction.y *= -1

    def reset(self):
        self.rect.center = (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2)
        self.direction.x, self.direction.y = choice((-1, 1)), uniform(
            0.7, 0.8
        ) * choice((-1, 1))
        self.startTime = pygame.time.get_ticks()

    def update(self, dt):
        self.wallCollision()
        self.timer()
        self.oldRect = self.rect.copy()
        self.move(dt)
