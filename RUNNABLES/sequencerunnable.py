from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="D:/GEN-AI/.env")
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#1.prompt template
prompt = ChatPromptTemplate.from_template(
  "Explain {topic} in simple words"
)
#2.model
model = ChatMistralAI(model = "mistral-small-2506",
                      api_key=os.getenv("MISTRAL_API_KEY"))
#output parser
parser = StrOutputParser()

# # #step-by-step manual flow
# # #format the prompt
# # formatted_prompt = prompt.format_messages(topic="Machine Learning")
# # #call the model manually
# # res = model.invoke(formatted_prompt)
# # #parse the output manually
# # final_output = parser.parse(res.content)
# # print(final_output)

# #RUNNABLE

chain = prompt | model | parser
res = chain.invoke({"topic": "Machine Learning"})
print(res)