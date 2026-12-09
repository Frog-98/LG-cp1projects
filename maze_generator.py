#Lincoln Girot, Maze Generator
import random
import turtle as t

#Setup, this is the stage that creates the basic guide for creating the maze
#"1" is a wall, "0" is a path and "r" is randomly generated as eaither a path or wall
#
line1 = [1, 0, 1, 1, 1, 1, 1, 1, 1,  1]
line2 = [1,0,0,0,0,0,1,"r","r",1]
line3 = [1, 1, 1, 0,"r" ,0, 0, 0, 0, 1]
line4 = [1,0, 0, 0,"r", 0,"r","r", 0, 1]
line5 = [1, 0, 1, 1, 1, 0, "r", 0, 0, 1]
line6 = [1, 0, 1, 0, 0, 0,1, 0,"r", 1]
line7 = [1, 0, 0, 0,"r","r","r", 0,"r", 1]
line8 = [1,"r","r","r","r","r", 0, 0,"r",1]
line9 = [1,"r","r","r","r",1,0,1,"r", 1]
line10= [1, 1, 1, 1, 1, 1, 0, 1, 1, 1]

#Combines all of the lines into one block
maze = [line1, line2, line3, line4, line5, line6, line7, line8, line9, line10]

#Setup, this gets the maze ready for drawing
pen = t.Turtle()
pen.penup()
pen.speed(1000)
pen.shape("square")

#Setup/Drawing, This makes it so "r" randomly generates while also drawing the entire maze
#The code checks if the spot in the grid is a zero or a one,  if it is a 1 it places a block,
#If it is a 0, it skips over it, if it is an "r" it has a 50% to place a block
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

