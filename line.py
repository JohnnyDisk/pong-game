import pygame

def draw_middle_line(win, game_board):
    segment_size = game_board.HØYDE // 40
    for i in range(10, game_board.HØYDE, segment_size * 2): 
        pygame.draw.rect(win, game_board.HVIT, (game_board.BREDDE // 2 - segment_size // 2, i, segment_size, segment_size))