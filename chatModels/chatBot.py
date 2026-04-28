from dotenv import load_dotenv
load_dotenv()

from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

model = ChatMistralAI(
    model="mistral-small-2506",
    temperature=0.9
)

print("----------Type 0 to exit----------")
print("Press 1 for angry mode")
print("Press 2 for sad mode")
print("Press 3 for funny mode")
choice = int(input("Tell your response"))
if(choice == 1):
  mode = "You are an angry AI agent, you respond every message aggressively and impatiently"
if(choice == 2):
  mode = "You are an sad AI agent, you respond every message sadly"
if(choice == 3):
  mode = "You are an funny AI agent, you respond every message with a joke or in a sarcastic manner"
messages = [
  SystemMessage(content=mode)
]

while True:
    prompt = input("You : ")

    if prompt == "0":
        break

    messages.append(HumanMessage(content=prompt))

    res = model.invoke(messages)

    messages.append(AIMessage(content=res.content))

    print("Bot :", res.content)
    
print(messages)