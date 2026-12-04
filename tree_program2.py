import turtle
screen = turtle.Screen()
screen.setup(1.0, 1.0)
t = turtle.Turtle()

# Recursive branching function
def re_branch(layer, branches, angle):
    if layer != 0:
        branch_angle = angle*(branches-1)
        length = branch_length/(layers-layer+1)
        t.rt(branch_angle/2)
        for branch in range(branches):
            t.fd(length)
            re_branch(layer-1, branches, angle)
            t.bk(length)
            t.lt(branch_angle/(branches-1))
        t.rt(branch_angle/2+branch_angle/(branches-1))
    else:
        return None
    
# Drawing Setup
t.penup()
t.goto(0,-100)
t.pencolor("brown")
t.seth(90)
t.width(10)
t.pendown()

# Initial variables
branches = 3
angle = 60
layers = 3
branch_length = 80

t.fd(branch_length)
re_branch(layers, branches, angle)

screen.mainloop()