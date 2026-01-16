import os
from typing import Type, TypeVar, Any
import instructor
from openai import OpenAI
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

T = TypeVar("T", bound=BaseModel)

class LLMExtractor:
    def __init__(self, api_key: str = None, model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API Key is required")
        
        self.client = instructor.from_openai(OpenAI(api_key=self.api_key))
        self.model = model

    def extract(self, content: str, schema: Type[T]) -> T:
        """
        Extracts structured data from the provided content based on the Pydantic schema.
        """
        return self.client.chat.completions.create(
            model=self.model,
            response_model=schema,
            messages=[
                {
                    "role": "system", 
                    "content": "You are an intelligent data extraction agent. Extract the following information from the provided text content. Be precise."
                },
                {"role": "user", "content": content},
            ],
        )
