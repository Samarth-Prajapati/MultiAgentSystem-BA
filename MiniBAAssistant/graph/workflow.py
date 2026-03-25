from langgraph.graph import StateGraph
from typing import TypedDict
from MiniBAAssistant.agents import RequirementAgent, UserStoryAgent, TaskAgent

class GraphState(TypedDict):
    input: str
    requirements: str
    user_stories: str
    tasks: str

reqirement_agent = RequirementAgent()
user_story_agent = UserStoryAgent()
task_agent = TaskAgent()

def requirement_node(state: GraphState):
    """Generate Requirements from Input"""

    return {
        "requirements": reqirement_agent.run(state["input"])
    }

def story_node(state: GraphState):
    """Generate User Stories from Requirements"""

    return {
        "user_stories": user_story_agent.run(state["requirements"])
    }

def task_node(state: GraphState):
    """Generate Tasks from User Stories"""

    return {
        "tasks": task_agent.run(state["user_stories"])
    }

def build_graph():
    """Build the Graph"""
    
    graph = StateGraph(GraphState)

    graph.add_node("requirements", requirement_node)
    graph.add_node("stories", story_node)
    graph.add_node("tasks", task_node)

    graph.set_entry_point("requirements")

    graph.add_edge("requirements", "stories")
    graph.add_edge("stories", "tasks")

    return graph.compile()