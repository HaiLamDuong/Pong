from settings import *


class AllSprites(pygame.sprite.Group):
    def __init__(self):
        super().__init__()
        self.displaySurface = pygame.display.get_surface()

    def draw(self):
        for sprite in self:
            for i in range(5):
                self.displaySurface.blit(
                    sprite.shadowSurf,
                    sprite.rect.topleft + pygame.math.Vector2(i + 1, i + 1),
                )
        for sprite in self:
            self.displaySurface.blit(sprite.image, sprite.rect)
