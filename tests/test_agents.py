import pytest
from agents.coordinator_agent import CoordinatorAgent
from memory.short_term import ShortTermMemory
from agents.researcher_agent import ResearcherAgent

def test_coordinator_routing():
    memory = ShortTermMemory()
    researcher = ResearcherAgent(tools=[], memory=memory)
    
    agents = {"Researcher": researcher}
    coordinator = CoordinatorAgent(agents=agents, memory=memory)
    
    assert coordinator.reason("Search for documentation", {}) == "Researcher"
    assert coordinator.reason("Write python code", {}) == "Developer"
