from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random
from math import cos, sin, radians,degrees, acos

# Camera-related variables
perspective="third_person"
camera_pos = (0,500,500)
player_pos = [0, 0]
player_angle=180
bullets=[]
fovY = 120  # Field of view
GRID_LENGTH = 200  # Length of grid lines
rand_var = 423
angle=45
camera_angle = 0
enemies = []
Max_enemy= 5
enemy_base = 50
enemy_pulse = 0
pulse_speed = 0.01
lives = 5
score = 0
bullets_missed = 0
game_over=False
cheat_mode = False
auto_camera = False
def setupCamera():
    global camera_pos, player_pos, player_angle, perspective
    glMatrixMode(GL_PROJECTION)  # Switch to projection matrix mode
    glLoadIdentity()  # Reset the projection matrix
    # Set up a perspective projection (field of view, aspect ratio, near clip, far clip)
    gluPerspective(fovY, 1.25, 1, 5000) 
    glMatrixMode(GL_MODELVIEW)  # Switch to model-view matrix mode
    glLoadIdentity()  # Reset the model-view matrix
    # Extract camera position and look-at target
    if perspective== "third_person":
        gluLookAt(
            player_pos[0] -500* cos(radians(camera_angle)),player_pos[1] -500* sin(radians(camera_angle)),camera_pos[2],
            player_pos[0], player_pos[1], 100,
            0, 0, 1)
    else:  # first_person
        gluLookAt(
            player_pos[0], player_pos[1], 180,  # Eye level
            player_pos[0] + cos(radians(player_angle)),player_pos[1] + sin(radians(player_angle)),180,
            0, 0, 1)
def specialKeyListener(key, x, y):
    global camera_pos, camera_angle
    x, y, z = camera_pos
    # Move camera up (UP arrow key)
    if key == GLUT_KEY_UP:
       z+=20
       z = min(z, 3000)
    # # Move camera down (DOWN arrow key)
    if key == GLUT_KEY_DOWN:
        z-=20
        z=max(z,10)
    # moving camera left (LEFT arrow key)
    if key == GLUT_KEY_LEFT:
        camera_angle += 5
        camera_angle %= 360
    # moving camera right (RIGHT arrow key)
    if key == GLUT_KEY_RIGHT:
        camera_angle -= 5
        camera_angle %= 360

    camera_pos = (x, y, z)
    glutPostRedisplay()
def mouseListener(button, state, x, y):
    global perspective, player_pos, player_angle, bullets
    if button == GLUT_RIGHT_BUTTON and state == GLUT_DOWN:
        if perspective == "third_person":
            perspective = "first_person" 
        else:
            perspective ="third_person"
        glutPostRedisplay()
         # Left mouse button fires a bullet
    if button == GLUT_LEFT_BUTTON and state == GLUT_DOWN: 
        if perspective == "first_person":
            bullet = {
                "x": player_pos[0] + cos(radians(player_angle)) * 90, 
                "y": player_pos[1] + sin(radians(player_angle)) * 90,
                "z": 120,
                "angle": player_angle
            }
        else: 
            bullet = {
                "x": player_pos[0] + cos(radians(player_angle)) * 50,
                "y": player_pos[1] + sin(radians(player_angle)) * 50,
                "z": 130,
                "angle": player_angle
            }
        bullets.append(bullet)
        
