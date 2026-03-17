from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import uvicorn
import os

from memory.short_term import ShortTermMemory
from agents.planner_agent import PlannerAgent
from agents.coordinator_agent import CoordinatorAgent
from agents.researcher_agent import ResearcherAgent
from agents.developer_agent import DeveloperAgent
from agents.analyst_agent import AnalystAgent

app = FastAPI(title="Multi-Agent System API", version="1.0")

HTML_CONTENT = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Multi-Agent Autonomous System</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root { --bg: #0f172a; --text: #e2e8f0; --accent: #3b82f6; --card: #1e293b; --secondary: #10b981; }
        body { font-family: 'Inter', system-ui, sans-serif; background: var(--bg); color: var(--text); padding: 2rem; max-width: 900px; margin: 0 auto; line-height: 1.6; }
        h1 { font-size: 2.5rem; text-align: center; margin-bottom: 2rem; background: linear-gradient(to right, #60a5fa, #a78bfa); -webkit-background-clip: text; color: transparent; }
        .card { background: var(--card); padding: 2rem; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); }
        .form-group { margin-bottom: 1.5rem; }
        label { display: block; margin-bottom: 0.5rem; font-weight: 500; color: #94a3b8; }
        input, select { box-sizing: border-box; width: 100%; padding: 0.75rem; border-radius: 6px; border: 1px solid #334155; background: #0f172a; color: white; margin-bottom: 1rem; font-family: 'Inter', sans-serif;}
        input:focus, select:focus { outline: none; border-color: var(--accent); }
        button { width: 100%; padding: 1rem; background: var(--accent); color: white; border: none; border-radius: 6px; font-weight: 600; font-size: 1.1rem; cursor: pointer; transition: opacity 0.2s; display: flex; justify-content: center; align-items: center; gap: 10px; }
        button:hover { opacity: 0.9; }
        button:disabled { background: #475569; cursor: not-allowed; }
        #results { margin-top: 2rem; }
        .task-card { background: #334155; padding: 1.5rem; border-radius: 8px; margin-bottom: 1rem; border-left: 4px solid var(--accent); }
        .task-tag { display: inline-block; padding: 0.25rem 0.75rem; background: rgba(59, 130, 246, 0.1); color: #60a5fa; border-radius: 99px; font-size: 0.875rem; margin-bottom: 1rem; border: 1px solid rgba(59, 130, 246, 0.2); }
        .task-agent { color: var(--secondary); font-weight: 600; margin-left: 0.5rem; text-transform: uppercase; letter-spacing: 0.5px; }
        pre { background: #0f172a; padding: 1rem; border-radius: 6px; overflow-x: auto; font-size: 0.9rem; border: 1px solid #1e293b; color: #cbd5e1; }
        .loader { display: none; margin: 0; border: 3px solid rgba(255,255,255,0.3); border-top: 3px solid white; border-radius: 50%; width: 20px; height: 20px; animation: spin 1s linear infinite; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
    </style>
</head>
<body>
    <h1>Multi-Agent Coordinator</h1>
    <div class="card">
        <form id="masForm">
            <div class="form-group">
                <label>Goal / User Request</label>
                <input type="text" id="goal" placeholder="e.g. Build a simple weather dashboard with an API" required value="Build a simple weather dashboard with an API">
            </div>
            <div style="display: flex; gap: 1rem;">
                <div class="form-group" style="flex: 1;">
                    <label>Priority</label>
                    <select id="priority">
                        <option value="high">High</option>
                        <option value="normal" selected>Normal</option>
                        <option value="low">Low</option>
                    </select>
                </div>
                <div class="form-group" style="flex: 1;">
                    <label>Deadline</label>
                    <input type="text" id="deadline" value="today">
                </div>
            </div>
            <button type="submit" id="submitBtn">Deploy Agents <div class="loader" id="loader"></div></button>
        </form>
    </div>

    <div id="results"></div>

    <script>
        document.getElementById('masForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const btn = document.getElementById('submitBtn');
            const loader = document.getElementById('loader');
            const resultsDiv = document.getElementById('results');
            
            btn.disabled = true;
            loader.style.display = 'block';
            resultsDiv.innerHTML = '<p style="text-align: center; color: #94a3b8; margin-top: 2rem;">Agents are collaborating... Please wait.</p>';

            try {
                const response = await fetch('/run', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        goal: document.getElementById('goal').value,
                        priority: document.getElementById('priority').value,
                        deadline: document.getElementById('deadline').value
                    })
                });
                const data = await response.json();
                
                if (data.status === 'success') {
                    let html = `<h2 style="margin-bottom: 1rem;">Execution Report (${data.tasks_executed} tasks)</h2>`;
                    data.results.forEach((res, i) => {
                        html += `
                            <div class="task-card">
                                <h3>Step ${i + 1}</h3>
                                <div><span class="task-tag">Assigned to: <span class="task-agent">${res.agent}</span></span></div>
                                <p style="margin-bottom: 0.5rem; font-weight: 500; font-size: 1.1rem; color: #f8fafc;">Task: ${res.task}</p>
                                <pre>${res.result}</pre>
                            </div>
                        `;
                    });
                    resultsDiv.innerHTML = html;
                } else {
                    resultsDiv.innerHTML = `<div class="task-card" style="border-left-color: #ef4444;"><h3>Error</h3><pre>${JSON.stringify(data, null, 2)}</pre></div>`;
                }
            } catch (err) {
                resultsDiv.innerHTML = `<div class="task-card" style="border-left-color: #ef4444;"><h3>Connection Error</h3><p>${err.message}</p></div>`;
            } finally {
                btn.disabled = false;
                loader.style.display = 'none';
            }
        });
    </script>
</body>
</html>
"""

@app.get("/")
def home():
    return HTMLResponse(content=HTML_CONTENT)


class RunRequest(BaseModel):
    goal: str
    priority: str = "normal"
    deadline: str = "none"

@app.post("/run")
def run_pipeline_api(request: RunRequest):
    try:
        memory = ShortTermMemory()
        planner = PlannerAgent(tools=[], memory=memory)
        agents_map = {
            "Researcher": ResearcherAgent(tools=[], memory=memory),
            "Developer": DeveloperAgent(tools=[], memory=memory),
            "Analyst": AnalystAgent(tools=[], memory=memory)
        }
        coordinator = CoordinatorAgent(agents=agents_map, memory=memory)
        
        context = {"priority": request.priority, "deadline": request.deadline}
        
        # Simplified pipeline execution
        raw_tasks_block = planner.reason(request.goal, context)
        tasks = [line.strip() for line in raw_tasks_block.split("\n") if line.strip() and "Subtask" in line]
        if not tasks:
            tasks = [f"Task 1 for {request.goal}"]
            
        results = []
        for t in tasks:
            agent = coordinator.agents.get(coordinator.reason(t, context), agents_map["Researcher"])
            result = agent.act(t, context)
            results.append({"task": t, "agent": agent.role, "result": result})
            
        return {
            "status": "success",
            "goal": request.goal,
            "tasks_executed": len(tasks),
            "results": results,
            "memory_stored": len(memory.get("history") or [])
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
