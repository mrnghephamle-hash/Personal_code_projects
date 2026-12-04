import turtle
screen = turtle.Screen()
screen.setup(1.0, 1.0)
t = turtle.Turtle()

#base converter and generator
def branching(b, n, l):
  c = []
  while n > 0:
    r = n % b
    c.append(r)
    n //= b
  for _ in range(l-len(c)): #adding the front 0s
    c.append(0)
  c=c[::-1] #reverse for counting
  return c

branches = 2
angle = 60
layers = 4
for i in range(branches**layers): #integer generator
  t.penup()
  t.goto(0,-100)
  t.pencolor("brown")
  t.seth(90)
  t.width(10)
  t.pendown()
  bl = 80
  t.fd(bl)
  bw=10
  
  c = branching(branches, i, layers)
  print(c)

  for j in range(layers):
    t.rt(angle*(branches-1)/2-angle*c[j]) #branch turning formula
    bw/=branches
    t.width(bw)
    bl/=1.25
    t.fd(bl)
screen.mainloop()