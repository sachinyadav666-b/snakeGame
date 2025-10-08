import turtle
import random #for generating food at random place
import time #for changing speed of the snake

delay=0.1

#for increasing speed of snake
scr=0
hscr=0

#creating a body of a snake
bodies=[]

#creating a screen
s=turtle.Screen()
s.title('Snake Game')
s.bgcolor('yellow')
s.setup(width=800,height=800) #size of a screen

#creaating a head of the snake
head=turtle.Turtle() #gives a pen for draw structure
head.speed(0)
head.shape('square')
head.color('black')
head.fillcolor('black')
head.penup()
head.goto(0,0)
head.direction='stop'
#creating a food for snake
food=turtle.Turtle()
food.speed(0)
food.shape('circle')
# food.color('black')
food.fillcolor('red')
food.penup()
food.ht() #for hiding from centre 
food.goto(150,200) #for sending at the position
food.st() #for showing food 

#creating a scoreboard
sb=turtle.Turtle()
# sb.shape('square')
sb.penup()
sb.ht()
sb.goto(-260,280)
sb.write("Score:0  || Highest Score:0") #to print the score on the screen

#creating function for Moving in all directions
def moveUp():
    if head.direction!='down':
        head.direction='up'
def moveDown():
    if head.direction!='up':
        head.direction='down'
def moveLeft():
    if head.direction!='right':
        head.direction='left'
def moveRight():
    if head.direction!='left':
        head.direction='right'
def moveStop():
    head.direction='stop'

def move():
    if head.direction=='up':
        y=head.ycor() #ycordinate fun used to give the y cordinate 
        head.sety(y+20)
    if head.direction=='left':
        x=head.xcor() #xcordinate fun used to give the x cordinate 
        head.setx(x-20)
    if head.direction=='down':
        y=head.ycor() #ycordinate fun used to give the y cordinate 
        head.sety(y-20)
    if head.direction=='right':
        x=head.xcor() #ycordinate fun used to give the y cordinate 
        head.setx(x+20)
    
#event handling
s.listen() 
s.onkey(moveUp,'Up')
s.onkey(moveDown,'Down')
s.onkey(moveLeft,'Left')
s.onkey(moveRight,'Right')
s.onkey(moveStop,'space')

#mainloop
while True:
    s.update() #to update the screen
    #check collision with border of screen
    if head.xcor()>390:
        head.setx(-390)
    if head.xcor()<-390:
        head.setx(390)
    if head.ycor()>390:
        head.sety(-390)
    if head.ycor()<-390:
        head.sety(390)
    
    #check collision with food
    if head.distance(food)<20:
        x=random.randint(-290,290)
        y=random.randint(-290,290)
        food.goto(x,y)
        #increase the body of snake
        body=turtle.Turtle()
        body.speed(0)
        body.penup()
        body.shape('square')
        body.color('black')
        body.fillcolor('green')
        bodies.append(body) #append the new body in list

        scr=scr+100 #increase the score
        delay=delay-0.001 #increase the speed

        if scr>hscr:
            hscr=scr
        sb.clear()
        sb.write('score:{}  ||  highestscore:{}'.format(scr,hscr))

    #move snake bodies
    for i in range(len(bodies)-1,0,-1):
        x=bodies[i-1].xcor()
        y=bodies[i-1].ycor()
        bodies[i].goto(x,y)
    if len(bodies)>0:
        x=head.xcor()
        y=head.ycor()
        bodies[0].goto(x,y)
    move()

    #check collision with snake body
    for body in bodies:
        if body.distance(head)<20:
            time.sleep(1)
            head.goto(0,0)
            head.direction='stop'
            
            #hidebodies
            for body in bodies:
                body.ht()
            bodies.clear()
            scr=0
            delay=0.1
            sb.clear()
            sb.write('score:{}  ||  highestScore:{}'.format(scr,hscr))
    time.sleep(delay)
s.mainloop()
