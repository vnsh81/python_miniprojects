from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from openai import OpenAI
import os

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = FAISS.load_local(
    "vectorstore/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

query = input("Enter Pico-8 Prompt: ")

docs = vectorstore.similarity_search(query, k=3)

context = "\n\n".join([doc.page_content for doc in docs])

prompt = f"""
You are a Pico-8 game developer.

Using the examples below, generate Pico-8 Lua code.

Examples:
{context}

User Request:
{query}

Generate ONLY code.
""
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[{"role": "user", "content": prompt}]
)

print("\nGenerated Pico-8 Code:\n")
print(response.choices[0].message.content)