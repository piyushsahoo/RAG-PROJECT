from dotenv import load_dotenv
load_dotenv(dotenv_path="D:/GEN-AI/.env")
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_mistralai import ChatMistralAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
search_tool = TavilySearchResults(max_result = 5)
llm = ChatMistralAI(model="mistral-small-2506")
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Summarize the following news into clear bullet points:\n{news}")
])
chain = prompt|llm|StrOutputParser()
news_res = search_tool.run("Latest AI news of 2026")
res = chain.invoke({"news":news_res})
print(res)