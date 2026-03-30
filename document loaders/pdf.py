from langchain_community.document_loaders import PyPDFLoader
from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate


# Load document
loader = PyPDFLoader("document loaders/My.pdf")
docs = loader.load()

# Create prompt template
template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI that summarizes text."),
    ("human", "{data}")
])

# Initialize model
model = ChatMistralAI(model="mistral-small-latest")

# Format prompt
prompt = template.format_messages(data=docs[0].page_content) #summary of 1st page

# Invoke model
res = model.invoke(prompt)

print(res.content)