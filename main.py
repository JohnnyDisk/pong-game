import pygame
import sys
from brett import Brett
from player import Player
from score import draw_scores
from line import draw_middle_line
from ball import Ball
from startskjerm import show_start_screen

# Initialize Pygame once at the very beginning
pygame.init()

# Define screen dimensions
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Pong Game")

def run_game():
    # Game setup (re-initialize for each game session)
    game_board = Brett(screen, screen_width, screen_height)

    player1 = Player(10, game_board.HØYDE // 2 - 50, 20, 100,
                     game_board.HVIT, game_board.skjerm,
                     game_board.HØYDE, pygame.K_w, pygame.K_s)

    player2 = Player(game_board.BREDDE - 30,
                     game_board.HØYDE // 2 - 50, 20, 100,
                     game_board.HVIT, game_board.skjerm,
                     game_board.HØYDE, pygame.K_UP, pygame.K_DOWN)

    player1_score = 0
    player2_score = 0
    bounce_count = 0

    balls = [Ball(game_board.BREDDE // 2, game_board.HØYDE // 2, game_board.HØYDE)]
    second_ball_activated = False

    def draw(win, paddles, balls_list, score_p1, score_p2, bounce_count):
        win.fill(game_board.SVART)

        draw_scores(win, game_board.BREDDE, game_board.HVIT, score_p1, score_p2)
        
        font = pygame.font.Font(None, 30)
        bounce_text = font.render(f"Bounces: {bounce_count}", True, game_board.HVIT)
        win.blit(bounce_text, (game_board.BREDDE // 2 - bounce_text.get_width() // 2, 10))
        
        for paddle in paddles:
            paddle.draw()
        
        for current_ball in balls_list:
            current_ball.draw(win)

        draw_middle_line(win, game_board)

        pygame.display.update()

    FPS = 60
    clock = pygame.time.Clock()

    running = True
    while running:
        clock.tick(FPS)

        for hendelse in pygame.event.get():
            if hendelse.type == pygame.QUIT:
                game_board.quit_game()
            if hendelse.type == pygame.KEYDOWN:
                if hendelse.key == pygame.K_ESCAPE: # New: back to start screen
                    return # Exit run_game function
            
            player1.handle_event(hendelse)
            player2.handle_event(hendelse)

        # Move players
        player1.move()
        player2.move()
        
        for current_ball in balls:
            player1_score, player2_score, bounce_count = current_ball.update(game_board, player1, player2, player1_score, player2_score, bounce_count)

        draw(game_board.skjerm, [player1, player2], balls, player1_score, player2_score, bounce_count)

        if (player1_score == 2 or player2_score == 2) and not second_ball_activated:
            balls.append(Ball(game_board.BREDDE // 2, game_board.HØYDE // 2, game_board.HØYDE))
            second_ball_activated = True
            
            

# Main program loop
if __name__ == '__main__':
    while True:
        show_start_screen(screen, screen_width, screen_height)
        run_game()