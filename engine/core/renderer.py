import math
import glfw
import ctypes
import numpy as np

from engine.graphics.shader import Shader
from engine.camera import Camera
from OpenGL.GL import *

class Renderer:
    def __init__(self, window):
        self.window = window
        self.shader = Shader(
            "shaders/vertex.glsl",
            "shaders/fragment.glsl"
        )
        self.vertices = np.array([
            # front face (normal: 0, 0, 1)
            -0.5, -0.5,  0.5,  0, 0, 1,
            0.5, -0.5,  0.5,  0, 0, 1,
            0.5,  0.5,  0.5,  0, 0, 1,
            -0.5,  0.5,  0.5,  0, 0, 1,

            # back face (normal: 0, 0, -1)
            -0.5, -0.5, -0.5,  0, 0, -1,
            0.5, -0.5, -0.5,  0, 0, -1,
            0.5,  0.5, -0.5,  0, 0, -1,
            -0.5,  0.5, -0.5,  0, 0, -1,

            # left face (normal: -1, 0, 0)
            -0.5, -0.5, -0.5, -1, 0, 0,
            -0.5, -0.5,  0.5, -1, 0, 0,
            -0.5,  0.5,  0.5, -1, 0, 0,
            -0.5,  0.5, -0.5, -1, 0, 0,

            # right face (normal: 1, 0, 0)
            0.5, -0.5, -0.5,  1, 0, 0,
            0.5, -0.5,  0.5,  1, 0, 0,
            0.5,  0.5,  0.5,  1, 0, 0,
            0.5,  0.5, -0.5,  1, 0, 0,

            # top face (normal: 0, 1, 0)
            -0.5,  0.5,  0.5,  0, 1, 0,
            0.5,  0.5,  0.5,  0, 1, 0,
            0.5,  0.5, -0.5,  0, 1, 0,
            -0.5,  0.5, -0.5,  0, 1, 0,

            # bottom face (normal: 0, -1, 0)
            -0.5, -0.5,  0.5,  0, -1, 0,
            0.5, -0.5,  0.5,  0, -1, 0,
            0.5, -0.5, -0.5,  0, -1, 0,
            -0.5, -0.5, -0.5,  0, -1, 0
        ], dtype=np.float32)
        self.indices = np.array([
            0, 1, 2, 2, 3, 0,       # front
            4, 5, 6, 6, 7, 4,       # back
            8, 9, 10, 10, 11, 8,    # left
            12, 13, 14, 14, 15, 12, # right
            16, 17, 18, 18, 19, 16, # top
            20, 21, 22, 22, 23, 20  # bottom
        ], dtype=np.uint32)
        self.model_matrix = np.identity(4, dtype=np.float32)
        self.rotation = 0
        self.rotation_x = 0

        self.fov = 70
        self.near = 0.1
        self.far = 100

        self.camera = Camera()

        self.meshes = []

        glEnable(GL_DEPTH_TEST)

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

        self.EBO = glGenBuffers(1)
        glBindBuffer(GL_ELEMENT_ARRAY_BUFFER, self.EBO)

        glBufferData(
            GL_ELEMENT_ARRAY_BUFFER,
            self.indices.nbytes,
            self.indices,
            GL_STATIC_DRAW
        )

        glVertexAttribPointer(
            0,
            3,
            GL_FLOAT,
            GL_FALSE,
            6 * ctypes.sizeof(ctypes.c_float),
            ctypes.c_void_p(0)
        )
        glEnableVertexAttribArray(0)

        glVertexAttribPointer(
            1,
            3,
            GL_FLOAT,
            GL_FALSE,
            6 * ctypes.sizeof(ctypes.c_float),
            ctypes.c_void_p(3 * ctypes.sizeof(ctypes.c_float))
        )
        glEnableVertexAttribArray(1)

    def create_projection(self, fov, aspect, near, far):
        fov_rad = math.radians(fov)

        scale = 1 / math.tan(fov_rad / 2)

        return np.array([
            [scale / aspect, 0, 0, 0],
            [0, scale, 0, 0],
            [0, 0, -(far + near) / (far - near),
             -(2 * far * near) / (far - near)],
            [0, 0, -1, 0]
        ], dtype=np.float32)

    def render(self, dt):
        glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

        self.camera.handle_input(self.window.window, dt)
        self.camera.handle_mouse(self.window.window)

        self.rotation += 0.003
        self.rotation_x += 0.0015
        c = math.cos(self.rotation)
        s = math.sin(self.rotation)

        rotation_y = np.array([
            [c, 0, s, 0],
            [0, 1, 0, 0],
            [-s, 0, c, 0],
            [0, 0, 0, 1]
        ], dtype=np.float32)

        cx = math.cos(self.rotation_x)
        sx = math.sin(self.rotation_x)

        rotation_x = np.array([
            [1, 0, 0, 0],
            [0, cx, -sx, 0],
            [0, sx, cx, 0],
            [0, 0, 0, 1]
        ], dtype=np.float32)

        self.model_matrix = rotation_x @ rotation_y
        self.model_matrix[2, 3] = -3

        glUseProgram(self.shader.program)
        self.shader.set_uniform("model", self.model_matrix)
        self.shader.set_uniform(
            "object_colour",
            (1, 1, 1, 1)
        )

        width, height = glfw.get_framebuffer_size(self.window.window)
        if height > 0:
            aspect = width / height

            projection = self.create_projection(
                self.fov,
                aspect,
                self.near,
                self.far
            )

            self.shader.set_uniform("projection", projection)

            view = self.camera.get_view_matrix()
            self.shader.set_uniform("view", view)

        for mesh in self.meshes:
            self.shader.set_uniform("model", mesh.transform)
            mesh.draw()