import pygame
import random

class Ball:
    BALL_SIZE = 10
    BALL_SPEED = 5 

    def __init__(self, x, y, game_board_height):
        self.x = self.original_x = x
        self.y = self.original_y = y
        self.width = self.BALL_SIZE
        self.height = self.BALL_SIZE
        # Initial random velocity for the very first ball
        self.x_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        self.y_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])

    def draw(self, win):
        pygame.draw.rect(win, (255, 255, 255), (int(self.x), int(self.y), self.width, self.height))

    def move(self):
        self.x += self.x_vel
        self.y += self.y_vel

    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def bounce_y(self):
        self.y_vel *= -1

    def bounce_x(self, player_y_vel_current):
        self.x_vel *= -1
        # Add a component of the player's y_vel to the ball's y_vel
        self.y_vel += player_y_vel_current * 0.5 # Adjust multiplier as needed
        
        # Cap the y_vel to prevent it from becoming too extreme
        max_y_vel = self.BALL_SPEED * 1.5 # Example max, adjust as needed
        if abs(self.y_vel) > max_y_vel:
            self.y_vel = max_y_vel if self.y_vel > 0 else -max_y_vel

        # Ensure some vertical movement if no paddle Y-vel and ball Y-vel is zero (or very close)
        if player_y_vel_current == 0 and abs(self.y_vel) < 1: # Added abs(self.y_vel) < 1 for robustness
            self.y_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        
    def reset_velocity(self, game_board_height, receiving_player_centery=None):
        self.x_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        
        if receiving_player_centery is None: # For initial spawn
            self.y_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        else:
            # Determine initial y_vel based on receiving_player_centery
            if receiving_player_centery < game_board_height // 2: # Receiving player is in top half
                self.y_vel = -self.BALL_SPEED # Move upwards (towards receiving player's half)
            else: # Receiving player is in bottom half
                self.y_vel = self.BALL_SPEED # Move downwards (towards receiving player's half)

    def reset(self, game_board_height, receiving_player_centery):
        self.x = self.original_x
        self.y = self.original_y
        self.reset_velocity(game_board_height, receiving_player_centery)

    def update(self, game_board, player1, player2, player1_score, player2_score, bounce_count):
        self.move()

        if self.y + self.height >= game_board.HØYDE or self.y <= 0:
            self.bounce_y()

        if self.x < 0: # Player 2 scores, Player 1 receives
            player2_score += 1
            self.reset(game_board.HØYDE, player1.rect.centery)
            bounce_count = 0  # Reset bounce count on score
        elif self.x > game_board.BREDDE: # Player 1 scores, Player 2 receives
            player1_score += 1
            self.reset(game_board.HØYDE, player2.rect.centery)
            bounce_count = 0  # Reset bounce count on score

        # Collision with paddles
        if self.get_rect().colliderect(player1.rect):
            self.bounce_x(player1.y_vel_current)
            bounce_count += 1
        elif self.get_rect().colliderect(player2.rect):
            self.bounce_x(player2.y_vel_current)
            bounce_count += 1
        
        return player1_score, player2_score, bounce_count