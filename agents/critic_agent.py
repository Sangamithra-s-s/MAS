from agents.base_agent import BaseAgent

class CriticAgent(BaseAgent):
    def __init__(self, tools, memory):
        super().__init__(role="Critic", tools=tools, memory=memory)

    def evaluate(self, result):
        # Mock evaluation logic
        # In reality, this would use LLM to validate the result against constraints
        passed = "error" not in result.lower()
        
        feedback = "Looks good, meets criteria." if passed else "Issues detected. Needs revision."
        
        return CriticReview(passed=passed, feedback=feedback)

class CriticReview:
    def __init__(self, passed, feedback):
        self.passed = passed
        self.feedback = feedback
