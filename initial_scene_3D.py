from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
from PIL import Image

WINDOW_WIDTH, WINDOW_HEIGHT = 1500, 700

NEAR, FAR = 50, 1000.0

PROJECTION = "parallel"


def initialize(bg_color=(0.0, 0.0, 0.0, 1.0)):
    glEnable(GL_DEPTH_TEST)
    glClearColor(*bg_color)
    glLoadIdentity()
    glMatrixMode(GL_MODELVIEW)

def set_projection(projection, aspect=1.0):
    global PROJECTION
    PROJECTION = projection

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    if projection == "parallel":
        glOrtho(-WINDOW_WIDTH / 2 , WINDOW_WIDTH / 2,
                -WINDOW_HEIGHT / 2, WINDOW_HEIGHT / 2,
                -FAR, FAR)
    elif projection == "perspective":
        gluPerspective(120.0, aspect, NEAR, FAR)
        #glFrustum(-200 , 200, -200, 200, NEAR, FAR)


def set_camera(eye, center, up):
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()
    gluLookAt(*eye, *center, *up)


def lighting():
    glEnable(GL_NORMALIZE)

    # FOR TRANSPARENT OBJECTS. CHANGE ALPHA VALUE IN MATERIAL
    # glEnable(GL_BLEND)
    # glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)

    light_ambient = [0.2, 0.2, 0.2, 1.0]
    light_diffuse = [0.5, 0.5, 0.5, 1.0]
    light_specular = [1.0, 1.0, 1.0, 1.0]
    light_poisiton = [1.0, 1.0, 1.0, 0.0] # x, y, z, and inifinity = 0.0?
    zero = [0.0, 0.0, 0.0, 0.0]

    glLightfv(GL_LIGHT0, GL_AMBIENT, light_ambient)
    glLightfv(GL_LIGHT0, GL_DIFFUSE, light_diffuse)
    glLightfv(GL_LIGHT0, GL_SPECULAR, light_specular)

    glPushMatrix()
    glLoadIdentity()
    glLightfv(GL_LIGHT0, GL_POSITION, light_poisiton)
    glPopMatrix()

    glEnable(GL_COLOR_MATERIAL)

def reshape(w, h):
    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    aspect_ratio = w / h if h != 0 else 1.0
    set_projection(PROJECTION, aspect_ratio)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()


def drawPrincipleAxes():

    glLineWidth(3)
    glBegin(GL_LINES)

    # X Axis (Red)
    glColor3f(0.5, 0, 0.0)
    glVertex3f(-WINDOW_WIDTH, 0.0, 0.0)
    glVertex3f(0, 0.0, 0.0)
    glColor3f(1.0, 0.0, 0.0)
    glVertex3f(0, 0.0, 0.0)
    glVertex3f(WINDOW_WIDTH, 0.0, 0.0)

    # Y Axis (Green)
    glColor3f(0.0, 0.5, 0.0)
    glVertex3f(0.0, -20*WINDOW_WIDTH, 0.0)
    glVertex3f(0, 0.0, 0.0)
    glColor3f(0.0, 1.0, 0.0)
    glVertex3f(0, 0.0, 0.0)
    glVertex3f(0.0, WINDOW_WIDTH, 0.0)

    # Z Axis (Blue)
    glColor3f(0.0, 0.0, 0.5)
    glVertex3f(0.0, 0.0, -30*WINDOW_WIDTH)
    glVertex3f(0, 0.0, 0.0)
    glColor3f(0.0, 0.0, 1.0)
    glVertex3f(0, 0.0, 0.0)
    glVertex3f(0.0, 0.0, 30*WINDOW_WIDTH)

    glEnd()

def load_texture_image(path):
    # Load image using Pillow
    image = Image.open(path)
    image = image.transpose(Image.FLIP_TOP_BOTTOM)  # OpenGL expects the texture flipped
    img_data = image.convert("RGBA").tobytes()

    # Generate a texture ID and bind it
    texture_id = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, texture_id)

    # Upload texture data
    glTexImage2D(GL_TEXTURE_2D, 0, GL_RGBA, image.width, image.height, 0,
                 GL_RGBA, GL_UNSIGNED_BYTE, img_data)

    # Set texture parameters
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)