def keyboardListener(key, x, y):
    global player_pos,player_angle,perspective,cheat_mode, auto_camera, lives,score, bullets_missed, game_over,bullets
    if game_over:
        if key == b'r':
            lives = 5
            score = 0
            bullets_missed = 0
            bullets.clear()
            game_over = False
            cheat_mode = False
            auto_camera = False
            player_pos = [0, 0, 0]
            player_angle = 0
        return
    if perspective == "first_person":
        if key == b'w':
            player_pos[0] -= cos(radians(player_angle)) * 5  #need to set limit
            player_pos[1] -= sin(radians(player_angle)) * 5
        if key == b's':
            player_pos[0] += cos(radians(player_angle)) * 5
            player_pos[1] += sin(radians(player_angle)) * 5

    elif perspective == "third_person":
        if key == b'w':
            player_pos[0] += cos(radians(player_angle)) * 5  # Move forward
            player_pos[1] += sin(radians(player_angle)) * 5
        if key == b's':
            player_pos[0] -= cos(radians(player_angle)) * 5  # Move backward
            player_pos[1] -= sin(radians(player_angle)) * 5
    # # Rotate gun left (A key)
    if key == b'a':
        player_angle -= 5
        player_angle %= 360
    # # Rotate gun right (D key)
    if key == b'd':
        player_angle += 5
        player_angle %= 360
    # # Toggle cheat mode (C key)
    if key == b'c':
        cheat_mode = not cheat_mode
    # # Toggle cheat vision (V key)
    if key == b'v':
        auto_camera = not auto_camera
    glutPostRedisplay()
def draw_player():
    glPushMatrix()  # Save the current matrix state
    glTranslatef(player_pos[0], player_pos[1], 0)
    if game_over:
        glRotatef(90, 1, 0, 0)
    else:
        glRotatef(player_angle, 0, 0, 1)
        glRotatef(-90, 0, 0, 1)
    glColor3f(0.1, 0.3, 0.9)  # Leg 
    leg_pos = [-30, 30]   
    for x in leg_pos:
        glPushMatrix()
        glTranslatef(x, 0, 0)  # Position legs with gap (z=50 centers height)
        gluCylinder(gluNewQuadric(), 10, 30, 100, 10, 10)  
        glPopMatrix()
    glColor3f(0.1,0.5,0.3)  #body
    glTranslatef(0, 0, 150)  
    glutSolidCube(90)
    arm_pos = [-40, 40] #arm
    glColor3f(0.9, 0.9, 0.6)
    for x in arm_pos:
        glPushMatrix()
        glTranslatef(x, 0, 30) 
        glRotatef(-90, 1, 0, 0)  #to stretch forward 
        gluCylinder(gluNewQuadric(), 20, 10, 80, 10, 10)
        glPopMatrix()  
    glPushMatrix() #gun
    glColor3f(0.5, 0.5, 0.5)  
    glTranslatef(0, 0, 30) 
    glRotatef(-90, 1, 0, 0) 
    gluCylinder(gluNewQuadric(), 20, 10, 100, 10, 10) 
    glPopMatrix()

    glColor3f(0, 0, 0)  #head
    glTranslatef(0, 0, 80)
    gluSphere(gluNewQuadric(), 40, 10, 10)  # parameters are: quadric, radius, slices, stacks
    glPopMatrix()  # Restore the previous matrix state

def draw_gun():
    glPushMatrix()
    glTranslatef(player_pos[0]+ cos(radians(player_angle)) * 40, player_pos[1]+ sin(radians(player_angle)) * 40, 120) 
    glRotatef(player_angle, 0, 0, 1) 
    glRotatef(90, 0, 1, 0)  
    glColor3f(0.5, 0.5, 0.5)  # Gun color (gray)
    gluCylinder(gluNewQuadric(), 5, 5, 50, 10, 10)
    glPopMatrix()
def gen_enemies():
    global enemies
    enemies = []
    for x in range(Max_enemy):
        generate()
def generate():
    side = random.randint(0, 3)
    if side == 0: 
        x = random.uniform(-1000, 1000)
        y = 1300
    elif side == 1:  
        x = 1300
        y = random.uniform(-1000, 1000)
    elif side == 2: 
        x = random.uniform(-1000, 1000)
        y = -1300
    else:  
        x = -1300
        y = random.uniform(-1000, 1000)
    
    enemies.append({
        "x": x,
        "y": y,
        "size": enemy_base,
        "pulse": random.uniform(0, 6.28)  # Random phase for pulsing
    })
