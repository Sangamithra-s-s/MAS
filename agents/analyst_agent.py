import os
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from agents.base_agent import BaseAgent

class AnalystAgent(BaseAgent):
    def __init__(self, tools, memory):
        super().__init__(role="Analyst", tools=tools, memory=memory)
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key and self.api_key != "your_openai_api_key_here" and OpenAI is not None:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def reason(self, task, context):
        if not self.client:
            return f"[MOCK RESULT - Analyst]\nAnalyzed data for: {task}\nInsight: Found expected patterns in the data based on context: {context}"
            
        prompt = f"""
        You are the Analyst Agent.
        Task: {task}
        Context: {context}
        
        Please provide a deep analysis and structured report based on the provided information.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a top-tier data analyst AI."},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error calling LLM: {str(e)}"
