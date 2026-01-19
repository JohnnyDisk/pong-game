import pygame 
import sys 
from brett import SVART
import brett

while True: 
  for hendelse in pygame.event.get(): 
    if hendelse.type == pygame.QUIT: 
      pygame.quit() 
      sys.exit() 

  brett.skjerm.fill(SVART) 
  pygame.display.flip() 
