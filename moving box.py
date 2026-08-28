from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
color=[0.0,0.0,0.0] #dark
direction=0
length=10
# Building a House in Rainfall 
def draw_line(x1,x2,y1,y2,w):
    glLineWidth(w)
    glBegin(GL_LINES)
    glVertex2f(x1,y1)
    glVertex2f(x2,y2)
    glEnd()

def drawShapes():
    glBegin(GL_QUADS)
    glColor3f(color[0],color[1],color[2])
    glVertex2d(0,500)
    glVertex2d(500,500)
    glVertex2d(500,300)
    glVertex2d(0,300)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(0.7,0.5,0.1)
    glVertex2d(0,0)
    glVertex2d(0,300)
    glVertex2d(500,300)
    glVertex2d(500,0)
    glEnd()
def draw_square(x1,x2,x3,x4,y1,y2,y3,y4,a,b,c):
    glBegin(GL_QUADS)
    glColor3f(a,b,c)
    glVertex2d(x1,y1)
    glVertex2d(x2,y2)
    glVertex2d(x3,y3)
    glVertex2d(x4,y4)
    glEnd()
def draw_triangle(x1,x2,x3,y1,y2,y3,a,b,c):
    glBegin(GL_TRIANGLES)
    glColor3f(a,b,c)
    glVertex2d(x1,y1)
    glVertex2d(x2,y2)
    glVertex2d(x3,y3)
    glEnd()
def bush():
    x1=0
    x2=100
    x3=50
    a=0.4
    b=0.8
    c=0.2
    for i in range(5):
        y1=y2=250
        y3=290
        draw_triangle(x1,x2,x3,y1,y2,y3,a,b,c)
        x1+=100
        x2+=100
        x3+=100
def animate():
    draw_rain(50,10)
    glutPostRedisplay()
def draw_rain(col_num, drops_per_col):
    x1=0
    global direction
    global length
    space=500//col_num
    for m in range(col_num):
        for n in range(drops_per_col):
            y1=random.randint(0,500)
            y2=y1+length
            if x1+direction>x1-length and x1+direction< x1+length:
              x2=x1+direction
            draw_line(x1,x2,y1,y2,1)
        x1+=space
def change_angle(key,x,y):
    global direction
    if key==GLUT_KEY_RIGHT:
        direction+=1
    if key==GLUT_KEY_LEFT:
        direction-=1

def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0) #determines co-ord system
   
def showScreen():
    glClear(GL_COLOR_BUFFER_BIT)
    iterate()
    #call the draw methods here
    drawShapes()
    bush()
    draw_triangle(50,250,450,200,350,200,0.7,0.3,0.8)
    draw_square(70,430,430,70,200,200,50,50,0.9,0.6,0.8)
    draw_square(90,150,150,90,175,175,125,125,0.9,0.8,0.6)
    draw_square(350,410,410,350,175,175,125,125,0.9,0.8,0.6)
    draw_square(200,300,300,200,175,175,50,50,0.9,0.8,0.6)
    glColor3f(0.7,0.9,0.9)
    draw_rain(50,10)
    glutSwapBuffers()

def light_dark(key, x, y):
    global color
    if key == b'l' and color[0]<1.0 and color[1]<1.0 and color[2]<1.0:
        color[0]+=0.1
        color[1]+=0.1
        color[2]+=0.1
    elif key == b'd' and color[0]>0.0 and color[1]>0.0 and color[2]>0.0:
        color[0]-=0.1
        color[1]-=0.1
        color[2]-=0.1
    glutPostRedisplay()
glutInit() #internal var initiate
glutInitDisplayMode(GLUT_RGBA) #flag1 | flag2, A ->opacity
glutInitWindowSize(500, 500) #window size (width,height)
glutInitWindowPosition(0, 0) #topleft. (x,y) x inc ->right, y inc ->down
wind = glutCreateWindow(b"21301052_task1") #window name
glutDisplayFunc(showScreen)
glutIdleFunc(animate)
glutSpecialFunc(change_angle)
glutKeyboardFunc(light_dark)
glutMainLoop() 


#Building the Amazing Box
 from OpenGL.GL import *
 from OpenGL.GLUT import *
 from OpenGL.GLU import *
 import random

 ball_color=[]
 b_speed=0.02
 blink=False
 freeze=False
 def draw_points(x, y, s, a,b,c):
     glColor3f(a,b,c)
     glPointSize(s) 
     glBegin(GL_POINTS)
     glVertex2f(x,y) 
     glEnd()

 def mouseListener(button, state,x, y):	
     global ball_color,blink 
     if button==GLUT_LEFT_BUTTON and not freeze:
         if state == GLUT_DOWN:
             blink= not blink
     if button==GLUT_RIGHT_BUTTON and not freeze: 	
       if state == GLUT_DOWN: #when button is pressed down,not just when the mouse moves.
         m=x
         n=500-y
         a=random.uniform(0.4,1)
         b=random.uniform(0.4,1)
         c=random.uniform(0.4,1)
         dia_x = random.choice([-1,1])
         dia_y=random.choice([-1,1])
         ball_color.append([m,n,a,b,c,dia_x,dia_y])
     glutPostRedisplay()
 def draw_square():
     global blink
     if blink:
         glBegin(GL_QUADS)
         glColor3f(0,0,0)
         glVertex2d(0,0)
         glVertex2d(0,500)
         glVertex2d(500,500)
         glVertex2d(500,0)
         glEnd()
 def draw_balls():
     global ball_color
     for balls in ball_color:
         x,y,a,b,c,dia_x,dia_y= balls
         draw_points(x,y,6,a,b,c)
 def move_balls():
     global ball_color,b_speed
     if freeze:
         return
     for balls in ball_color:
         balls[0]+=balls[5]*b_speed
         balls[1]+=balls[6]*b_speed
         if balls[0]>500 or balls[0]<0:
             balls[5]*=-1
         if balls[1]>500 or balls[1]<0:
             balls[6]*=-1
 def pause_balls(key,x,y):
     global freeze
     if key==b' ':
         freeze= not freeze
         glutPostRedisplay()
 def changeSpeed(key, x, y):
     global b_speed
     if key==GLUT_KEY_UP and not freeze:
         b_speed *= 3
     if key== GLUT_KEY_DOWN and not freeze:
         b_speed /= 3
     glutPostRedisplay()            
 def iterate():
     glViewport(0, 0, 500, 500)
     glMatrixMode(GL_PROJECTION)
     glLoadIdentity()
     glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0) #determines co-ord system
 def animate():
     move_balls()
     glutPostRedisplay() #redraw the window

 def showScreen():
     glClear(GL_COLOR_BUFFER_BIT)
     iterate()
     #call the draw methods here
     if not freeze:
       draw_balls()
       draw_square()
     glutSwapBuffers()

 glutInit() #internal var initiate
 glutInitDisplayMode(GLUT_RGBA) #flag1 | flag2, A ->opacity
 glutInitWindowSize(500, 500) #window size (width,height)
 glutInitWindowPosition(0, 0) #topleft. (x,y) x inc ->right, y inc ->down
 wind = glutCreateWindow(b"21301052_task2") #window name
 glutDisplayFunc(showScreen)
 glutIdleFunc(animate)
 glutMouseFunc(mouseListener)
 glutSpecialFunc(changeSpeed)
 glutKeyboardFunc(pause_balls)
 glutMainLoop() 
