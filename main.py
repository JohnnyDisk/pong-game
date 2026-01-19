import pygame
import sys
from brett import Brett
from player import Player
from ball import Ball
from score import draw_scores
from line import draw_middle_line

pygame.init()

game_board = Brett(800, 600)

player1 = Player(10, game_board.HØYDE // 2 - 50, 20, 100,
                 game_board.HVIT, game_board.skjerm,
                 game_board.HØYDE, pygame.K_w, pygame.K_s)

player2 = Player(game_board.BREDDE - 30,
                 game_board.HØYDE // 2 - 50, 20, 100,
                 game_board.HVIT, game_board.skjerm,
                 game_board.HØYDE, pygame.K_UP, pygame.K_DOWN)

ball = Ball(game_board.BREDDE // 2 - Ball.BALL_SIZE // 2, game_board.HØYDE // 2 - Ball.BALL_SIZE // 2)

player1_score = 0
player2_score = 0

def draw(win, paddles, ball_obj, score_p1, score_p2):
    win.fill(game_board.SVART)

    draw_scores(win, game_board.BREDDE, game_board.HVIT, score_p1, score_p2)
    
    for paddle in paddles:
        paddle.draw()
    
    ball_obj.draw(win)

    draw_middle_line(win, game_board)

    pygame.display.update()

FPS = 60
clock = pygame.time.Clock()

while True:
    clock.tick(FPS)

    for hendelse in pygame.event.get():
        if hendelse.type == pygame.QUIT:
            game_board.quit_game()
        
        player1.handle_event(hendelse)
        player2.handle_event(hendelse)

    # Move players
    player1.move()
    player2.move()

    # Move ball
    ball.move()

    # Ball collision with top/bottom walls
    if ball.y + ball.height >= game_board.HØYDE or ball.y <= 0:
        ball.bounce_y()

    # Ball collision with paddles
    if ball.x_vel < 0: # Moving left
        if ball.get_rect().colliderect(player1.rect):
            ball.bounce_x(player1.y_vel_current)
            # Adjust ball position to prevent sticking
            ball.x = player1.rect.right 
    else: # Moving right
        if ball.get_rect().colliderect(player2.rect):
            ball.bounce_x(player2.y_vel_current)
            # Adjust ball position to prevent sticking
            ball.x = player2.rect.left - ball.width 

    # Scoring
    if ball.x < 0: # Ball goes past left paddle
        player2_score += 1
        ball.reset()
    elif ball.x + ball.width > game_board.BREDDE: # Ball goes past right paddle
        player1_score += 1
        ball.reset()
    
    draw(game_board.skjerm, [player1, player2], ball, player1_score, player2_score)