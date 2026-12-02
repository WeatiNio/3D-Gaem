import ctypes
import numpy as np

from OpenGL.GL import *

class Mesh:
    def __init__(self, vertices, indices, transform):
        self.vertices = np.array(vertices, dtype=np.float32)
        self.indices = np.array(indices, dtype=np.uint32)
        self.transform = np.array(transform, dtype=np.float32)

        self.VAO = None
        self.VBO = None
        self.EBO = None

        self.index_count = len(self.indices)

    def upload(self):
        self.VAO = glGenVertexArrays(1)
        self.VBO = glGenBuffers(1)
        self.EBO = glGenBuffers(1)

        glBindVertexArray(self.VAO)

        glBindBuffer(GL_ARRAY_BUFFER, self.VBO)
        glBufferData(
            GL_ARRAY_BUFFER,
            self.vertices.nbytes,
            self.vertices,
            GL_STATIC_DRAW
        )

        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self.EBO)
        glBufferData(
            GL_ELEMENT_ARRAY_BUFFER,
            self.indices.nbytes,
            self.indices,
            GL_STATIC_DRAW
        )

        glVertexAttribPointer(

            0, 3, GL_FLOAT, GL_FALSE,
            6 * 4, ctypes.c_void_p(0)
        )
        glEnableVertexAttribArray(0)

        glVertexAttribPointer(
            1, 3, GL_FLOAT, GL_FALSE,
            6 * 4, ctypes.c_void_p(3 * 4)
        )
        glEnableVertexAttribArray(1)

        glBindVertexArray(0)

    def draw(self):
        glBindVertexArray(self.VAO)

        glDrawElements(
            GL_TRIANGLES,
            self.index_count,
            GL_UNSIGNED_INT,
            None
        )

        glBindVertexArray(0)