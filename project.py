from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import MistralAIEmbeddings
load_dotenv()

embedding_model = MistralAIEmbeddings()
vectorstore = Chroma(
  persist_directory="chroma-db",
  embedding_function=embedding_model
)
retriever = vectorstore.as_retriever(
  search_type="mmr",
  search_kwargs={
    "k":4,
    "fetch_k":10,
    "lambda_mult":0.5
  }
)

llm = ChatMistralAI(model = "mistral-small")
#prompt template
prompt = ChatPromptTemplate.from_messages(
  [
    ("system",
     """You are a helpful AI assistant.
     Use ONLY provided context to answer the question.
     If the answer is not present in the context,
     say : "I could't find the answer in the document"
     """
     ),
    ("human",
     """Context:{context}
     Question:{question}
     """
     )
  ]
)

print("Rag system created")

print("Press 0 to exit")

while True:
  q=input("You : ")
  if q=="0":
    break
  docs = retriever.invoke(q)
  context = "".join(
    [doc.page_content for doc in docs]
  )
  final_prompt = prompt.invoke({
    "context":context,
    "question":q
  })
  res = llm.invoke(final_prompt)
  print(f"\n AI : {res.content}")