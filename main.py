import os
from dotenv import load_dotenv

from memory.short_term import ShortTermMemory
from agents.planner_agent import PlannerAgent
from agents.coordinator_agent import CoordinatorAgent
from agents.researcher_agent import ResearcherAgent
from agents.developer_agent import DeveloperAgent
from agents.analyst_agent import AnalystAgent
from agents.critic_agent import CriticAgent
from orchestration.workflow_engine import run_pipeline

def main():
    print("\n" + "="*50)
    print(" Welcome to Multi-Agent Autonomous AI System ")
    print("="*50 + "\n")
    
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your_openai_api_key_here":
        print("WARNING: OPENAI_API_KEY is not set in .env.")
        print("Using Mock LLM Mode. Real API calls will be skipped.\n")
        
    print("[INIT] Starting up memory and agents...\n")
    # Initialize Memory
    memory = ShortTermMemory()
    
    # Initialize Specialists
    researcher = ResearcherAgent(tools=[], memory=memory)
    developer = DeveloperAgent(tools=[], memory=memory)
    analyst = AnalystAgent(tools=[], memory=memory)
    
    agents_map = {
        "Researcher": researcher,
        "Developer": developer,
        "Analyst": analyst
    }
    
    # Initialize Core Agents
    planner = PlannerAgent(tools=[], memory=memory)
    coordinator = CoordinatorAgent(agents=agents_map, memory=memory)
    critic = CriticAgent(tools=[], memory=memory)
    
    # Test Task
    user_goal = "Build a simple weather dashboard with an API."
    context = {"priority": "high", "deadline": "today"}
    
    print(f"[*] User Goal: {user_goal}")
    print(f"[*] Context:   {context}")
    print("\n[*] Starting Workflow Pipeline...\n")
    
    # Run Pipeline (Orchestration Layer)
    # the decompose mock returns a text block, we parse it manually here to simulate a list of tasks
    raw_tasks_block = planner.reason(user_goal, context)
    
    # For simulation, we'll extract tasks by splitting lines
    tasks = [line.strip() for line in raw_tasks_block.split("\n") if line.strip() and "Subtask" in line]
    if not tasks:
        # fallback simple task list if real API isn't returning "Subtask" in its format
        tasks = [f"Task 1 for {user_goal}", f"Task 2 for {user_goal}"]
    
    print(f"[Planner] Generated {len(tasks)} tasks.")
    
    results = []
    for t in tasks:
        print(f"\n--- Assigning Task: {t} ---")
        agent = coordinator.agents.get(coordinator.reason(t, context), researcher)
        print(f"[Coordinator] Selected Specialist: {agent.role}")
        
        result = agent.act(t, context)
        print(f"[{agent.role} Output]:\n{result.strip()[:150]}...")
        
        # QA Step
        review = critic.evaluate(result)
        if review.passed:
            print("[Critic] Result PASSED constraints.")
        else:
            print("[Critic] Result FAILED constraints. (Simulated Retry)")
            # In a real pipeline, we loop refine() here
            
        results.append(result)
    
    print("\n--- Final Aggregated Pipeline Result ---")
    for idx, r in enumerate(results):
        print(f"Phase {idx+1} complete.")
    print("----------------------------------------\n")
    
    print("[*] Memory State after run: " + str(len(memory.get("history") or [])) + " records stored.")

if __name__ == "__main__":
    main()
