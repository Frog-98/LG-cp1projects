#Lincoln Girot, Maze Generator
import random
import turtle

random_choice = random.randint(0, 1)
r = random_choice

line1 = [1, 0, 1, 1, 1, 1, 1, 1, 1, 1]
line2 = [1, 0, 0, 0, r, r, r ,r ,r ,1]
line3 = [1, 1, 1, 0, r, 0, 0, 0, 0, 1]
line4 = [1, 0, 0, 0, r, 0, r, r, 0, 1]
line5 = [1, 0, 1, 1, 1, 0, r, 0, 0, 1]
line6 = [1, 0, 1, 0, 0, 0, r, 0, r, 1]
line7 = [1, 0, 0, 0, r, r, r, 0, r, 1]
line8 = [1, r, r, r, r, r, 0, 0, r, 1]
line9 = [1, r, r, r, r, r, 0, 1, r, 1]
line10= [1, 1, 1, 1, 1, 1, 0, 1, 1, 1]

