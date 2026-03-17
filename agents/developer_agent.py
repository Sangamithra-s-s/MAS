import os
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

from agents.base_agent import BaseAgent
from tools.code_executor import CodeExecutor

class DeveloperAgent(BaseAgent):
    def __init__(self, tools, memory):
        super().__init__(role="Developer", tools=tools, memory=memory)
        self.code_executor = CodeExecutor()
        self.api_key = os.getenv("OPENAI_API_KEY")
        if self.api_key and self.api_key != "your_openai_api_key_here" and OpenAI is not None:
            self.client = OpenAI(api_key=self.api_key)
        else:
            self.client = None

    def reason(self, task, context):
        if not self.client:
            return f"""[MOCK RESULT - Developer]
Code written for task: {task}
Executed successfully in sandbox."""
            
        prompt = f"""
        You are the Developer Agent.
        Task: {task}
        Context: {context}
        
        Write Python code to solve the task. Only output the code inside ```python block.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a top-tier software developer AI. Output only python code blocks."},
                    {"role": "user", "content": prompt}
                ]
            )
            python_code = self._extract_code(response.choices[0].message.content)
            
            # Execute code using the code_executor tool
            execution_result = self.code_executor.execute_python(python_code)
            
            return f"Code Execution Result:\n{execution_result}"
        except Exception as e:
            return f"Error calling LLM: {str(e)}"

    def _extract_code(self, response_text):
        if "```python" in response_text:
            return response_text.split("```python")[1].split("```")[0].strip()
        elif "```" in response_text:
            return response_text.split("```")[1].split("```")[0].strip()
        return response_text.strip()
