from turtle import *

def snow(size):
    for _ in range(6):
        forward(size*2/3)

        for angle in (-45, 45):
            left(angle)
            forward(size/3)
            backward(size/3)
            right(angle)
        forward(size/3)
        backward(size)
        left(60)


setup(600, 600)
speed('slow')
bgcolor('blue')
color('white')
snow(100)
hideturtle()
mainloop()
