from turtle import Screen, Turtle
import time
from snake import Snake
from Food import Food
from scoreboard import Scoreboard
from boundary import Boundary

screen = Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()
boundary = Boundary()

screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")
scoreboard.update_scoreboard()
game_start = True
while game_start:
    screen.update()
    time.sleep(0.1)
    snake.move()
    if snake.check_boundry() and  snake.check_tail():
        game_start = True
    else:
        game_start = False
    if snake.head.distance(food) < 15:
        food.refresh()
        scoreboard.update_scoreboard()
        snake.one_segment()


screen.exitonclick()