from initial_scene_3D import *
import math

eye = [0, 100, 0]
center = [0, 100, -1]
up = [0, 1, 0]

ROOM_WIDTH = 400
ROOM_HEIGHT = 300
ROOM_DEPTH = 400

def draw_floor():
    glColor3f(0.7, 0.5, 0.3)  # Brown
    glPushMatrix()
    glTranslatef(0, 0, 0)
    glScalef(ROOM_WIDTH, 2, ROOM_DEPTH)
    glutSolidCube(1)
    glPopMatrix()

    # Carpet
    glColor3f(0.8, 0.1, 0.1)  # Red
    glPushMatrix()
    glTranslatef(0, 1.1, 0)
    glRotatef(-90, 1, 0, 0)
    quad = gluNewQuadric()
    gluDisk(quad, 0, 60, 50, 1)
    glPopMatrix()

def draw_ceiling():
    glColor3f(0.9, 0.9, 0.95)
    glPushMatrix()
    glTranslatef(0, ROOM_HEIGHT, 0)
    glScalef(ROOM_WIDTH, 2, ROOM_DEPTH)
    glutSolidCube(1)
    glPopMatrix()

    # Bulb 
    glColor3f(1.0, 1.0, 0.8)
    glPushMatrix()
    glTranslatef(0, ROOM_HEIGHT - 5, 0)
    glutSolidSphere(5, 20, 20)
    glPopMatrix()

    draw_victorian_star_on_ceiling()

def draw_victorian_star_on_ceiling():
    glPushMatrix()
    glTranslatef(0, ROOM_HEIGHT - 5, 0)  
    glColor3f(1.0, 0.84, 0.0)  

    glutSolidSphere(3, 32, 32)

    for i in range(5):
        glPushMatrix()
        glRotatef(i * 72, 0, 1, 0)
        glTranslatef(10, 0, 0)
        glScalef(2, 8, 1)
        glutSolidCube(1)
        glPopMatrix()

    for i in range(5):
        glPushMatrix()
        glRotatef(i * 72 + 36, 0, 1, 0)
        glTranslatef(20, 0, 0)
        glScalef(2, 18, 1)
        glutSolidCube(1)
        glPopMatrix()

    for i in range(5):
        glPushMatrix()
        glRotatef(i * 72 + 36, 0, 1, 0)
        glTranslatef(28, 0, 0)
        glRotatef(90, 0, 0, 1)  
        glutSolidCone(2, 5, 20, 20)
        glPopMatrix()

    glPopMatrix()

def draw_walls():
    # Back wall
    glColor3f(0.8, 0.8, 0.9)
    glPushMatrix()
    glTranslatef(0, ROOM_HEIGHT / 2, -ROOM_DEPTH / 2)
    glScalef(ROOM_WIDTH, ROOM_HEIGHT, 2)
    glutSolidCube(1)
    glPopMatrix()

    # Front wall
    glPushMatrix()
    glTranslatef(0, ROOM_HEIGHT / 2, ROOM_DEPTH / 2)
    glScalef(ROOM_WIDTH, ROOM_HEIGHT, 2)
    glutSolidCube(1)
    glPopMatrix()

    # Left wall
    glPushMatrix()
    glTranslatef(-ROOM_WIDTH / 2, ROOM_HEIGHT / 2, 0)
    glScalef(2, ROOM_HEIGHT, ROOM_DEPTH)
    glutSolidCube(1)
    glPopMatrix()

    # Right Wall
    glPushMatrix()
    glTranslatef(ROOM_WIDTH / 2, ROOM_HEIGHT / 2, 0)
    glScalef(2, ROOM_HEIGHT, ROOM_DEPTH)
    glutSolidCube(1)
    glPopMatrix()

    # Window
    glColor4f(0.5, 0.8, 1.0, 0.3)
    glPushMatrix()
    glTranslatef(ROOM_WIDTH / 2 - 1.1, 150, 50)
    glScalef(1, 80, 60)
    glutSolidCube(1)
    glPopMatrix()

