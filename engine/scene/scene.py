from engine.scene.game_object import GameObject

class Scene:
    def __init__(self):
        self.objects = []

    def add_object(self, model):
        game_object = GameObject(model)
        self.objects.append(game_object)

        return game_object