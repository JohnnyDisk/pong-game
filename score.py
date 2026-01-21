import pygame

pygame.font.init()

SCORE_FONT = pygame.font.SysFont("monospace", 40, bold=True) 

def draw_scores(win, width, color, score_p1, score_p2):
    p1_text = SCORE_FONT.render(f"{score_p1}", 1, color)
    p2_text = SCORE_FONT.render(f"{score_p2}", 1, color)
    win.blit(p1_text, (width // 4 - p1_text.get_width() // 2, 20))
    win.blit(p2_text, (width * (3/4) - p2_text.get_width() // 2, 20))   