import json

from groups import AllSprites
from settings import *
from sprites import Ball, Opponent, Player


class Game:
    def __init__(self):
        # Setup
        pygame.init()
        self.displaySurface = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption("Pong")
        self.clock = pygame.time.Clock()
        self.running = True
        # Groups
        self.allSprites = AllSprites()
        self.paddleSprites = pygame.sprite.Group()

        # Objects
        self.initObjects()

        # Score
        self.font = pygame.font.Font(None, 160)
        try:
            with open(join("data", "score.txt"), "r") as scoreFile:
                self.score = json.load(scoreFile)
        except Exception as e:
            self.score = {"player": 0, "opponent": 0}

    def displayScore(self):
        # Player
        playerSurf = self.font.render(
            str(self.score["player"]), True, COLORS["bg detail"]
        )
        playerRect = playerSurf.get_frect(
            center=(WINDOW_WIDTH / 2 + 100, WINDOW_HEIGHT / 2)
        )
        self.displaySurface.blit(playerSurf, playerRect)

        # Opponent
        opponentSurf = self.font.render(
            str(self.score["opponent"]), True, COLORS["bg detail"]
        )
        opponentRect = opponentSurf.get_frect(
            center=(WINDOW_WIDTH / 2 - 100, WINDOW_HEIGHT / 2)
        )
        self.displaySurface.blit(opponentSurf, opponentRect)

        # Line seperator
        pygame.draw.line(
            self.displaySurface,
            COLORS["bg detail"],
            (WINDOW_WIDTH / 2, 0),
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT),
            5,
        )

    def updateScore(self, side):
        self.score[side] += 1

    def initObjects(self):
        self.player = Player(
            SIZE["paddle"],
            COLORS["paddle"],
            POS["player"],
            SPEED["player"],
            (self.allSprites, self.paddleSprites),
        )
        self.ball = Ball(
            self.paddleSprites,
            self.updateScore,
            SIZE["ball"],
            COLORS["ball"],
            (WINDOW_WIDTH / 2, WINDOW_HEIGHT / 2),
            SPEED["ball"],
            self.allSprites,
        )
        self.opponent = Opponent(
            self.ball,
            SIZE["paddle"],
            COLORS["paddle"],
            POS["opponent"],
            SPEED["opponent"],
            (self.allSprites, self.paddleSprites),
        )

    def run(self):
        while self.running:
            # Delta time
            dt = self.clock.tick() / 1000
            # Event Loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    with open(join("data", "score.txt"), "w") as scoreFile:
                        json.dump(self.score, scoreFile)
            # Update
            self.allSprites.update(dt)
            # Draw
            self.displaySurface.fill(COLORS["bg"])
            self.displayScore()
            self.allSprites.draw()
            pygame.display.update()

        pygame.quit()


if __name__ == "__main__":
    game = Game()
    game.run()
