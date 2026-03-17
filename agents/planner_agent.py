import os
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from agents.base_agent import BaseAgent

class PlannerAgent(BaseAgent):
    def __init__(self, tools, memory):
        super().__init__(role="Planner", tools=tools, memory=memory)
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key and self.api_key != "your_openai_api_key_here" and OpenAI is not None:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def reason(self, task, context):
        if not self.client:
            return self._mock_reason(task, context)
            
        prompt = f"""
        You are the Planner Agent. Your job is to decompose the following user goal into a simple subtask list.
        User Goal: {task}
        Context: {context}
        
        Output a structured list of tasks.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a top-tier project planner AI."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error calling LLM: {str(e)}"

    def _mock_reason(self, task, context):
        return f"""
        [MOCK RESULT - Set OPENAI_API_KEY in .env for real output]
        Task breakdown for: {task}
        1. Setup Subtask: Initialize project repository and install frontend dependencies.
        2. API Subtask: Integrate external weather API (e.g. OpenWeatherMap).
        3. UI Subtask: Create React/Vue dashboard components to display temperature and forecast.
        4. Deployment Subtask: Write tests and deploy to Vercel/Netlify.
        
        Notes based on Context:
        - Priority: {context.get('priority')}
        - Deadline: {context.get('deadline')}
        """
