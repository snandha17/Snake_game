from turtle import Screen, Turtle

class Boundary(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.width(15)
        self.penup()
        self.color("white")
        self.forward(310)
        self.left(90)
        self.forward(310)
        self.pendown()
        self.left(90)
        self.forward(620)
        self.left(90)
        self.forward(620)
        self.left(90)
        self.forward(620)
        self.left(90)
        self.forward(620)





