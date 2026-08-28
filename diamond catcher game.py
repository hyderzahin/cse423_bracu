from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
diamond_clr = (1, 1, 1)
diamond_x=0
diamond_y=0
diamond_fall=False
diamond_speed = 0.2
catcher_x=250
score=0
game_over = False
paused = False

def draw_points(x, y):
    glPointSize(3) 
    glBegin(GL_POINTS)
    glVertex2f(x,y) 
    glEnd()
def findzone(x1,y1,x2,y2):
    dx=x2-x1
    dy=y2-y1
    if abs(dx)>=abs(dy):
        if dx>0 and dy>0:
            zone=0
        elif dx<0 and dy>0:
            zone=3
        elif dx<0 and dy<0:
            zone=4
        else:
            zone=7
    else:
        if dx>0 and dy>0:
            zone=1
        elif dx<0 and dy>0:
            zone=2
        elif dx<0 and dy<0:
            zone=5
        else:
            zone=6
    return zone
def convertzone(x,y,zone):
    if zone==0:
        return x,y
    elif zone==1:
        return y,x
    elif zone==2:
        return y,-x   
    elif zone==3:    
        return -x,y
    elif zone==4:
        return -x,-y
    elif zone==5:
        return -y,-x 
    elif zone==6:
        return -y,x 
    elif zone==7:
        return x,-y
def originalzone(x,y,zone): 
    if zone==0:
        return x,y
    elif zone==1:
        return y,x
    elif zone==2:
        return -y,x   
    elif zone==3:    
        return -x,y
    elif zone==4:
        return -x,-y
    elif zone==5:
        return -y,-x 
    elif zone==6:
        return y,-x 
    elif zone==7:
        return x,-y               
def mpl(x1,y1,x2,y2):
    zone=findzone(x1,y1,x2,y2)
    c_x1,c_y1=convertzone(x1,y1,zone)
    c_x2,c_y2=convertzone(x2,y2,zone)
    if c_x1 > c_x2:
        c_x1, c_x2 = c_x2, c_x1
        c_y1, c_y2 = c_y2, c_y1
    dx= c_x2-c_x1
    dy=c_y2-c_y1
    d=(2*dy)-dx
    e=2*dy
    ne=2*(dy-dx)
    p2=c_y1
    p1=c_x1
    while p1<=c_x2:
        x,y=originalzone(p1,p2,zone) #original pixels
        draw_points(x,y)
        if d>=0:
            d=d+ne
            p2+=1
        else:
            d=d+e
        p1+=1
def restartbutton():
    glColor3f(0.2,0.8,0.8)
    mpl(10,480,35,480)
    mpl(10,480,20,490)
    mpl(10,480,20,470)

def play_pause_button():
    if paused:
        glColor3f(0.9,0.7,0.05)
        mpl(247,490,247,470)
        mpl(247,490,260,480)
        mpl(247,470,260,480)
    else:
        glColor3f(0.9,0.7,0.05)
        mpl(247,490,247,470)
        mpl(253,490,253,470)        
def draw_cross():
    glColor3f(0.9,0.2,0.05)
    mpl(470,490,490,470)
    mpl(490,490,470,470)
def generate_d():
    global diamond_x, diamond_y, diamond_clr, diamond_fall
    diamond_x= random.randint(50, 450)
    diamond_y= 460  
    while True:
        r = random.random()
        g = random.random()
        b = random.random()
        if r + g + b >= 1.5:  # Brightness check
            diamond_clr = (r, g, b)
            break
    diamond_fall=True
def draw_diamond(diamond_x, diamond_y):
    glColor3f(*diamond_clr)  
    size = 7
    mpl(diamond_x, diamond_y + size, diamond_x + size, diamond_y)  
    mpl(diamond_x + size, diamond_y, diamond_x, diamond_y - size)  
    mpl(diamond_x, diamond_y - size, diamond_x - size, diamond_y)  
    mpl(diamond_x - size, diamond_y, diamond_x, diamond_y + size)
def draw_catcher(x, y):
    if game_over:
        color = (1.0, 0.0, 0.0)
    else:
        color=(1.0, 1.0, 1.0)
    glColor3f(*color)
    mpl(x -25, y, x +25, y) #bottom
    mpl(x -25, y, x -20, y + 10)  #left
    mpl(x + 25, y, x + 20, y + 10) #right
    mpl(x - 20, y + 10, x + 20, y + 10) #top
def collison_checker():
    diamond_size=7
    d_left=diamond_x -diamond_size
    d_right=diamond_x+diamond_size
    d_bottom=diamond_y-diamond_size
    d_top=diamond_y+diamond_size
    c_left=catcher_x-25
    c_right=catcher_x+25
    c_bottom= 20
    c_top=30
    if d_left<c_right and d_right>c_left and d_bottom<c_top and d_top>c_bottom:
        return True
    else:
        return False
def caught_or_not():
    global score, game_over,diamond_y, diamond_fall,diamond_speed
    if paused or game_over or not diamond_fall:
        return
    if collison_checker():
        score+=1
        print(f"Score: {score}")
        generate_d()
        diamond_speed+=0.1
    elif diamond_y<=0:
        game_over=True
        print(f"Game Over! Score: {score}")    
    diamond_y -= diamond_speed  
def move_catcher(key, x, y):
    global catcher_x
    if not paused and not game_over:
        if key == GLUT_KEY_LEFT:
            catcher_x = max(30, catcher_x-30)
        elif key == GLUT_KEY_RIGHT:
            catcher_x = min(470, catcher_x+30)
    glutPostRedisplay()
def mouseClick(button, state, x, y):
    global paused, score, game_over,diamond_speed
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN:
        gl_y =500- y
        play_p_lrbt=[247,260,470,490]
        restart_lrbt=[10,35,470,490]
        cross_lrbt=[470,490,470,490]
        if (play_p_lrbt[0]<= x <=play_p_lrbt[1] and play_p_lrbt[2]<=gl_y <= play_p_lrbt[3]):
            paused = not paused 
        elif (restart_lrbt[0]<= x <=restart_lrbt[1] and restart_lrbt[2]<=gl_y <= restart_lrbt[3]):
            paused=False
            score=0
            game_over=False
            diamond_speed = 0.2  
            generate_d()
            print("Starting over!")
        elif (cross_lrbt[0]<= x <=cross_lrbt[1] and cross_lrbt[2]<=gl_y <= cross_lrbt[3]):
            print(f"Goodbye! score: {score}")
            glutLeaveMainLoop()
    glutPostRedisplay() 
def animate():
    glutPostRedisplay()
def iterate():
    glViewport(0, 0, 500, 500)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    glOrtho(0.0, 500, 0.0, 500, 0.0, 1.0)
    glMatrixMode (GL_MODELVIEW)
    glLoadIdentity()
def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    iterate()
    caught_or_not()
    restartbutton() 
    play_pause_button()
    draw_cross()
    draw_catcher(catcher_x, 20)
    if diamond_fall:
        glColor3f(*diamond_clr)
        draw_diamond(diamond_x, diamond_y)
    glutSwapBuffers()
glutInit() #internal var initiate
glutInitDisplayMode(GLUT_RGBA| GLUT_DOUBLE) #flag1 | flag2, A ->opacity
glutInitWindowSize(500, 500) #window size (width,height)
glutInitWindowPosition(0, 0) #topleft. (x,y) x inc ->right, y inc ->down
wind = glutCreateWindow(b"21301052_Assignment2") 
glutDisplayFunc(showScreen)
glutIdleFunc(animate)
glutMouseFunc(mouseClick)
glutSpecialFunc(move_catcher)
generate_d()
glutMainLoop()