def draw_sofa():
    seat_color = (0.2, 0.6, 0.8)
    leg_color = (0.2, 0.2, 0.2)
    armrest_color = (0.2, 0.5, 0.7)
    backrest_color = (0.1, 0.4, 0.6)

    base_x = -ROOM_WIDTH / 2 + 5  
    base_y = 10
    base_z = 0  

    # Sofa Legs
    glColor3f(*leg_color)
    for dz in [-35, 35]:
        for dx in [5, 45]:
            glPushMatrix()
            glTranslatef(base_x + dx, base_y, base_z + dz)
            glRotatef(-90, 1, 0, 0)
            quad = gluNewQuadric()
            gluCylinder(quad, 2, 2, 10, 12, 1)
            glPopMatrix()

    glColor3f(*seat_color)
    glPushMatrix()
    glTranslatef(base_x + 25, base_y + 10, base_z)
    glScalef(50, 10, 80)
    glutSolidCube(1)
    glPopMatrix()

    glColor3f(*backrest_color)
    glPushMatrix()
    glTranslatef(base_x + 5, base_y + 25, base_z)
    glScalef(10, 20, 80)
    glutSolidCube(1)
    glPopMatrix()

    glColor3f(*armrest_color)
    glPushMatrix()
    glTranslatef(base_x + 25, base_y + 20, base_z + 40)
    glScalef(50, 20, 5)
    glutSolidCube(1)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(base_x + 25, base_y + 20, base_z - 40)
    glScalef(50, 20, 5)
    glutSolidCube(1)
    glPopMatrix()

def draw_tv():
    glColor3f(0.1, 0.1, 0.1)
    glPushMatrix()
    glTranslatef(0, 100, -ROOM_DEPTH / 2 + 5)
    glScalef(140, 110, 2)
    glutSolidCube(1)
    glPopMatrix()

    glColor3f(1.0, 1.0, 1.0)
    glPushMatrix()
    glTranslatef(0, 30, -ROOM_DEPTH / 2 + 5)
    glScalef(140, 30, 10)
    glutSolidCube(1)
    glPopMatrix()

def draw_shelf():
    wood_color = (0.5, 0.3, 0.1)
    glColor3f(*wood_color)

    base_x = 150
    base_y = 150
    base_z = -ROOM_DEPTH / 2 + 20

    glPushMatrix()
    glTranslatef(base_x, base_y, base_z)

    glPushMatrix()
    glScalef(20, 80, 10)
    glutSolidCube(1)
    glPopMatrix()

    num_shelves = 4
    shelf_height = 2
    shelf_spacing = (80 / num_shelves)

    for i in range(1, num_shelves):
        glPushMatrix()
        y = -40 + i * shelf_spacing  
        glTranslatef(0, y, 0)
        glScalef(20, shelf_height, 10)
        glutSolidCube(1)
        glPopMatrix()

    leg_radius = 1.5
    leg_height = 80 + 10  
    leg_positions = [
        (-10, -leg_height / 2, -5),
        (10, -leg_height / 2, -5),
        (-10, -leg_height / 2, 5),
        (10, -leg_height / 2, 5),
    ]

    quad = gluNewQuadric()
    for (lx, ly, lz) in leg_positions:
        glPushMatrix()
        glTranslatef(lx, ly, lz)
        glRotatef(-90, 1, 0, 0)
        gluCylinder(quad, leg_radius, leg_radius, leg_height, 12, 1)
        glPopMatrix()

    frame_thickness = 2

    glPushMatrix()
    glTranslatef(0, 40 + frame_thickness / 2, 0)
    glScalef(20, frame_thickness, 10)
    glutSolidCube(1)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(-10 - frame_thickness / 2, 0, 0)
    glScalef(frame_thickness, 80, 10)
    glutSolidCube(1)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(10 + frame_thickness / 2, 0, 0)
    glScalef(frame_thickness, 80, 10)
    glutSolidCube(1)
    glPopMatrix()

    glPopMatrix()

def draw_tv_unit():
    glColor3f(0.7, 0.7, 0.7)
    glPushMatrix()
    glTranslatef(0, 15, -ROOM_DEPTH / 2 + 5)
    glScalef(140, 20, 10)
    glutSolidCube(1)
    glPopMatrix()

    # shelves
    glColor3f(0.5, 0.5, 0.5)
    for dx in [-40, 0, 40]:
        glPushMatrix()
        glTranslatef(dx, 15, -ROOM_DEPTH / 2 + 10)
        glScalef(30, 10, 1)
        glutSolidCube(1)
        glPopMatrix()