def update_enemy():
    global enemies, lives, enemy_pulse
    enemy_pulse += pulse_speed
    if enemy_pulse > 6.28:  # 2*pi
        enemy_pulse -= 6.28

    en_speed = 0.2
    for enemy in enemies:
        px, py = player_pos[0], player_pos[1]
        move_x = 0
        move_y = 0
        if px > enemy["x"]: # Move right if player is to the right
            move_x = en_speed
        elif px < enemy["x"]:
            move_x = -en_speed
        if py > enemy["y"]: #up
            move_y = en_speed
        elif py < enemy["y"]:
            move_y = -en_speed
        enemy["x"] += move_x
        enemy["y"] += move_y

        enemy["pulse"] += 0.02
        enemy["size"] = enemy_base * (1 + 0.2 * sin(enemy["pulse"]))
        
    for enemy in enemies:
        dx = player_pos[0] - enemy["x"]
        dy = player_pos[1] - enemy["y"]
        dist = (dx**2 + dy**2)**0.5
        if dist < 90:  # Collision distance
            lives -= 1
            enemy["x"] = random.uniform(-1000, 1000)
            enemy["y"] = random.uniform(-1000, 1000)
            if lives == 0:
                print("Game Over!")
def check_bullet_collisions():
    global bullets, enemies, score, bullets_missed    
    remove_b= []
    enemies_respawn=[]
    i = 0
    while i < len(bullets):
        bullet = bullets[i]
        bullet_hit = False    
        if (abs(bullet["x"]) > 1500 or abs(bullet["y"]) > 1500): # Remove bullets that go off-screen
            bullets.pop(i)
            bullets_missed += 1
            continue          
        j = 0 # Check bullet-enemy collisions
        while j < len(enemies):
            enemy = enemies[j]
            dx = bullet["x"] - enemy["x"]
            dy = bullet["y"] - enemy["y"]
            if (dx**2 + dy**2)**0.5 < enemy["size"]:
                bullets.pop(i)
                enemies.pop(j)
                score += 10
                generate()
                bullet_hit = True
                break  
            j += 1
            
        if not bullet_hit:
            i += 1

    new_bullets = [] # Remove collided bullets
    for i in range(len(bullets)):
        if i not in remove_b:
            new_bullets.append(bullets[i])
    bullets = new_bullets
    new_enemy= []
    enemy_hit= 0
    for j in range(len(enemies)):
        if j not in enemies_respawn:
            new_enemy.append(enemies[j])
        else:
            enemy_hit += 1
    enemies = new_enemy
    for x in range(enemy_hit):
        generate()
def draw_enemies():
    for enemy in enemies:
        glPushMatrix()
        glTranslatef(enemy["x"], enemy["y"], 0)

        glPushMatrix()
        glTranslatef(0, 0, enemy["size"]) 
        glColor3f(1, 0, 0) 
        glutSolidSphere(enemy["size"], 20, 20)
        glPopMatrix()

        glPushMatrix()
        glTranslatef(0, 0, enemy["size"]*2.2) 
        glColor3f(0, 0, 0) 
        glutSolidSphere(enemy["size"]*0.6, 15, 15) 
        glPopMatrix()
        
        glPopMatrix()
def draw_text(x, y, text, font=GLUT_BITMAP_HELVETICA_18): # type: ignore
    glColor3f(1,1,1)
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()

    gluOrtho2D(0, 1000, 0, 800)  # left, right, bottom, top   
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glRasterPos2f(x, y)
    for ch in text:
        glutBitmapCharacter(font, ord(ch))
    
    # Restore original projection and modelview matrices
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
def idle():
    global bullets,game_over,player_angle,bullets_missed,enemies
    for bullet in bullets:  #shooting
        bullet["x"] += cos(radians(bullet["angle"])) * 5
        bullet["y"] += sin(radians(bullet["angle"])) * 5
    for bullet in bullets:
        if abs(bullet["x"]) > 1500 or abs(bullet["y"]) > 1500:
            bullets_missed += 1
            bullets.remove(bullet)
    if lives <= 0 or bullets_missed >= 10:
        game_over = True
        enemies.clear()
    glutPostRedisplay()
