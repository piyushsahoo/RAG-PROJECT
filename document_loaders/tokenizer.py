from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import TokenTextSplitter

# Load PDF
loader = PyPDFLoader("document loaders/My.pdf")
docs = loader.load()

# Split text
splitter = TokenTextSplitter(
    encoding_name="gpt2",
    chunk_size=1000,
    chunk_overlap=10
)

chunks = splitter.split_documents(docs)

print(len(chunks))
print(chunks[0].page_content)