class ShortTermMemory:
    def __init__(self):
        self.store_dict = {}
        
    def store(self, key, value):
        self.store_dict[key] = value
        
    def get(self, key):
        return self.store_dict.get(key)
        
    def store_result(self, result):
        if "history" not in self.store_dict:
            self.store_dict["history"] = []
        self.store_dict["history"].append(result)
