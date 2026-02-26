import turtle as t
import random as r

wn = t.Screen()
hasSetColour = False
w = 1500
h = 800
wn.setup(width = w, height = h)
t.speed(0)
wn.tracer(0) 

def getRandomColour():
    hexSymbols = ["0","1","3","4","5","6","7","8","9","A","B","C","D","E","F"]
    hexString = "#"
    for x in range(6):
        singleHex = r.randint(0,14)
        hexString= hexString + hexSymbols[singleHex]
    return hexString

def outOfBoundsCheck():
    t.penup()
    if (-(w/2) > t.xcor() or t.xcor() > (w/2) or -(h/2) > t.ycor() or t.ycor() > (h/2)):
        t.home()
    t.pendown()

def goCrazy():
    distance = r.randint(10,40)
    if (hasSetColour == False):
        colour = getRandomColour()
        t.fillcolor(colour)
        t.color(colour)
    t.begin_fill()
    for x in range(r.randint(3,70)):
        t.pensize(r.random())
        t.left(r.randint(0,360))
        t.forward(r.randint(-(distance),(distance)))
    t.end_fill()
    outOfBoundsCheck()
    wn.update()

def close():
    wn.bye()
  
wn.onkeypress(goCrazy,"1")
wn.onkeypress(close,"#")
wn.listen()
t.mainloop()