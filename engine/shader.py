from OpenGL.GL import *

class Shader:
    def __init__(self, vertex_path, fragment_path):
        self.vertex_source = self.load_source(vertex_path)
        self.fragment_source = self.load_source(fragment_path)

        self.vertex_shader = self.compile_shader(
            self.vertex_source,
            GL_VERTEX_SHADER
        )
        self.fragment_shader = self.compile_shader(
            self.fragment_source,
            GL_FRAGMENT_SHADER
        )

        self.program = self.create_program()

        glDeleteShader(self.vertex_shader)
        glDeleteShader(self.fragment_shader)

    def load_source(self, path):
        with open(path, "r") as file:
            return file.read()

    def compile_shader(self, source, shader_type):
        shader = glCreateShader(shader_type)

        glShaderSource(shader, source)
        glCompileShader(shader)

        if not glGetShaderiv(shader, GL_COMPILE_STATUS):
            error = glGetShaderInfoLog(shader)
            raise Exception(f"Shader compilation failed: {error}")

        return shader

    def create_program(self):
        program = glCreateProgram()

        glAttachShader(program, self.vertex_shader)
        glAttachShader(program, self.fragment_shader)

        glLinkProgram(program)

        if not glGetProgramiv(program, GL_LINK_STATUS):
            error = glGetProgramInfoLog(program)
            raise Exception(f"Shader linking failed: {error}")

        return program