def draw_dining_table():
    table_x = 0
    table_y = 40
    table_z = ROOM_DEPTH / 2 - 40  

    # Table
    glColor3f(0.6, 0.4, 0.2)
    glPushMatrix()
    glTranslatef(table_x, table_y, table_z)
    glScalef(100, 6, 60)  
    glutSolidCube(1)
    glPopMatrix()

    # Leg
    glColor3f(0.3, 0.2, 0.1)
    for dx in [-45, 45]:
        for dz in [-25, 25]:
            glPushMatrix()
            glTranslatef(table_x + dx, table_y - 45, table_z + dz)
            glRotatef(-90, 1, 0, 0)
            quad = gluNewQuadric()
            gluCylinder(quad, 2, 2, 40, 12, 1)
            glPopMatrix()

    # Chair
    def draw_chair(x, z, rot=0):
        glPushMatrix()
        glTranslatef(x, table_y - 10, z)
        glRotatef(rot, 0, 1, 0)

        # Chair seat
        glColor3f(0.4, 0.3, 0.2)
        glPushMatrix()
        glScalef(20, 4, 20)
        glutSolidCube(1)
        glPopMatrix()

        # Chair Back
        glColor3f(0.3, 0.2, 0.1)
        glPushMatrix()
        glTranslatef(0, 12, -8)
        glScalef(20, 24, 4)
        glutSolidCube(1)
        glPopMatrix()

        # Chair legs
        glColor3f(0.2, 0.1, 0.05)
        leg_positions = [(-8, -2, -8), (8, -2, -8), (-8, -2, 8), (8, -2, 8)]
        for lx, ly, lz in leg_positions:
            glPushMatrix()
            glTranslatef(lx, ly - 20, lz)
            glRotatef(-90, 1, 0, 0)
            quad = gluNewQuadric()
            gluCylinder(quad, 1.5, 1.5, 20, 12, 1)
            glPopMatrix()

        glPopMatrix()


    draw_chair(table_x - 60, table_z, 90)    
    draw_chair(table_x + 60, table_z, -90)   

# Sofa in front of the TV
def draw_sofa2():
    seat_color = (0.2, 0.6, 0.8)
    leg_color = (0.2, 0.2, 0.2)
    armrest_color = (0.2, 0.5, 0.7)
    backrest_color = (0.1, 0.4, 0.6)

    base_x = ROOM_WIDTH / 2 - 200  
    base_y = 10
    base_z = -80

    glPushMatrix()
    glTranslatef(base_x, 0, base_z)
    glRotatef(90, 0, 1, 0) 

    # legs
    glColor3f(*leg_color)
    for dz in [-35, 35]:
        for dx in [5, 45]:
            glPushMatrix()
            glTranslatef(-25 + dx, base_y, dz)
            glRotatef(-90, 1, 0, 0)
            quad = gluNewQuadric()
            gluCylinder(quad, 2, 2, 10, 12, 1)
            glPopMatrix()

    # seat
    glColor3f(*seat_color)
    glPushMatrix()
    glTranslatef(0, base_y + 10, 0)
    glScalef(50, 10, 80)
    glutSolidCube(1)
    glPopMatrix()

    # backrest
    glColor3f(*backrest_color)
    glPushMatrix()
    glTranslatef(-20, base_y + 25, 0)
    glScalef(10, 20, 80)
    glutSolidCube(1)
    glPopMatrix()

    # armrest
    glColor3f(*armrest_color)
    glPushMatrix()
    glTranslatef(0, base_y + 20, 40)
    glScalef(50, 20, 5)
    glutSolidCube(1)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0, base_y + 20, -40)
    glScalef(50, 20, 5)
    glutSolidCube(1)
    glPopMatrix()

    glPopMatrix()

def draw_frames():
    frame_color = (0.4, 0.2, 0.1)
    inner_color = (1.0, 1.0, 1.0)  

    wall_x = -ROOM_WIDTH / 2 + 0.3
    base_y = ROOM_HEIGHT / 2 + 10

    frame_width = 30
    frame_height = 40
    gap_z = 50
    start_z = -ROOM_DEPTH / 2 + 150

    for i in range(3):
        z_pos = start_z + i * gap_z

        glColor3f(*frame_color)
        glPushMatrix()
        glTranslatef(wall_x, base_y, z_pos)
        glScalef(2, frame_height, frame_width)
        glutSolidCube(1)
        glPopMatrix()

        glColor3f(*inner_color)
        glPushMatrix()
        glTranslatef(wall_x + 0.5, base_y, z_pos) 
        glScalef(1.6, frame_height - 4, frame_width - 4)  
        glutSolidCube(1)
        glPopMatrix()

