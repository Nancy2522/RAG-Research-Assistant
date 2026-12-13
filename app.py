import streamlit as st
from pypdf import PdfReader
from sentence_transformers import SentenceTransformer
import chromadb
import requests

st.set_page_config(
    page_title="RAG Research Assistant",
    page_icon="📚"
)
st.markdown("""
<style>

/* ================================
   BLACK + NEON PREMIUM THEME
================================ */

.stApp {
    background:
        radial-gradient(
            circle at 8% 8%,
            rgba(139, 92, 246, 0.18),
            transparent 25%
        ),
        radial-gradient(
            circle at 92% 15%,
            rgba(34, 211, 238, 0.13),
            transparent 23%
        ),
        radial-gradient(
            circle at 50% 100%,
            rgba(236, 72, 153, 0.10),
            transparent 30%
        ),
        #050505;

    color: #F5F5F5;
}


/* ================================
   MAIN CONTENT
================================ */

.block-container {
    max-width: 1100px;
    padding-top: 3rem;
    padding-bottom: 5rem;
}


/* ================================
   TITLE
================================ */

h1 {
    text-align: center !important;

    font-family: "Trebuchet MS", sans-serif !important;

    font-size: 48px !important;

    font-weight: 900 !important;

    letter-spacing: -2px;

    color: #FFFFFF !important;

    text-shadow:
        0 0 15px rgba(139, 92, 246, 0.45),
        0 0 30px rgba(34, 211, 238, 0.15);

    margin-bottom: 5px !important;
}

h1::before {
    content: "✦  ";

    color: #A78BFA;
}

h1::after {
    content: "  ✦";

    color: #22D3EE;
}


h1 + div p {
    text-align: center !important;

    color: #888888 !important;

    font-size: 14px !important;

    letter-spacing: 1.5px;
}


/* ================================
   TEXT
================================ */

h2 {
    color: #F1F1F1 !important;
    font-weight: 800 !important;
}

h3 {
    color: #D7D7D7 !important;
}

p {
    color: #A5A5A5 !important;
}

label {
    color: #D0D0D0 !important;
    font-weight: 650 !important;
}


/* ================================
   PDF UPLOADER
================================ */

[data-testid="stFileUploader"] {

    background:
        linear-gradient(
            145deg,
            rgba(22, 22, 28, 0.97),
            rgba(8, 8, 10, 0.97)
        );

    border: 1px dashed rgba(167, 139, 250, 0.50);

    border-radius: 20px;

    padding: 25px;

    box-shadow:
        0 20px 70px rgba(0, 0, 0, 0.55),
        0 0 35px rgba(139, 92, 246, 0.08);

    transition: 0.3s ease;
}

[data-testid="stFileUploader"]:hover {

    border-color: #A78BFA;

    box-shadow:
        0 25px 80px rgba(0, 0, 0, 0.65),
        0 0 45px rgba(139, 92, 246, 0.15);

    transform: translateY(-2px);
}


/* ================================
   UPLOAD BUTTON
================================ */

[data-testid="stFileUploader"] button {

    background: linear-gradient(
        135deg,
        #FFFFFF,
        #DCDCDC
    ) !important;

    color: #050505 !important;

    border: none !important;

    border-radius: 10px !important;

    font-weight: 800 !important;

    transition: 0.25s ease !important;
}

[data-testid="stFileUploader"] button:hover {

    background: #FFFFFF !important;

    transform: translateY(-2px);

    box-shadow:
        0 8px 25px rgba(255,255,255,0.15);
}


/* ================================
   QUESTION BOX
================================ */

[data-testid="stTextInput"] {

    background:
        linear-gradient(
            145deg,
            rgba(20, 20, 25, 0.98),
            rgba(8, 8, 10, 0.98)
        );

    border: 1px solid rgba(255,255,255,0.08);

    border-radius: 18px;

    padding: 7px;

    box-shadow:
        0 20px 60px rgba(0,0,0,0.5);
}


[data-testid="stTextInput"] input {

    background: #0B0B0E !important;

    color: #F5F5F5 !important;

    border: 1px solid rgba(255,255,255,0.08) !important;

    border-radius: 12px !important;

    padding: 15px 18px !important;

    font-size: 16px !important;
}


[data-testid="stTextInput"] input::placeholder {
    color: #666666 !important;
}


[data-testid="stTextInput"] input:focus {

    border-color: #22D3EE !important;

    box-shadow:
        0 0 0 2px rgba(34,211,238,0.08),
        0 0 25px rgba(34,211,238,0.12) !important;
}


/* ================================
   BUTTONS
================================ */

.stButton > button {

    background: linear-gradient(
        135deg,
        #A78BFA,
        #7C3AED
    );

    color: white;

    border: none;

    border-radius: 10px;

    padding: 11px 22px;

    font-weight: 800;

    transition: 0.25s ease;
}


.stButton > button:hover {

    background: linear-gradient(
        135deg,
        #C4B5FD,
        #8B5CF6
    );

    transform: translateY(-2px);

    box-shadow:
        0 10px 35px rgba(139,92,246,0.30);
}


/* ================================
   SUCCESS MESSAGE
================================ */

[data-testid="stAlert"] {

    background:
        linear-gradient(
            135deg,
            rgba(18,18,22,0.98),
            rgba(8,8,10,0.98)
        ) !important;

    border: 1px solid rgba(34,211,238,0.22) !important;

    border-radius: 14px !important;

    box-shadow:
        0 12px 35px rgba(0,0,0,0.40);
}


/* ================================
   ANSWER CARD
================================ */

.answer-box {

    position: relative;

    background:
        linear-gradient(
            145deg,
            #15151C,
            #08080B
        );

    border: 1px solid rgba(167,139,250,0.32);

    border-radius: 20px;

    padding: 30px;

    margin-top: 18px;

    color: #EEEEEE;

    line-height: 1.8;

    font-size: 16px;

    box-shadow:
        0 25px 70px rgba(0,0,0,0.55),
        0 0 40px rgba(139,92,246,0.08);
}


.answer-box::before {

    content: "";

    position: absolute;

    left: 0;

    top: 18px;

    bottom: 18px;

    width: 3px;

    background: linear-gradient(
        to bottom,
        #A78BFA,
        #22D3EE,
        #EC4899
    );

    border-radius: 10px;
}


.answer-box::after {

    content: "✦";

    position: absolute;

    right: 22px;

    top: 15px;

    color: #22D3EE;

    font-size: 18px;

    text-shadow:
        0 0 12px rgba(34,211,238,0.5);
}


/* ================================
   DOODLE DIVIDER
================================ */

hr {

    border: none !important;

    height: 20px !important;

    background: none !important;
}

hr::after {

    content: "⌁  ─────  ✦  ─────  ⌁";

    display: block;

    text-align: center;

    color: rgba(167,139,250,0.30);

    font-size: 13px;

    letter-spacing: 4px;
}


/* ================================
   BACKGROUND DOODLES
================================ */

.stApp::before {

    content: "✎     ○          ✦          ∿";

    position: fixed;

    top: 100px;

    left: 25px;

    color: rgba(167,139,250,0.09);

    font-size: 23px;

    letter-spacing: 14px;

    pointer-events: none;

    z-index: 0;
}


.stApp::after {

    content: "⌁       ✧       □       ∿";

    position: fixed;

    bottom: 35px;

    right: 30px;

    color: rgba(34,211,238,0.09);

    font-size: 24px;

    letter-spacing: 14px;

    pointer-events: none;
}


/* ================================
   SCROLLBAR
================================ */

::-webkit-scrollbar {
    width: 7px;
}

::-webkit-scrollbar-track {
    background: #050505;
}

::-webkit-scrollbar-thumb {

    background: linear-gradient(
        #7C3AED,
        #22D3EE
    );

    border-radius: 20px;
}


/* ================================
   HIDE STREAMLIT DEFAULT UI
================================ */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}


/* ================================
   MOBILE
================================ */

@media (max-width: 768px) {

    h1 {
        font-size: 34px !important;
    }

    .block-container {
        padding-left: 1.2rem;
        padding-right: 1.2rem;
    }

}

</style>
""", unsafe_allow_html=True)
st.title("📚 RAG Research Assistant")
st.write("Upload a PDF and ask questions about it.")

