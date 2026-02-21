import os
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

DATA_FOLDER = "data"
DB_FOLDER = "faiss_index"

# Load all text files
documents = []
for file in os.listdir(DATA_FOLDER):
    if file.endswith(".txt"):
        loader = TextLoader(os.path.join(DATA_FOLDER, file), encoding="utf-8")
        documents.extend(loader.load())

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = text_splitter.split_documents(documents)

# Lightweight CPU embedding model (safe)
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS index
db = FAISS.from_documents(docs, embeddings)

# Save index
db.save_local(DB_FOLDER)

print("✅ FAISS index created successfully.")
