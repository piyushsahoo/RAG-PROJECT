# 🤖 RAG Assistant (LangChain + Mistral + Streamlit)

An end-to-end **Retrieval-Augmented Generation (RAG)** application that allows users to upload PDFs and ask questions based strictly on document content.

---

## 🚀 Features

* 📄 Upload and process PDFs
* 🔍 Semantic search using embeddings
* 🤖 AI-powered answers using Mistral
* 💬 Interactive chat UI (Streamlit)
* 🧠 Persistent vector database (ChromaDB)
* ⚡ Fast and efficient retrieval (MMR search)

---

## 🛠️ Tech Stack

* **LangChain**
* **Mistral AI**
* **ChromaDB**
* **Streamlit**
* **Python**

---

## 📂 Project Structure

```
RAG-PROJECT/
│
├── ui.py                # Streamlit UI
├── createDB.py         # PDF ingestion & vector DB creation
├── project.py          # CLI RAG pipeline
├── requirements.txt
├── README.md
│
├── document_loaders/   # PDF processing logic
├── retrievers/         # Retrieval logic
├── vectorStore/        # Vector DB handling
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/piyushsahoo/RAG-PROJECT.git
cd RAG-PROJECT
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies (using uv)

```bash
uv pip install -r requirements.txt
```

---

### 4️⃣ Add environment variables

Create a `.env` file in the root directory:

```
MISTRAL_API_KEY=your_api_key_here
```

---

## ▶️ Run the Application

### 🔹 Streamlit UI

```bash
streamlit run ui.py
```

---

### 🔹 CLI Version (Optional)

```bash
python project.py
```

---

## 📄 How it Works

1. Upload a PDF
2. Text is split into chunks
3. Embeddings are generated using Mistral
4. Stored in ChromaDB
5. User query → relevant chunks retrieved
6. LLM generates answer using only retrieved context

---

## 🧪 Example Use Case

> Ask: *"Who are involved in this project?"*
>
> ✅ Returns exact names from the document

---

## ⚠️ Notes

* `.env`, `.venv`, and `chroma-db/` are ignored for security and size reasons
* Ensure you have a valid **Mistral API key**

---

## 🔮 Future Improvements

* 🌐 Deploy on Streamlit Cloud
* 📚 Multi-PDF support
* 📌 Source citation display
* 🎨 Enhanced UI/UX animations

---

## 👨‍💻 Author

**Piyush Sahoo**

---

