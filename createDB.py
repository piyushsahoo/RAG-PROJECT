# load pdf
# split into chunks
# create the embeddings
# store into chromaDB
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from langchain_mistralai import MistralAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv
load_dotenv()

loader = PyPDFLoader("document loaders/My.pdf")
docs = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)
chunks = splitter.split_documents(docs)

embedding_model  = MistralAIEmbeddings()
vectorStore = Chroma.from_documents(
  documents=chunks,
  embedding=embedding_model,
  persist_directory="chroma-db"
)