def draw_door():
    door_color = (0.3, 0.15, 0.05) 
    glColor3f(*door_color)
    
    door_x = -ROOM_WIDTH / 2 + 20
    door_y = 80 
    door_z = -ROOM_DEPTH / 2 + 1 
    
    door_width = 40
    door_height = 160
    door_thickness = 5
    
    glPushMatrix()
    glTranslatef(door_x, door_y, door_z)
    glScalef(door_width, door_height, door_thickness)
    glutSolidCube(1)
    glPopMatrix()

def draw_curtains():
    curtain_color = (0.8, 0.2, 0.2)  
    glColor3f(*curtain_color)

    window_x = ROOM_WIDTH / 2 - 1.1
    window_y = 150
    window_z = 80

    # Curtain
    curtain_height = 100
    curtain_thickness = 10 
    curtain_segment_width = 0.7
    curtain_segment_count = 15  
    spacing = 0.4  

    for i in range(curtain_segment_count):
        x_offset = -(curtain_segment_width * curtain_segment_count * spacing) / 2 + i * spacing
        z_offset = math.sin(i * 0.5) * 2 
        glPushMatrix()
        glTranslatef(window_x - 2 + x_offset, window_y, window_z + z_offset)
        glScalef(curtain_segment_width, curtain_height, curtain_thickness)
        glutSolidCube(1)
        glPopMatrix()

    # curtain rod
    rod_radius = 1.5
    rod_length = 60
    rod_color = (0.4, 0.2, 0.1)
    glColor3f(*rod_color)

    glPushMatrix()
    glTranslatef(window_x, window_y + 45, window_z - rod_length / 2 - 30)
    quadric = gluNewQuadric()
    gluCylinder(quadric, rod_radius, rod_radius, rod_length, 20, 1)
    glPopMatrix()

def draw_three_plants():
    base_x = ROOM_WIDTH / 2 - 10 
    base_y = 10
    base_z_start = 30  
    gap = 30          

    sizes = [10, 14, 8] 

    for i in range(3):
        glPushMatrix()
        glTranslatef(base_x, base_y, base_z_start + i * gap)

        # Pot
        pot_size = sizes[i]
        glColor3f(0.5, 0.3, 0.1)
        glPushMatrix()
        glScalef(pot_size, pot_size, pot_size)
        glutSolidCube(1)
        glPopMatrix()

        # Leaves
        glColor3f(0.0, 0.6, 0.0)
        for j in range(3):
            glPushMatrix()
            glTranslatef(0, pot_size + j * (pot_size * 0.8), 0)
            glRotatef(-90, 1, 0, 0)
            quad = gluNewQuadric()
            gluCylinder(quad, pot_size * 0.7 - j * 2, 0, pot_size * 0.9, 12, 1)
            glPopMatrix()

        glPopMatrix()

def draw_mirror():
    mirror_radius = 40
    mirror_thickness = 10

    mirror_color = (0.85, 0.90, 1.0)  
    frame_color = (0.4, 0.3, 0.2)     

    mirror_x = 0
    mirror_y = 100
    mirror_z = ROOM_DEPTH / 2 - 1 

    glPushMatrix()
    glTranslatef(mirror_x, mirror_y, mirror_z)
    
    glRotatef(180, 1, 0, 0)  

    glColor3f(*mirror_color)
    quadric = gluNewQuadric()
    gluCylinder(quadric, mirror_radius, mirror_radius, mirror_thickness, 50, 1)

    glPushMatrix()
    glTranslatef(0, 0, mirror_thickness + 0.1)  
    gluDisk(quadric, 0, mirror_radius, 50, 1)
    glPopMatrix()

    glPushMatrix()
    gluDisk(quadric, 0, mirror_radius, 50, 1)
    glPopMatrix()

    glPushMatrix()
    glTranslatef(0, 0, mirror_thickness + 0.15)
    glColor3f(*frame_color)
    glutSolidTorus(1.5, mirror_radius + 1.5, 20, 50)
    glPopMatrix()

    glPopMatrix()

