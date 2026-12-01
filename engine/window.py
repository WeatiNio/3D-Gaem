import glfw

class Window:
    def __init__(self, width, height, title):
        if not glfw.init():
            raise Exception("GLFW could not be initialised")

        self.window = glfw.create_window(
            width,
            height,
            title,
            None,
            None
        )
        self.width = width
        self.height = height

        if not self.window:
            glfw.terminate()
            raise Exception("Window could not be created")

        glfw.make_context_current(self.window)
        glfw.swap_interval(1)

        glfw.set_input_mode(self.window, glfw.CURSOR, glfw.CURSOR_DISABLED)

    def should_close(self):
        return glfw.window_should_close(self.window)

    def get_size(self):
        return glfw.get_framebuffer_size(self.window)

    def update(self, fps):
        glfw.poll_events()
        glfw.swap_buffers(self.window)
        glfw.set_window_title(self.window, f"3D Gaem | {fps}FPS")

    def close(self):
        glfw.terminate()