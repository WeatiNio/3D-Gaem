from engine.window import Window
from engine.renderer import Renderer

window = Window(800, 600, "3D Gaem")
renderer = Renderer()

while not window.should_close():
    window.update()
    renderer.render()

window.close()