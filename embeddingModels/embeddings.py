from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()

embeddings = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=64,
    api_key=os.getenv("OPENAI_API_KEY")
)
texts = [
  "Hello this is Piyush Kumar Sahoo",
  "I'm pursuing Btech in cse"
]
vector = embeddings.embed_query("I am going to learn GEN-AI")
vector = embeddings.embed_documents(texts)
print(vector)