import streamlit as st
from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI, MistralAIEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
import tempfile
import os

load_dotenv()

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="RAG Assistant", layout="wide")

# ---------- CUSTOM CSS (3D / Glass UI) ----------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
.main {
    background: rgba(255,255,255,0.05);
    border-radius: 20px;
    padding: 20px;
    backdrop-filter: blur(20px);
    box-shadow: 0 8px 32px rgba(0,0,0,0.3);
}
.stTextInput>div>div>input {
    background: rgba(255,255,255,0.1);
    color: white;
    border-radius: 10px;
}
.stButton button {
    border-radius: 12px;
    background: linear-gradient(145deg, #6366f1, #4f46e5);
    color: white;
    box-shadow: 4px 4px 10px rgba(0,0,0,0.4);
}
.chat-box {
    padding: 15px;
    border-radius: 15px;
    margin-bottom: 10px;
}
.user {
    background: rgba(99,102,241,0.3);
}
.ai {
    background: rgba(16,185,129,0.3);
}
</style>
""", unsafe_allow_html=True)

# ---------- MODELS ----------
embedding_model = MistralAIEmbeddings()
llm = ChatMistralAI(model="mistral-small")

# ---------- PROMPT ----------
prompt = ChatPromptTemplate.from_messages([
    ("system",
     """You are a helpful AI assistant.
Use ONLY provided context to answer the question.
If the answer is not present in the context,
say: "I could't find the answer in the document"
"""),
    ("human",
     "Context:{context}\nQuestion:{question}")
])

# ---------- SESSION ----------
if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------- SIDEBAR (UPLOAD) ----------
st.sidebar.title("📄 Upload PDF")

uploaded_file = st.sidebar.file_uploader("Upload your PDF", type="pdf")

if uploaded_file:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    loader = PyPDFLoader(temp_path)
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)

    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_model,
        persist_directory="chroma-db"
    )

    st.sidebar.success("✅ PDF processed & stored!")

# ---------- LOAD VECTOR DB ----------
vectorstore = Chroma(
    persist_directory="chroma-db",
    embedding_function=embedding_model
)

retriever = vectorstore.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 4, "fetch_k": 10, "lambda_mult": 0.5}
)

# ---------- UI HEADER ----------
st.title("🤖 RAG Assistant")
st.caption("Ask questions from your documents")

# ---------- CHAT DISPLAY ----------
for role, msg in st.session_state.chat:
    css_class = "user" if role == "user" else "ai"
    st.markdown(f'<div class="chat-box {css_class}">{msg}</div>', unsafe_allow_html=True)

# ---------- INPUT ----------
query = st.text_input("Ask something...")

if st.button("Send") and query:
    st.session_state.chat.append(("user", query))

    docs = retriever.invoke(query)
    context = "\n\n".join([doc.page_content for doc in docs])

    final_prompt = prompt.invoke({
        "context": context,
        "question": query
    })

    res = llm.invoke(final_prompt)

    st.session_state.chat.append(("ai", res.content))

    st.rerun()