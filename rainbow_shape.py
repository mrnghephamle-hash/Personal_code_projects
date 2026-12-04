import turtle
import random

# Fullscreen the canvas
screen = turtle.Screen()
screen.setup(1.0, 1.0)

def d_h(n):
    hexadecimal = ''
    if n == 0:
        hexadecimal = "00"
    while n > 0:
        remainder = n % 16
        if remainder > 9:
            remainder = chr(55 + remainder)
        n //= 16
        hexadecimal = str(remainder) + hexadecimal
  
    return hexadecimal

# Begin!
t = turtle.Turtle()
t.penup()
t.goto(0, -200)
t.pendown()
n = 40
a = 100
for i in range(n):
    r = random.randint(16, 255)
    g = random.randint(16, 255)
    b = random.randint(16, 255)
    t.color('#'+d_h(r)+d_h(g)+d_h(b))
    t.forward((100-i*100/n)/(a**0.2))
    t.left(360/a)
    print('#'+d_h(r)+d_h(g)+d_h(b))
screen.mainloop()