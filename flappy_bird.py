import tkinter as tk
import random

# =========================
# BIRD CLASS
# =========================

class Bird:
    def __init__(self, canvas):
        self.canvas = canvas
        self.x = 100
        self.y = 300
        self.radius = 20
        self.velocity = 0
        self.gravity = 0.5
        self.jump_strength = -9

        self.body = canvas.create_oval(
            self.x - self.radius, self.y - self.radius,
            self.x + self.radius, self.y + self.radius,
            fill="yellow", outline="black"
        )

        self.eye = canvas.create_oval(
            self.x + 5, self.y - 8,
            self.x + 12, self.y - 1,
            fill="black"
        )

        self.beak = canvas.create_polygon(
            self.x + 18, self.y,
            self.x + 30, self.y + 5,
            self.x + 18, self.y + 10,
            fill="orange"
        )

    def jump(self):
        self.velocity = self.jump_strength

    def update(self):
        self.velocity += self.gravity
        self.y += self.velocity

        self.canvas.coords(
            self.body,
            self.x - self.radius, self.y - self.radius,
            self.x + self.radius, self.y + self.radius
        )

        self.canvas.coords(
            self.eye,
            self.x + 5, self.y - 8,
            self.x + 12, self.y - 1
        )

        self.canvas.coords(
            self.beak,
            self.x + 18, self.y,
            self.x + 30, self.y + 5,
            self.x + 18, self.y + 10
        )

    def get_bounds(self):
        return (
            self.x - self.radius,
            self.y - self.radius,
            self.x + self.radius,
            self.y + self.radius
        )


# =========================
# PIPE CLASS
# =========================

class Pipe:
    def __init__(self, canvas, width, height, ground_height):
        self.canvas = canvas
        self.width = width
        self.height = height
        self.ground_height = ground_height

        self.x = width
        self.pipe_width = 70
        self.gap = 180
        self.gap_y = random.randint(220, 450)
        self.speed = 3
        self.passed = False

        top_height = self.gap_y - self.gap // 2
        bottom_y = self.gap_y + self.gap // 2

        self.top_pipe = canvas.create_rectangle(
            self.x, 0,
            self.x + self.pipe_width, top_height,
            fill="green", outline="darkgreen"
        )

        self.bottom_pipe = canvas.create_rectangle(
            self.x, bottom_y,
            self.x + self.pipe_width, height - ground_height,
            fill="green", outline="darkgreen"
        )

    def update(self):
        self.x -= self.speed

        top_height = self.gap_y - self.gap // 2
        bottom_y = self.gap_y + self.gap // 2

        self.canvas.coords(
            self.top_pipe,
            self.x, 0,
            self.x + self.pipe_width, top_height
        )

        self.canvas.coords(
            self.bottom_pipe,
            self.x, bottom_y,
            self.x + self.pipe_width, self.height - self.ground_height
        )

    def get_bounds(self):
        top_height = self.gap_y - self.gap // 2
        bottom_y = self.gap_y + self.gap // 2

        return [
            (self.x, 0, self.x + self.pipe_width, top_height),
            (self.x, bottom_y, self.x + self.pipe_width,
             self.height - self.ground_height)
        ]

    def is_off_screen(self):
        return self.x + self.pipe_width < 0

    def remove(self):
        self.canvas.delete(self.top_pipe)
        self.canvas.delete(self.bottom_pipe)


# =========================
# GAME CLASS
# =========================

class Game:
    WIDTH = 500
    HEIGHT = 700
    GROUND_HEIGHT = 80

    def __init__(self, root):
        self.root = root
        self.root.title("Flappy Bird - OOP Tkinter")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            root,
            width=self.WIDTH,
            height=self.HEIGHT,
            bg="skyblue"
        )
        self.canvas.pack()

        self.score = 0
        self.started = False
        self.game_over = False
        self.pipes = []
        self.spawn_counter = 0

        self.ground = self.canvas.create_rectangle(
            0, self.HEIGHT - self.GROUND_HEIGHT,
            self.WIDTH, self.HEIGHT,
            fill="green", outline="green"
        )

        self.score_text = self.canvas.create_text(
            20, 30,
            text="Score: 0",
            anchor="nw",
            font=("Arial", 25, "bold"),
            fill="white"
        )

        self.message = self.canvas.create_text(
            self.WIDTH // 2, self.HEIGHT // 2,
            text="Press SPACE or Click to Start",
            font=("Arial", 18, "bold"),
            fill="white"
        )

        self.bird = Bird(self.canvas)

        self.root.bind("<space>", self.handle_space)
        self.root.bind("<Button-1>", self.handle_click)

        self.update_game()

    def handle_space(self, event):
        if self.game_over:
            self.reset_game()

        self.started = True
        self.canvas.itemconfig(self.message, text="")
        self.bird.jump()

    def handle_click(self, event):
        if self.game_over:
            self.reset_game()

        self.started = True
        self.canvas.itemconfig(self.message, text="")
        self.bird.jump()

    def reset_game(self):
        for pipe in self.pipes:
            pipe.remove()

        self.pipes.clear()
        self.canvas.delete(self.bird.body)
        self.canvas.delete(self.bird.eye)
        self.canvas.delete(self.bird.beak)

        self.bird = Bird(self.canvas)
        self.score = 0
        self.started = False
        self.game_over = False
        self.spawn_counter = 0

        self.canvas.itemconfig(self.score_text, text="Score: 0")
        self.canvas.itemconfig(
            self.message,
            text="Press SPACE or Click to Start"
        )

    def create_pipe(self):
        pipe = Pipe(
            self.canvas,
            self.WIDTH,
            self.HEIGHT,
            self.GROUND_HEIGHT
        )
        self.pipes.append(pipe)

    def check_collision(self):
        bx1, by1, bx2, by2 = self.bird.get_bounds()

        # Check ground and ceiling
        if by2 >= self.HEIGHT - self.GROUND_HEIGHT or by1 <= 0:
            return True

        # Check pipes
        for pipe in self.pipes:
            for px1, py1, px2, py2 in pipe.get_bounds():
                if bx2 > px1 and bx1 < px2 and by2 > py1 and by1 < py2:
                    return True

        return False

    def update_game(self):
        if self.started and not self.game_over:
            self.bird.update()

            self.spawn_counter += 1

            if self.spawn_counter >= 100:
                self.create_pipe()
                self.spawn_counter = 0

            for pipe in self.pipes:
                pipe.update()

                if not pipe.passed and pipe.x + pipe.pipe_width < self.bird.x:
                    pipe.passed = True
                    self.score += 1
                    self.canvas.itemconfig(
                        self.score_text,
                        text=f"Score: {self.score}"
                    )

            # Remove pipes after they leave the screen
            remaining_pipes = []

            for pipe in self.pipes:
                if pipe.is_off_screen():
                    pipe.remove()
                else:
                    remaining_pipes.append(pipe)

            self.pipes = remaining_pipes

            if self.check_collision():
                self.game_over = True
                self.canvas.itemconfig(
                    self.message,
                    text="GAME OVER\nPress SPACE to Restart"
                )

        self.root.after(30, self.update_game)


# =========================
# MAIN PROGRAM
# =========================

if __name__ == "__main__":
    root = tk.Tk()
    game = Game(root)
    root.mainloop()