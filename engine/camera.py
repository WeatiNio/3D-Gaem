import math
import glfw
import numpy as np

class Camera:
    def __init__(self):
        self.position = np.array([0, 0, 0], dtype=np.float32)
        self.speed = 5
        self.yaw = -90
        self.pitch = 0
        self.sensitivity = 0.1

        self.last_mouse_x = None
        self.last_mouse_y = None

    def handle_input(self, window, dt):
        forward = self.get_forward()
        right = self.get_right()

        if glfw.get_key(window, glfw.KEY_W) == glfw.PRESS:
            self.position += forward * self.speed * dt

        if glfw.get_key(window, glfw.KEY_S) == glfw.PRESS:
            self.position -= forward * self.speed * dt

        if glfw.get_key(window, glfw.KEY_A) == glfw.PRESS:
            self.position -= right * self.speed * dt

        if glfw.get_key(window, glfw.KEY_D) == glfw.PRESS:
            self.position += right * self.speed * dt

        if glfw.get_key(window, glfw.KEY_SPACE) == glfw.PRESS:
            self.position[1] += self.speed * dt

        if glfw.get_key(window, glfw.KEY_LEFT_SHIFT) == glfw.PRESS:
            self.position[1] -= self.speed * dt

    def handle_mouse(self, window):
        mouse_x, mouse_y = glfw.get_cursor_pos(window)

        if self.last_mouse_x is None:
            self.last_mouse_x = mouse_x
            self.last_mouse_y = mouse_y
            return

        x_offset = mouse_x - self.last_mouse_x
        y_offset = self.last_mouse_y - mouse_y

        self.last_mouse_x = mouse_x
        self.last_mouse_y = mouse_y

        self.yaw += x_offset * self.sensitivity
        self.pitch += y_offset * self.sensitivity
        self.pitch = max(-89, min(89, self.pitch))

    def get_direction(self):
        yaw = math.radians(self.yaw)
        pitch = math.radians(self.pitch)

        direction = np.array([
            math.cos(yaw) * math.cos(pitch),
            math.sin(pitch),
            math.sin(yaw) * math.cos(pitch)
        ], dtype=np.float32)

        return direction

    def normalise(self, vector):
        return vector / np.linalg.norm(vector)

    def get_view_matrix(self):
        direction = self.get_direction()

        world_up = np.array([0, 1, 0], dtype=np.float32)

        right = self.normalise(np.cross(direction, world_up))
        up = np.cross(right, direction)

        return np.array([
            [right[0], right[1], right[2], -np.dot(right, self.position)],
            [up[0], up[1], up[2], -np.dot(up, self.position)],
            [-direction[0], -direction[1], -direction[2], np.dot(direction, self.position)],
            [0, 0, 0, 1]
        ], dtype=np.float32)

    def get_right(self):
        direction = self.get_direction()
        world_up = np.array([0, 1, 0], dtype=np.float32)

        return self.normalise(np.cross(direction, world_up))

    def get_forward(self):
        yaw = math.radians(self.yaw)

        return np.array([
            math.cos(yaw),
            0,
            math.sin(yaw)
        ], dtype=np.float32)