from turtle import Turtle,Screen

from apple import Apple
from scorebored import Scorebored
from snake import Snake
import time


# setup screen prefernces
screen = Screen()
screen.setup(width=600,height=600)
screen.bgcolor("black")
screen.title("Snake")
screen.tracer(0)

# call a Snake
snake = Snake()
apple = Apple()
scorebored = Scorebored()

# control the snake buttons
screen.listen()
screen.onkey(snake.snake_up, "Up")
screen.onkey(snake.snake_down, "Down")
screen.onkey(snake.snake_left, "Left")
screen.onkey(snake.snake_right, "Right")

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    #detect collition with food
    if snake.head.distance(apple) < 15:
        apple.refrash()
        snake.extend()
        scorebored.plusone()
    # wall collistion
    if snake.head.xcor() > 280 or snake.head.xcor() < -280 or snake.head.ycor() > 280 or snake.head.ycor() < -280:
        game_is_on = False
        scorebored.gameisover()
    #tail collistion
    for segmant in snake.segments:
        if segmant == snake.head:
            pass
        elif(snake.head.distance(segmant)<10):
            game_is_on = False
            scorebored.gameisover()


screen.exitonclick()
