import json
import os

class SharedState:
    def __init__(self, state_file="shared_state.json"):
        self.state_file = state_file
        self._load()

    def _load(self):
        if os.path.exists(self.state_file):
            with open(self.state_file, 'r') as f:
                self.state = json.load(f)
        else:
            self.state = {}
            
    def _save(self):
        with open(self.state_file, 'w') as f:
            json.dump(self.state, f, indent=4)
            
    def get(self, key):
        return self.state.get(key)
        
    def set(self, key, value):
        self.state[key] = value
        self._save()
        
    def update(self, new_data):
        self.state.update(new_data)
        self._save()
