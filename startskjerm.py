import pygame
import random
from ball import Ball

def show_start_screen(screen, screen_width, screen_height):
    pygame.display.set_caption("Pong Game")

    white = (255, 255, 255)
    black = (0, 0, 0)
    
    font_large = pygame.font.SysFont('Arial', 74)
    font_medium = pygame.font.SysFont('Arial', 30)

    title_text = font_large.render("PONG", True, white)
    start_button_text = font_medium.render("Start Game", True, black)

    # Button properties
    button_width = 200
    button_height = 70
    button_x = (screen_width // 2) - (button_width // 2)
    button_y = (screen_height // 2) + 50
    start_button_rect = pygame.Rect(button_x, button_y, button_width, button_height)

    START_SCREEN_BALL_SPEED = 0.5

    
    balls = []
    for _ in range(5):
        
        start_x = random.randint(Ball.BALL_SIZE, screen_width - Ball.BALL_SIZE)
        start_y = random.randint(Ball.BALL_SIZE, screen_height - Ball.BALL_SIZE)
        ball = Ball(start_x, start_y, screen_height)
        ball.x_vel = random.choice([-START_SCREEN_BALL_SPEED, START_SCREEN_BALL_SPEED])
        ball.y_vel = random.choice([-START_SCREEN_BALL_SPEED, START_SCREEN_BALL_SPEED])
        balls.append(ball)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if start_button_rect.collidepoint(event.pos):
                    running = False # Exit start screen loop

        
        for ball in balls:
            ball.move()

            if ball.y + ball.height >= screen_height or ball.y <= 0:
                ball.y_vel *= -1
            if ball.x + ball.width >= screen_width or ball.x <= 0:
                ball.x_vel *= -1

            # Ball-button collision
            if ball.get_rect().colliderect(start_button_rect):
                if ball.x < start_button_rect.x or ball.x + ball.width > start_button_rect.x + start_button_rect.width:
                    ball.x_vel *= -1
                if ball.y < start_button_rect.y or ball.y + ball.height > start_button_rect.y + start_button_rect.height:
                    ball.y_vel *= -1
            
            current_speed = (ball.x_vel**2 + ball.y_vel**2)**0.5
            if current_speed != 0 and current_speed != START_SCREEN_BALL_SPEED:
                scale_factor = START_SCREEN_BALL_SPEED / current_speed
                ball.x_vel *= scale_factor
                ball.y_vel *= scale_factor

        screen.fill(black)
        screen.blit(title_text, (screen_width // 2 - title_text.get_width() // 2, screen_height // 4))

        # Draw button
        pygame.draw.rect(screen, white, start_button_rect)
        screen.blit(start_button_text, (start_button_rect.x + (button_width - start_button_text.get_width()) // 2,
                                        start_button_rect.y + (button_height - start_button_text.get_height()) // 2))

        for ball in balls:
            ball.draw(screen)

        pygame.display.flip()