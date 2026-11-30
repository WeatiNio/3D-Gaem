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

        if not self.window:
            glfw.terminate()
            raise Exception("Window could not be created")

        glfw.make_context_current(self.window)

    def should_close(self):
        return glfw.window_should_close(self.window)

    def update(self):
        glfw.poll_events()
        glfw.swap_buffers(self.window)

    def close(self):
        glfw.terminate()