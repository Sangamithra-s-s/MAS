from agents.base_agent import BaseAgent

class CoordinatorAgent(BaseAgent):
    def __init__(self, agents, memory):
        super().__init__(role="Coordinator", tools=[], memory=memory)
        self.agents = agents # Dictionary of available agents

    def reason(self, task, context):
        # In a real system, the Coordinator would use an LLM or logic 
        # to determine the best agent for the task.
        # Here we mock this routing for simplicity.
        
        task_lower = task.lower()
        if "research" in task_lower or "search" in task_lower:
            return "Researcher"
        if "code" in task_lower or "build" in task_lower:
            return "Developer"
        if "data" in task_lower or "analyze" in task_lower:
            return "Analyst"
            
        return "Researcher" # Default fallback
        
    def act(self, task, context):
        assigned_agent_name = self.reason(task, context)
        print(f"[Coordinator] Assigning task '{task}' to {assigned_agent_name}")
        
        assigned_agent = self.agents.get(assigned_agent_name)
        if not assigned_agent:
            return f"Error: Agent {assigned_agent_name} not found."
            
        result = assigned_agent.act(task, context)
        
        # Save aggregate/coordination result
        if hasattr(self.memory, 'store_result'):
            self.memory.store_result(f"Task coordinated: {task} -> {assigned_agent_name}")
            
        return result
