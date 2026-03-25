from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.chat_models import ChatOllama

class BaseAgent:
    """Base Agent class for all agents"""

    def __init__(self, model_name: str, prompt_file: str):
        self.llm = ChatOllama(
            model = model_name
        )
        self.prompt_template = ChatPromptTemplate.from_template(prompt_file)
        self.parser = StrOutputParser()

    def run(self, input_text: str) -> str:
        """
        Running the Agent
        Parameters
        ----------
        input_text - input text to be processed

        Returns - output text from the agent
        -------
        """
        
        chain = self.prompt_template | self.llm | self.parser
        return chain.invoke(
            {
                "input": input_text
            }
        )