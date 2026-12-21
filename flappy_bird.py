
import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 400
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - OOP Game")

clock = pygame.time.Clock()

# Colors
BLUE = (135, 206, 235)
GREEN = (0, 200, 0)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

font = pygame.font.SysFont("Arial", 28)
big_font = pygame.font.SysFont("Arial", 40)


# =========================
# BIRD CLASS
# =========================
class Bird:

    def __init__(self):
        self.x = 80
        self.y = 300
        self.radius = 15
        self.velocity = 0
        self.gravity = 0.4
        self.jump_strength = -7

    def move(self):
        self.velocity += self.gravity
        self.y += self.velocity

    def jump(self):
        self.velocity = self.jump_strength

    def draw(self):
        pygame.draw.circle(
            screen,
            YELLOW,
            (self.x, int(self.y)),
            self.radius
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
        self.gap = 190
        self.top_height = random.randint(100, 280)
        self.speed = 3
        self.passed = False

    def move(self):
        self.x -= self.speed

    def draw(self):

        # Top pipe
        pygame.draw.rect(
            screen,
            GREEN,
            (self.x, 0, self.width, self.top_height)
        )

        # Bottom pipe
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

        # Three game states
        self.state = "START"

    def start_game(self):

        self.bird = Bird()
        self.bird.jump()

        self.pipes = [Pipe()]
        self.score = 0

        self.state = "PLAYING"

    def handle_events(self):

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:

                # Start game
                if self.state == "START":

                    if event.key == pygame.K_SPACE:
                        self.start_game()

                # Playing
                elif self.state == "PLAYING":

                    if event.key == pygame.K_SPACE:
                        self.bird.jump()

                # Game over
                elif self.state == "GAME_OVER":

                    if event.key == pygame.K_r:
                        self.state = "START"

    def update(self):

        if self.state != "PLAYING":
            return

        # Move bird
        self.bird.move()

        # Move pipes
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
                self.state = "GAME_OVER"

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

        # Ground collision
        if self.bird.y + self.bird.radius >= HEIGHT:
            self.state = "GAME_OVER"

        # Ceiling collision
        if self.bird.y - self.bird.radius <= 0:
            self.state = "GAME_OVER"

    def draw_text(self, text, font, color, y):

        image = font.render(text, True, color)

        rect = image.get_rect(
            center=(WIDTH // 2, y)
        )

        screen.blit(image, rect)

    def draw(self):

        # Background
        screen.fill(BLUE)

        # Bird
        self.bird.draw()

        # Pipes
        for pipe in self.pipes:
            pipe.draw()

        # Start screen
        if self.state == "START":

            self.draw_text(
                "FLAPPY BIRD",
                big_font,
                BLACK,
                180
            )

            self.draw_text(
                "Press SPACE to Start",
                font,
                WHITE,
                350
            )

            self.draw_text(
                "Press SPACE to Fly",
                font,
                BLACK,
                400
            )

        # Playing screen
        elif self.state == "PLAYING":

            score_text = font.render(
                "Score: " + str(self.score),
                True,
                BLACK
            )

            screen.blit(score_text, (10, 10))

        # Game over screen
        elif self.state == "GAME_OVER":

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

        pygame.display.update()

    def run(self):

        running = True

        while running:

            self.handle_events()

            self.update()

            self.draw()

            clock.tick(60)


# =========================
# MAIN PROGRAM
# =========================
game = Game()
game.run()
