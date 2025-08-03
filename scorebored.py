from turtle import Turtle

class Scorebored(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.color("white")
        self.hideturtle()
        self.penup()
        self.goto(0,260)
        self.speed("fastest")
        self.update()
    def update(self):
        self.clear()
        self.write( f"score: {self.score}",align='center', font=('Arial', 24, 'normal'))
    def gameisover(self):
        self.goto(0,0)
        self.write("GAME OVER", align='center', font=('Arial', 24, 'normal'))
    def plusone(self):
        self.score+=1
        self.update()