# Load embedding model
@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()

# ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(
    name="research_documents"
)

# PDF upload
uploaded_file = st.file_uploader(
    "Upload a PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    reader = PdfReader(uploaded_file)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    st.success("PDF uploaded successfully!")

    # Split text into chunks
    chunk_size = 800
    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    # Create embeddings
    embeddings = model.encode(chunks).tolist()

    # Store in ChromaDB
    ids = [f"chunk_{i}" for i in range(len(chunks))]

    collection.upsert(
        ids=ids,
        documents=chunks,
        embeddings=embeddings
    )

    st.success("Document processed and stored!")

    question = st.text_input("Ask a question about your PDF:")

    if question:

        question_embedding = model.encode(
            [question]
        ).tolist()

        results = collection.query(
            query_embeddings=question_embedding,
            n_results=3
        )

        context = "\n\n".join(
            results["documents"][0]
        )

        prompt = f"""
Answer the question using only the information
provided in the context.

Context:
{context}

Question:
{question}

Answer:
"""

        try:
            response = requests.post(
                "http://localhost:11434/api/generate",
                json={
                    "model": "llama3.2",
                    "prompt": prompt,
                    "stream": False
                }
            )

            if response.status_code == 200:
                answer = response.json()["response"]
                st.subheader("Answer")
                st.write(answer)
            else:
                st.error(
                    "Ollama is not running. Please start Ollama first."
                )

        except Exception:
            st.error(
                "Could not connect to Ollama. "
                "Please make sure Ollama is installed and running."
            )