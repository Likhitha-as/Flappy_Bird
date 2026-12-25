
# =========================
# IMPORTS
# =========================

import pygame
import random

pygame.init()


# =========================
# GAME SETTINGS
# =========================

WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird")

clock = pygame.time.Clock()

BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
YELLOW = (255, 220, 0)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
ORANGE = (255, 120, 0)

font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 40)


# =========================
# BIRD CLASS
# =========================

class Bird:

    def __init__(self):

        self.x = 80
        self.y = 300
        self.radius = 18

        self.velocity = 0
        self.gravity = 0.5
        self.jump_strength = -8

    def move(self):

        self.velocity += self.gravity
        self.y += self.velocity

    def jump(self):

        self.velocity = self.jump_strength

    def draw(self):

        # Bird Body
        pygame.draw.circle(
            screen,
            YELLOW,
            (self.x, int(self.y)),
            self.radius
        )

        # Bird Eye
        pygame.draw.circle(
            screen,
            WHITE,
            (self.x + 6, int(self.y) - 6),
            7
        )

        # Black Pupil
        pygame.draw.circle(
            screen,
            BLACK,
            (self.x + 8, int(self.y) - 6),
            3
        )

        # Orange Beak
        pygame.draw.polygon(
            screen,
            ORANGE,
            [
                (self.x + 15, int(self.y)),
                (self.x + 28, int(self.y) + 4),
                (self.x + 15, int(self.y) + 8)
            ]
        )

    def get_rect(self):

        return pygame.Rect(
            self.x - self.radius,
            int(self.y) - self.radius,
            self.radius * 2,
            self.radius * 2
        )


# =========================
# PIPE CLASS
# =========================

class Pipe:

    def __init__(self):

        self.x = WIDTH
        self.width = 60
        self.gap = 170

        self.top_height = random.randint(100, 330)

        self.speed = 3
        self.passed = False

    def move(self):

        self.x -= self.speed

    def draw(self):

        # Top Pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (self.x, 0, self.width, self.top_height)
        )

        # Bottom Pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (
                self.x,
                self.top_height + self.gap,
                self.width,
                HEIGHT - self.top_height - self.gap
            )
        )

    def collide(self, bird):

        bird_rect = bird.get_rect()

        top_pipe = pygame.Rect(
            self.x,
            0,
            self.width,
            self.top_height
        )

        bottom_pipe = pygame.Rect(
            self.x,
            self.top_height + self.gap,
            self.width,
            HEIGHT - self.top_height - self.gap
        )

        return (
            bird_rect.colliderect(top_pipe)
            or bird_rect.colliderect(bottom_pipe)
        )


# =========================
# GAME CLASS
# =========================

class Game:

    def __init__(self):

        self.bird = Bird()
        self.pipes = []

        self.score = 0
        self.state = "START"

    def start_game(self):

        self.bird = Bird()
        self.bird.jump()

        self.pipes = [Pipe()]

        self.score = 0
        self.state = "PLAYING"

    def update(self):

        if self.state != "PLAYING":
            return

        # Bird Movement
        self.bird.move()

        # Pipe Movement
        for pipe in self.pipes:

            pipe.move()

            # Score
            if (
                not pipe.passed
                and pipe.x + pipe.width < self.bird.x
            ):

                self.score += 1
                pipe.passed = True

            # Collision
            if pipe.collide(self.bird):

                self.state = "GAME OVER"

        # Remove old pipes
        self.pipes = [
            pipe for pipe in self.pipes
            if pipe.x + pipe.width > 0
        ]

        # Create new pipes
        if (
            len(self.pipes) == 0
            or self.pipes[-1].x < WIDTH - 220
        ):

            self.pipes.append(Pipe())

        # Ground Collision
        if self.bird.y + self.bird.radius >= HEIGHT:

            self.state = "GAME OVER"

        # Top Collision
        if self.bird.y - self.bird.radius <= 0:

            self.state = "GAME OVER"

    def draw_text(self, text, text_font, color, y):

        image = text_font.render(
            text,
            True,
            color
        )

        rect = image.get_rect(
            center=(WIDTH // 2, y)
        )

        screen.blit(image, rect)

    def draw(self):

        screen.fill(BLUE)

        # Draw Bird
        self.bird.draw()

        # Draw Pipes
        for pipe in self.pipes:

            pipe.draw()

        # Start Screen
        if self.state == "START":

            self.draw_text(
                "FLAPPY BIRD",
                big_font,
                BLACK,
                200
            )

            self.draw_text(
                "Press SPACE to Start",
                font,
                WHITE,
                350
            )

        # Playing Screen
        elif self.state == "PLAYING":

            score_text = font.render(
                "Score: " + str(self.score),
                True,
                BLACK
            )

            screen.blit(score_text, (10, 10))

        # Game Over Screen
        elif self.state == "GAME OVER":

            self.draw_text(
                "GAME OVER",
                big_font,
                BLACK,
                250
            )

            self.draw_text(
                "Score: " + str(self.score),
                font,
                WHITE,
                310
            )

            self.draw_text(
                "Press R to Restart",
                font,
                BLACK,
                370
            )


# =========================
# CREATE GAME OBJECT
# =========================

game = Game()


# =========================
# MAIN GAME LOOP
# =========================

running = True

while running:

    # Keyboard Events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        if event.type == pygame.KEYDOWN:

            # Start Game
            if game.state == "START":

                if event.key == pygame.K_SPACE:

                    game.start_game()

            # Bird Jump
            elif game.state == "PLAYING":

                if event.key == pygame.K_SPACE:

                    game.bird.jump()

            # Restart
            elif game.state == "GAME OVER":

                if event.key == pygame.K_r:

                    game.start_game()

    # Update Game
    game.update()

    # Draw Game
    game.draw()

    pygame.display.update()

    clock.tick(30)


# =========================
# QUIT GAME
# =========================

pygame.quit()

