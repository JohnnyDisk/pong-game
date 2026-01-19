import pygame
import random

class Ball:
    BALL_SIZE = 10
    BALL_SPEED = 5 

    def __init__(self, x, y):
        self.x = self.original_x = x
        self.y = self.original_y = y
        self.width = self.BALL_SIZE
        self.height = self.BALL_SIZE
        self.reset_velocity() 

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
        if player_y_vel_current != 0:
            self.y_vel = player_y_vel_current 
        else:
            self.y_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        
    def reset_velocity(self):
        # Ensure it starts diagonally
        self.x_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])
        self.y_vel = random.choice([-self.BALL_SPEED, self.BALL_SPEED])

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.reset_velocity()