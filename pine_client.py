import os

from dotenv import load_dotenv
from pinecone import Pinecone

load_dotenv()
api_key = os.getenv("PINECONE_API_KEY")

if not api_key:
	raise RuntimeError("Missing Pinecone API key in .env")

pc = Pinecone(api_key=api_key)
index = pc.Index("rag")
print("Pinecone client initialized and index 'rag' is ready.")