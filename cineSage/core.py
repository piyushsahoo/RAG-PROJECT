from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
from pydantic import BaseModel
from typing import List, Optional
from langchain_core.output_parsers import PydanticOutputParser

model = ChatMistralAI(model="mistral-small-2506")

# Movie schema
class Movie(BaseModel):
    title: str
    release_year: Optional[int]
    genre: List[str]
    director: Optional[str]
    cast: List[str]
    rating: Optional[float]
    summary: str

# Parser
parser = PydanticOutputParser(pydantic_object=Movie)

# Prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", """
Extract movie information from the paragraph.

{format_instructions}
"""),

    ("human", "{paragraph}")
])

# Input
paragraph = input("Give your paragraph: ")

# Format prompt
final_prompt = prompt.invoke({
    "paragraph": paragraph,
    "format_instructions": parser.get_format_instructions()
})

# Model response
res = model.invoke(final_prompt)

# Parse structured output
movie = parser.parse(res.content)

print("\nExtracted Movie Data:\n")
print(movie)