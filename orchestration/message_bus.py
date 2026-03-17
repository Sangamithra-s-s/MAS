from collections import defaultdict

class MessageBus:
    def __init__(self):
        self.queue = defaultdict(list)

    def send(self, from_agent, to_agent, task, context):
        msg = {
            "from": from_agent, 
            "to": to_agent,
            "task": task, 
            "context": context
        }
        self.queue[to_agent].append(msg)
        return msg

    def receive(self, agent_name):
        if self.queue[agent_name]:
            return self.queue[agent_name].pop(0)
        return None
