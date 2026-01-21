import pygame

class Player:
    def __init__(self, x, y, width, height, color, screen, board_height, up_key, down_key):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = color
        self.speed = 5
        self.screen = screen
        self.board_height = board_height
        self.moving_up = False
        self.moving_down = False
        self.up_key = up_key
        self.down_key = down_key
        self.y_vel_current = 0


    def draw(self):
        pygame.draw.rect(self.screen, self.color, self.rect)

    def move(self):
        self.y_vel_current = 0
        if self.moving_up:
            self.rect.y -= self.speed
            self.y_vel_current = -self.speed
        if self.moving_down:
            self.rect.y += self.speed
            self.y_vel_current = self.speed

        # Keep paddle on screen
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > self.board_height: 
            self.rect.bottom = self.board_height

    def set_moving_up(self, value):
        self.moving_up = value

    def set_moving_down(self, value):
        self.moving_down = value

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == self.up_key:
                self.set_moving_up(True)
            elif event.key == self.down_key:
                self.set_moving_down(True)
        elif event.type == pygame.KEYUP:
            if event.key == self.up_key:
                self.set_moving_up(False)
            elif event.key == self.down_key:
                self.set_moving_down(False)
