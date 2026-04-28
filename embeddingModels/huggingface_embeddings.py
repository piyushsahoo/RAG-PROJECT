from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
  model_name = "sentence-transformers/all-MiniLM-L6-v2"
)
texts = [
  "Hello this is Piyush Kumar Sahoo",
  "I'm pursuing Btech in cse"
]
vector = embeddings.embed_documents(texts)
print(vector)