import pandas as pd
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
import os

# Load CSV
df = pd.read_csv("output/pico8_games.csv")

documents = []

for _, row in df.iterrows():
    content = f"""
Game Name: {row['name']}
Description: {row['game_description']}
Code: {row['game_code']}
Comments: {row['top_5_comments']}
"""

    documents.append(Document(page_content=content))

# Embedding Model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Create FAISS Index
vectorstore = FAISS.from_documents(documents, embeddings)

# Save Vector DB
os.makedirs("vectorstore", exist_ok=True)
vectorstore.save_local("vectorstore/faiss_index")

print("RAG Database Built Successfully!")