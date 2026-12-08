from turtle import Screen, Turtle
start_postion = [(0, 0),(-20,0),(-40,0)]
move_position = 20

class Snake:
    def __init__(self):
        self.segment = []
        self.create_segment()
        self.head = self.segment[0]

    def create_segment(self):
        for position in start_postion:
            new_segment = Turtle("square")
            new_segment.penup()
            new_segment.color("white")
            new_segment.goto(position)
            self.segment.append(new_segment)
            # print(vars(new_segment))

    def one_segment(self):
        new_segment = Turtle("square")
        new_segment.penup()
        new_segment.color("white")
        new_x = self.segment[-1].xcor()
        new_y = self.segment[-1].ycor()
        new_segment.goto(new_x, new_y)
        self.segment.append(new_segment)

    def move(self):
        for seg_numm in range(len(self.segment) - 1, 0, -1):
            new_x = self.segment[seg_numm - 1].xcor()
            new_y = self.segment[seg_numm - 1].ycor()
            self.segment[seg_numm].goto(new_x, new_y)
        self.segment[0].forward(20)

    def up(self):
        if self.segment[0].heading() != 270:
            self.segment[0].setheading(90)
    def down(self):
        if self.segment[0].heading() != 90:
            self.segment[0].setheading(270)
    def left(self):
        if self.segment[0].heading() !=  0:
            self.segment[0].setheading(180)
    def right(self):
        if self.segment[0].heading() != 180:
            self.segment[0].setheading(0)

    def check_boundry(self):
        if self.segment[0].xcor() < -300 or self.segment[0].xcor() >  300 or self.segment[0].ycor() < -300 or self.segment[0].ycor() >  300 :
             return False
        else:
            return True

    def check_tail(self):
        bit = []
        head_value = (int(self.segment[0].xcor()), int(self.segment[0].ycor()))
        for i in range(len(self.segment) - 1, 1, -1):
            bit.append((int(self.segment[i].xcor()), int(self.segment[i].ycor())))
        if head_value in bit:
            return False
        else:
            bit.clear()
            return True
