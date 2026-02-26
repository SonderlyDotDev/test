import turtle as t
import random as r

hasSetColour = False
w = 400
h = 200
t.speed(0)

def setRandomPenColor():
    t.pencolor(r.random(), r.random(), r.random())

def outOfBoundsCheck():
    t.penup()
    if (-(w/2) > t.xcor() or t.xcor() > (w/2) or -(h/2) > t.ycor() or t.ycor() > (h/2)):
        t.home()
    t.pendown()

def goCrazy():
    distance = r.randint(10,40)
    if (hasSetColour == False):
        # colour = getRandomColour()
        # t.fillcolor(colour)
        setRandomPenColor()
    # t.begin_fill()
    t.pensize(r.randrange(1,6))
    for x in range(r.randint(3,70)):
        t.left(r.randint(0,360))
        t.forward(r.randint(-(distance),(distance)))
    # t.end_fill()
    outOfBoundsCheck()

userInput = "5"
print("Input the number of ")
print("shapes you want ")
print("to draw: ")
while userInput != "0":
    userInput = input()
    for i in range(0, int(userInput)):  
        goCrazy()

# t.mainloop()
