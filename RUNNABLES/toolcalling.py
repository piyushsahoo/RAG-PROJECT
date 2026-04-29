from dotenv import load_dotenv
load_dotenv(dotenv_path="D:/GEN-AI/.env")
from langchain_mistralai import ChatMistralAI
from langchain.tools import tool 
from rich import print

#creating a tool 
def get_text_length(text : str) -> int:
  """Return the number of character in a given text"""
  return len(text)
llm = ChatMistralAI(model="mistral-small-2506")
#tool binding
llm_with_tool = llm.bind_tools([get_text_length])
res1 = llm.invoke("Hello ")
res2=llm_with_tool.invoke("Hello ")
print(res1)
print()
print(res2)
