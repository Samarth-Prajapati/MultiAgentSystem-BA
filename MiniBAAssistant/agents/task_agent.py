from MiniBAAssistant.agents import BaseAgent
from MiniBAAssistant.utils import prompt_loader

class TaskAgent(BaseAgent):
    """Generate Tasks from User Stories"""

    def __init__(self):
        super().__init__(
            model_name = "llama3",
            prompt_file = prompt_loader("MiniBAAssistant/prompts/task.md")
        )