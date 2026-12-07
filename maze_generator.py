#Lincoln Girot, Maze Generator
import random
import turtle as t

random_choice = random.randint(0, 1)
r = random_choice

line1 = [1, 0, 1, 1, 1, 1, 1, 1, 1,  1]
line2 = [1,0,0,0,0,0,"r","r","r",1]
line3 = [1, 1, 1, 0,"r" ,0, 0, 0, 0, 1]
line4 = [1,0, 0, 0,"r", 0,"r","r", 0, 1]
line5 = [1, 0, 1, 1, 1, 0, "r", 0, 0, 1]
line6 = [1, 0, 1, 0, "r", 0,1, 0,"r", 1]
line7 = [1, 0, 0, 0,"r","r","r", 0,"r", 1]
line8 = [1,"r","r","r","r","r", 0, 0,"r",1]
line9 = [1,"r","r","r","r",1,0,1,"r", 1]
line10= [1, 1, 1, 1, 1, 1, 0, 1, 1, 1]

maze = [line1, line2, line3, line4, line5, line6, line7, line8, line9, line10]

pen = t.Turtle()
pen.penup()
pen.speed(100)
pen.shape("square")

for row, line in enumerate(maze):
    for col, tile in enumerate(line):
        if tile == "r":
            tile = random.randint(0,1)
        if tile == 1:
            x = -100 + (col * 20)
            y = 100 - (row * 20)
            pen.goto(x, y)
            pen.stamp()
t.done()