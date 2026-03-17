class BaseAgent:
    def __init__(self, role, tools, memory):
        self.role   = role
        self.tools  = tools      # list of tool functions
        self.memory = memory     # memory store reference

    def act(self, task, context):
        plan   = self.reason(task, context)  # LLM call
        result = self.use_tools(plan)        # run tools
        if hasattr(self.memory, 'store_result'):
            self.memory.store_result(result) # save output
        return result

    def reason(self, task, context):
        # Override in each specialist — call LLM with role prompt
        raise NotImplementedError
        
    def use_tools(self, plan):
        # Placeholder for tool execution logic
        return plan
