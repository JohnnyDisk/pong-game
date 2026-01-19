import pygame
import sys

class Brett:
    def __init__(self, bredde, høyde, caption="Pong"):
        self.BREDDE = bredde
        self.HØYDE = høyde
        self.RADER = 25 
        self.KOLONNER = 25 
        self.PALETT_HØYDE = 50

        # Farger
        self.HVIT = (255, 255, 255)
        self.SVART = (0, 0, 0)
        self.GRÅ = (200, 200, 200)
        self.FARGER = [
            (255, 0, 0),   # Rød
            (0, 255, 0),   # Grønn
            (0, 0, 255),   # Blå
            (255, 255, 0), # Gul
            (255, 165, 0), # Oransje
            (0, 255, 255), # Cyan
            (0, 0, 0),
            (255, 255, 255)
        ]

        pygame.init()

        self.skjerm = pygame.display.set_mode((self.BREDDE, self.HØYDE))
        pygame.display.set_caption(caption)

    def fill_screen(self, color):
        self.skjerm.fill(color)

    def update_display(self):
        pygame.display.flip()

    def quit_game(self):
        pygame.quit()
        sys.exit()