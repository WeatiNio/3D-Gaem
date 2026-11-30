import ctypes
import numpy as np

from engine.shader import Shader
from OpenGL.GL import *

class Renderer:
    def __init__(self):
        self.shader = Shader(
            "shaders/vertex.glsl",
            "shaders/fragment.glsl"
        )
        self.vertices = np.array([
            -0.5, -0.5, 0.0,
             0.5, -0.5, 0.0,
             0.0,  0.5, 0.0
        ], dtype=np.float32)

        self.VAO = glGenVertexArrays(1)
        glBindVertexArray(self.VAO)

        self.VBO = glGenBuffers(1)
        glBindBuffer(GL_ARRAY_BUFFER, self.VBO)

        glBufferData(
            GL_ARRAY_BUFFER,
            self.vertices.nbytes,
            self.vertices,
            GL_STATIC_DRAW
        )

        glVertexAttribPointer(
            0,
            3,
            GL_FLOAT,
            GL_FALSE,
            3 * ctypes.sizeof(ctypes.c_float),
            ctypes.c_void_p(0)
        )

        glEnableVertexAttribArray(0)

    def render(self):
        glClear(GL_COLOR_BUFFER_BIT)

        glUseProgram(self.shader.program)
        
        glBindVertexArray(self.VAO)
        glDrawArrays(GL_TRIANGLES, 0, 3)