def draw_cabinets():
    cabinet_width = 30
    cabinet_height = 200
    cabinet_depth = 40
    shelf_thickness = 2
    num_shelves = 6

    cabinet_color = (0.55, 0.27, 0.07)  
    shelf_color = (0.7, 0.7, 0.7)      

    positions = [-120, 120] 

    for x in positions:
        cabinet_z = ROOM_DEPTH / 2 - cabinet_depth / 2  
        open_side_offset = 2  

        glColor3f(*cabinet_color)
        side_thickness = 2

        # left
        glPushMatrix()
        glTranslatef(x - (cabinet_width / 2 - side_thickness / 2), 100, cabinet_z)
        glScalef(side_thickness, cabinet_height, cabinet_depth)
        glutSolidCube(1)
        glPopMatrix()

        # right
        glPushMatrix()
        glTranslatef(x + (cabinet_width / 2 - side_thickness / 2), 100, cabinet_z)
        glScalef(side_thickness, cabinet_height, cabinet_depth)
        glutSolidCube(1)
        glPopMatrix()

        # up
        glPushMatrix()
        glTranslatef(x, 100 + cabinet_height / 2 - side_thickness / 2, cabinet_z)
        glScalef(cabinet_width, side_thickness, cabinet_depth)
        glutSolidCube(1)
        glPopMatrix()

        # down
        glPushMatrix()
        glTranslatef(x, 100 - cabinet_height / 2 + side_thickness / 2, cabinet_z)
        glScalef(cabinet_width, side_thickness, cabinet_depth)
        glutSolidCube(1)
        glPopMatrix()

        # back
        glPushMatrix()
        glTranslatef(x, 100, cabinet_z + (cabinet_depth / 2 - side_thickness / 2))
        glScalef(cabinet_width, cabinet_height, side_thickness)
        glutSolidCube(1)
        glPopMatrix()

        # shelves
        glColor3f(*shelf_color)
        for i in range(1, num_shelves):
            shelf_y = 100 - (cabinet_height / 2) + i * (cabinet_height / num_shelves)
            glPushMatrix()
            glTranslatef(x, shelf_y, cabinet_z - open_side_offset)
            glScalef(cabinet_width - 2 * side_thickness, shelf_thickness, cabinet_depth - 4)
            glutSolidCube(1)
            glPopMatrix()

def draw_speakers():
    speaker_width = 10
    speaker_height = 100
    speaker_depth = 10
    speaker_y = 100  

    glColor3f(0.2, 0.2, 0.2) 

    # left
    glPushMatrix()
    glTranslatef(-80, speaker_y, -ROOM_DEPTH / 2 + 5)
    glScalef(speaker_width, speaker_height, speaker_depth)
    glutSolidCube(1)
    glPopMatrix()

    # right
    glPushMatrix()
    glTranslatef(80, speaker_y, -ROOM_DEPTH / 2 + 5)
    glScalef(speaker_width, speaker_height, speaker_depth)
    glutSolidCube(1)
    glPopMatrix()

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    set_projection("perspective")
    set_camera(eye, center, up)
    lighting()

    # Room
    draw_floor()
    draw_ceiling()
    draw_walls()

    # Furniture
    draw_sofa()
    draw_tv()
    draw_shelf()
    draw_tv_unit()
    draw_dining_table()
    draw_sofa2()
    #draw_plant()
    draw_three_plants()
    drawPrincipleAxes()
    draw_door()        
    draw_frames()      
    draw_curtains() 
    draw_mirror()
    draw_speakers()
    draw_cabinets()


    glutSwapBuffers()
    glutPostRedisplay()

def special_keys(key, x, y):
    global eye, center

    step = 20
    rot = math.radians(5)

    dx = center[0] - eye[0]
    dz = center[2] - eye[2]
    dist = math.sqrt(dx**2 + dz**2)
    dx /= dist
    dz /= dist

    if key == GLUT_KEY_UP:
        eye[0] += dx * step
        eye[2] += dz * step
        center[0] += dx * step
        center[2] += dz * step
    elif key == GLUT_KEY_DOWN:
        eye[0] -= dx * step
        eye[2] -= dz * step
        center[0] -= dx * step
        center[2] -= dz * step
    elif key == GLUT_KEY_LEFT or key == GLUT_KEY_RIGHT:
        angle = rot if key == GLUT_KEY_RIGHT else -rot
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        new_dx = dx * cos_a - dz * sin_a
        new_dz = dx * sin_a + dz * cos_a
        center[0] = eye[0] + new_dx
        center[2] = eye[2] + new_dz

    glutPostRedisplay()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(WINDOW_WIDTH, WINDOW_HEIGHT)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"Walkable 3D Room")
    initialize()
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutSpecialFunc(special_keys)
    glutMainLoop()

if __name__ == "__main__":
    main()
