from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="D:/GEN-AI/.env")
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnableLambda
#1.prompt template
prompt = ChatPromptTemplate.from_template(
  "Explain {topic} in simple words"
)
#2.model
model = ChatMistralAI(model = "mistral-small-2506",
                      api_key=os.getenv("MISTRAL_API_KEY"))
#output parser
parser = StrOutputParser()
short_prompt = ChatPromptTemplate.from_template("Explain {topic} in 1-2 lines")
detailed_prompt = ChatPromptTemplate.from_template(
  "Explain {topic} in detail"
)
topic = "Machine Learning"

chain= RunnableParallel({
"short" :RunnableLambda(lambda x:x['short'])|short_prompt|model|parser,
"detailed" :RunnableLambda(lambda x:x['detailed'])|detailed_prompt|model|parser
})

# res = chain.invoke({"topic":"Machine Learning"})
res = chain.invoke({
  "short" : {"topic":"Machine Learning"},
  "detailed" : {"topic":"Deep Learning"}
})
print(res['short'])
print(res['detailed'])