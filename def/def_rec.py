"""
Створення прямокутника за допомогою цикла for
"""
from turtle import *
import random
def sq(w):
    for i in range(4):
          forward(w)
          left(90)

speed(0)
setup(800, 800)
colors = ['red', 'CadetBlue', 'CadetBlue1', 'CadetBlue2', 'CadetBlue3', 'CadetBlue4',
'DarkSeaGreen', 'DarkSeaGreen1', 'DarkSeaGreen2', 'DarkSeaGreen3', 'DarkSeaGreen4']
up()

for j in range(50):
    dist = random.randint(5, 30)
    x = random.randint(-350, 350)
    y = random.randint(-350, 350)
    goto(x, y)
    random.shuffle(colors)
    color('black', random.choice(colors))
    down()
    begin_fill()
    sq(dist)
    end_fill()
    up()
mainloop()