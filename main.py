import glfw

from engine.window import Window
from engine.renderer import Renderer
from OpenGL.GL import *

window = Window(800, 600, "3D Gaem")
renderer = Renderer(window)

while not window.should_close():
    window.update()

    width, height = glfw.get_framebuffer_size(window.window)
    glViewport(0, 0, width, height)

    renderer.render()

window.close()