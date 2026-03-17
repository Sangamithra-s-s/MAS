from agents.planner_agent import PlannerAgent
from memory.short_term import ShortTermMemory

def test_planner_agent_mock():
    # Because we don't have api key injected here, it defaults to mock.
    memory = ShortTermMemory()
    planner = PlannerAgent(tools=[], memory=memory)
    
    result = planner.act("Test Goal", {})
    assert "MOCK RESULT" in result
    assert "Test Goal" in result
