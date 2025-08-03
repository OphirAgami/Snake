from turtle import Turtle
STARTING_POSTIONS = [(0,0),(-20,0),(-40,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0
class Snake:
    def __init__(self):
        self.segments = []
        self.creating_snake()
        self.head = self.segments[0]

    def creating_snake(self):
        # creating the segmants
        for position in STARTING_POSTIONS :
            self.add_segment(position)

    def add_segment(self,position):
        new_segmant = Turtle("square")
        new_segmant.color("white")
        new_segmant.penup()
        new_segmant.goto(position)
        self.segments.append(new_segmant)

    def extend(self):
        self.add_segment(self.segments[-1].position())
    def move(self):
        # binding the segmants together backward segmant first move
        for seg in range(len(self.segments) - 1, 0, -1) :
            # copy the postion of the last segmant and after move to its potions
            new_x = self.segments[seg - 1].xcor()
            new_y = self.segments[seg - 1].ycor()
            self.segments[seg].goto(new_x, new_y)
        self.segments[0].forward(20)
    #functions that control the snake
    def snake_up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)
    def snake_down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)
    def snake_left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)
    def snake_right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT)