def showScreen():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()  # Reset modelview matrix
    glViewport(0, 0, 1000, 800)  # Set viewport size
    setupCamera()

    # Draw the grid (game floor)
    glBegin(GL_QUADS)
    y=-1300
    row=1
    while y<1300:
        if row%2==0:
            initial_clr=[0.7, 0.5, 0.95]
            secondary_clr=[1, 1, 1]
        else:
            initial_clr=[1, 1, 1]
            secondary_clr=[0.7, 0.5, 0.95]
        x=-1300
        for c in range(1,14):
            if c%2==0:
               glColor3f(secondary_clr[0],secondary_clr[1],secondary_clr[2])
            else:
                glColor3f(initial_clr[0],initial_clr[1],initial_clr[2])
            glVertex3f(x,y,0)
            glVertex3f(x+GRID_LENGTH,y,0)
            glVertex3f(x+GRID_LENGTH, y+GRID_LENGTH, 0)
            glVertex3f(x, y+GRID_LENGTH, 0)
            x+=GRID_LENGTH
        y+=GRID_LENGTH
        row+=1
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(0.2,0.2,0.9)
    glVertex3f(-1300,-1300,0)
    glVertex3f(1300,-1300,0)
    glVertex3f(1300,-1300,200)
    glVertex3f(-1300,-1300,200)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(0.5,1,0)
    glVertex3f(-1300,-1300,0)
    glVertex3f(-1300,1300,0)
    glVertex3f(-1300,1300,200)
    glVertex3f(-1300,-1300,200)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(0.2,0.9,0.8)
    glVertex3f(1300,-1300,0)
    glVertex3f(1300,1300,0)
    glVertex3f(1300,1300,200)
    glVertex3f(1300,-1300,200)
    glEnd()
    glBegin(GL_QUADS)
    glColor3f(1,1,1)
    glVertex3f(1300,1300,0)
    glVertex3f(-1300,1300,0)
    glVertex3f(-1300,1300,200)
    glVertex3f(1300,1300,200)
    glEnd()

    draw_text(10, 770, f"A Random Fixed Position Text")
    draw_text(10, 740, f"See how the position and variable change?: {rand_var}")

    if perspective == "third_person":
        draw_player()
    else:
        draw_gun()
    update_enemy()
    check_bullet_collisions()
    draw_enemies()

    if game_over:
        draw_text(10, 680, f"Game is Over. Your Score is {score}.")
        draw_text(10, 640, "Press R to Restart the Game.")
    else:
        draw_text(10, 680, f"Life Remaining: {lives}")
        draw_text(10, 640, f"Game Score: {score}")
        draw_text(10, 600, f"Bullets Missed: {bullets_missed}")
    for bullet in bullets:
        glPushMatrix()
        glColor3f(1, 0, 0) 
        glTranslatef(bullet["x"], bullet["y"], bullet["z"])  
        glutSolidCube(20)  # A small cube for bullet
        glPopMatrix()
    glutSwapBuffers()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  # Double buffering, RGB color, depth test
    glutInitWindowSize(1000, 800)  # Window size
    glutInitWindowPosition(0, 0)  # Window position
    wind = glutCreateWindow(b"3D OpenGL Intro")  # Create the window
    gen_enemies()
    glutDisplayFunc(showScreen)  # Register display function
    glutKeyboardFunc(keyboardListener)  # Register keyboard listener
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)  # Register the idle function to move the bullet automatically

    glutMainLoop()  # Enter the GLUT main loop

if __name__ == "__main__":
    main()