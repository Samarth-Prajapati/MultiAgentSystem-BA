from MiniBAAssistant.agents import BaseAgent
from MiniBAAssistant.utils import prompt_loader

class UserStoryAgent(BaseAgent):
    """Generate User Stories from Requirements"""

    def __init__(self):
        super().__init__(
            model_name = "llama3",
            prompt_file = prompt_loader("MiniBAAssistant/prompts/user_story.md")
        )