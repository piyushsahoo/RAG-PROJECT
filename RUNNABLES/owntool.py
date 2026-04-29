from langchain.tools import tool

@tool
def get_greeting(name: str)->str:
  """Generate a greeting message for a user"""
  return f"Hello {name}, Welcome to the AI world"

res = get_greeting.invoke({"name":"piyush"})
print(res)
print(get_greeting.name)
print(get_greeting.description)
print(get_greeting.args)
