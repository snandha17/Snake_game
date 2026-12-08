from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.scoreboard = Turtle()
        self.scoreboard.speed(0)
        self.scoreboard.color("white")
        self.scoreboard.penup()
        self.scoreboard.hideturtle()
        self.scoreboard.goto(0, 320)  # 0 centers it horizontally; 260 places it near the top

# Function to draw/refresh the score
    def update_scoreboard(self):
        self.scoreboard.clear()
        self.scoreboard.write(
        f"Score: {self.score}",
        align="center",
        font=("Times New Roman", 20, "bold")
    )

        self.score += 1



