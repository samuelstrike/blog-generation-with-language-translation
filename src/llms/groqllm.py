from langchain_groq import ChatGroq
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

class GroqLLM:
    def __init__(self):
        load_dotenv()

    def get_llm(self):
        try:
            os.environ["OPENAI_API_KEY"] = self.groq_api_key=os.getenv("OPENAI_API_KEY")
            llm = ChatOpenAI(api_key=self.groq_api_key, model ="gpt-4o")

            return llm
        except Exception as e:
            raise ValueError("Error occurred with exception: {e}")