import os
import subprocess

class CodeExecutor:
    def __init__(self, sandbox_dir="sandbox"):
        self.sandbox_dir = sandbox_dir
        if not os.path.exists(self.sandbox_dir):
            os.makedirs(self.sandbox_dir)

    def execute_python(self, code, filename="script.py"):
        filepath = os.path.join(self.sandbox_dir, filename)
        try:
            with open(filepath, 'w') as f:
                f.write(code)
                
            # Run code safely via subprocess
            # In production, this should be a docker container
            result = subprocess.run(
                ["python", filepath],
                capture_output=True,
                text=True,
                timeout=10 # Basic timeout safety
            )
            
            output = result.stdout
            if result.stderr:
                output += f"\nERROR:\n{result.stderr}"
            return output
        except subprocess.TimeoutExpired:
            return "Execution timed out after 10 seconds."
        except Exception as e:
            return f"Error executing code: {str(e)}"
