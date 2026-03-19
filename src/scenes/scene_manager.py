

class SceneManager:
    def __init__(self):
        self._scenes = []

    def push(self, scene):
        self._scenes.append(scene)

    def pop(self):
        if self._scenes:
            return self._scenes.pop()

        return None

    def current(self):
        if self._scenes:
            return self._scenes[-1]
        
        return None
            
    def replace(self, scene):
        if self._scenes:
            self._scenes.pop()
            
        self._scenes.append(scene)
    
    def previous_scene(self):
        if len(self._scenes) >= 2:
            return self._scenes[-2]
        return None
    
    def clear(self):
        self._scenes.clear()