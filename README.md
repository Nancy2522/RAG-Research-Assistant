 📚 RAG Research Assistant

🚀 *Live Demo:* https://rag-research-assistant-we9cxzq9vaww9a4qn876rb.streamlit.app/

An AI-powered Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions based on their content.

🚀 Project Overview

The RAG Research Assistant uses AI and semantic search to retrieve relevant information from uploaded PDF documents and generate context-based answers.

✨ Features

- Upload PDF documents.
- Extract text from PDF files.
- Split documents into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store and retrieve document embeddings using ChromaDB.
- Ask questions about uploaded documents.
- Generate answers using a locally running LLM through Ollama.
- Persistent vector database storage.

🛠️ Technologies Used

- Python
- Streamlit
- PyPDF
- Sentence Transformers
- ChromaDB
- Ollama (Llama 3.2)
- Requests

⚙️ Installation & Setup

1. Clone the repository

git clone https://github.com/Nancy2522/RAG-Research-Assistant.git
cd RAG-Research-Assistant

2. Install dependencies

pip install streamlit pypdf sentence-transformers chromadb requests

3. Install and run Ollama

Install Ollama and download the model:

ollama pull llama3.2

Make sure Ollama is running.

4. Run the application

python -m streamlit run app.py

📖 How It Works

1. Upload a PDF document.
2. Extract and divide its text into chunks.
3. Generate vector embeddings.
4. Store embeddings in ChromaDB.
5. Enter a question.
6. Retrieve relevant document chunks.
7. Generate an answer using the Llama 3.2 model.

🎯 Project Objective

To build an AI-powered document question-answering system that makes information retrieval from PDF documents easier and faster.

👩‍💻 Author

Nancy

BCA Student | Aspiring Web Developer

---

⭐ If you find this project interesting, consider giving this repository a star!
