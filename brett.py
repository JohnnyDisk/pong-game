import pygame 
import sys 

# Konstanter 
BREDDE, HØYDE = 800, 600 
RADER, KOLONNER = 25, 25 
PALETT_HØYDE = 50

# Farger 
HVIT = (255, 255, 255) 
SVART = (0, 0, 0) 
GRÅ = (200, 200, 200) 
FARGER = [ 
  (255, 0, 0),   # Rød 
  (0, 255, 0),   # Grønn 
  (0, 0, 255),   # Blå 
  (255, 255, 0), # Gul 
  (255, 165, 0), # Oransje 
  (0, 255, 255), # Cyan
  (0, 0, 0),
  (255, 255, 255)  
] 

# Initialiser pygame 
pygame.init() 

# Setter opp skjermen 
skjerm = pygame.display.set_mode((BREDDE, HØYDE)) 
pygame.display.set_caption("Pong") 
