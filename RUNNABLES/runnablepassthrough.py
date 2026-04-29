from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="D:/GEN-AI/.env")
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel,RunnablePassthrough
model = ChatMistralAI(model="mistral-small-2506")
parser = StrOutputParser()
code_prompt = ChatPromptTemplate.from_messages([
  ("system","you are a code generator"),
  ("human","{topic}")
])
explain_prompt = ChatPromptTemplate.from_messages([
  ("system","You are a helpful assistant who explains code in simple terms"),
  ("human","Explain the following code in simple words:\n{code}")
])
#chain = code_prompt|llm|str_output|explain_prompt|llm|str_output
# seq = code_prompt|model|parser|explain_prompt|model|parser
# res = seq.invoke({"topic":"write a palindrome code in java"})
#print(res)#here we are getting only explanation of the code.

#using passthrough we can get code + its explanation
seq1 = code_prompt|model|parser
seq2 = RunnableParallel(
  {"code":RunnablePassthrough(),
   "explanation":explain_prompt|model|parser
   }
)
chain = seq1|seq2 
res = chain.invoke({"topic":"write a palindrome code in java"})
print(res['code'])
print(res['explanation'])