import time
import math
import glfw

from engine.scene.model_loader import load_model
from engine.core.window import Window
from engine.core.renderer import Renderer
from collections import deque
from OpenGL.GL import *

window = Window(800, 600, "3D Gaem | Loading...")
renderer = Renderer(window)

renderer.meshes = load_model("scenes/test-scene.fbx")

for mesh in renderer.meshes:
    mesh.upload()

fps = 0

last_frame = time.perf_counter()
frame_times = deque(maxlen=60)

while not window.should_close():
    current_frame = time.perf_counter()
    dt = current_frame - last_frame
    last_frame = current_frame

    if dt > 0:
        frame_times.append(dt)
        fps = math.floor(len(frame_times) / sum(frame_times))
    else:
        frame_times.append(0)
        fps = 0

    window.update(fps)

    width, height = glfw.get_framebuffer_size(window.window)
    glViewport(0, 0, width, height)

    renderer.render(dt)

window.close()