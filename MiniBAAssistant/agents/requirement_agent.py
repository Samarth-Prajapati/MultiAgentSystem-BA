from MiniBAAssistant.agents import BaseAgent
from MiniBAAssistant.utils import prompt_loader

class RequirementAgent(BaseAgent):
    """Extract Functional & Non-Functional Requirements"""

    def __init__(self):
        super().__init__(
            model_name = "llama3",
            prompt_file = prompt_loader("MiniBAAssistant/prompts/requirements.md")
        )