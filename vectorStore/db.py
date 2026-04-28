from langchain_community.vectorstores import Chroma
from dotenv import load_dotenv
load_dotenv()
from langchain_core.documents import Document
from langchain_mistralai import MistralAIEmbeddings

doc1 = Document(
    page_content="LangChain simplifies building LLM-powered applications.",
    metadata={"source": "intro", "author": "LangChain Docs"}
)

doc2 = Document(
    page_content="Documents store text data along with useful metadata.",
    metadata={"source": "guide", "category": "tutorial"}
)

doc3 = Document(
    page_content="You can use documents for retrieval, search, and embeddings.",
    metadata={"source": "advanced", "topic": "retrieval"}
)
docs = [doc1, doc2, doc3]
embedding_model = MistralAIEmbeddings()

vectorStore = Chroma.from_documents(
  documents = docs,
  embedding=embedding_model,
  persist_directory="chroma-db"
)

res = vectorStore.similarity_search("LLM are powered by what?",k=2)

for r in res:
  print(r.page_content)
  print(r.metadata)

retriver = vectorStore.as_retriever()
docs = retriver.invoke("Explain deep learning")
