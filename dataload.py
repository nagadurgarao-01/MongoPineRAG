from mongo_clients import client
from pine_client import index
from datasets import load_dataset
import pandas as pd
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
db = client["RAG"]
collection = db["documents"]

def load_documents():
    dataset = load_dataset('microsoft/ms_marco', 'v1.1', split='train')
    data = pd.DataFrame(dataset)
    document = data.to_dict(orient='records')
    collection.insert_many(document)

if __name__ == "__main__":
    load_documents()

