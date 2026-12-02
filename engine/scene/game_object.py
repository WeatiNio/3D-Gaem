class GameObject:
    def __init__(self, model):
        self.model = model

        self.position = [0, 0, 0]
        self.rotation = [0, 0, 0]
        self.scale = [1, 1, 1]