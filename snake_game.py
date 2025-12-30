import pygame
import random

WIDTH, HEIGHT = 600, 600
BLOCK = 20

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Hand Gesture Snake Game")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 35)

        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = "RIGHT"
        self.food = self.spawn_food()
        self.score = 0

    def spawn_food(self):
        return (
            random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK)
        )

    def move_snake(self):
        x, y = self.snake[0]

        if self.direction == "UP":
            y -= BLOCK
        elif self.direction == "DOWN":
            y += BLOCK
        elif self.direction == "LEFT":
            x -= BLOCK
        elif self.direction == "RIGHT":
            x += BLOCK

        new_head = (x, y)
        self.snake.insert(0, new_head)

        if new_head == self.food:
            self.score += 1
            self.food = self.spawn_food()
        else:
            self.snake.pop()

        return new_head

    def draw(self):
        self.screen.fill((0, 0, 0))
        for block in self.snake:
            pygame.draw.rect(self.screen, (0, 255, 0), (*block, BLOCK, BLOCK))
        pygame.draw.rect(self.screen, (255, 0, 0), (*self.food, BLOCK, BLOCK))

        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))

        pygame.display.update()

    def check_collision(self, head):
        x, y = head
        if (
            x < 0 or x >= WIDTH or
            y < 0 or y >= HEIGHT or
            head in self.snake[1:]
        ):
            return True
        return False
