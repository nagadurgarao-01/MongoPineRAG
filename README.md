# MongoPineRAG

A Retrieval-Augmented Generation (RAG) project using MongoDB, Pinecone, and Google Gemini.

## Tech stack
- Python
- MongoDB for document storage
- Pinecone for vector similarity search
- SentenceTransformers (`all-MiniLM-L6-v2`) for embeddings
- Google Gemini via `langchain_google_genai` for answer generation

## Files
- `dataload.py` - loads the dataset into MongoDB and prepares the collection
- `pine_client.py` - initializes the Pinecone index and client
- `mongo_clients.py` - connects to MongoDB
- `rag_pipeline.py` - query pipeline: embed query, search Pinecone, fetch docs from MongoDB, and call Gemini
- `updation.py` - listens to MongoDB change stream and syncs inserts/updates/deletes with Pinecone
- `requirements.txt` - Python dependencies

## Setup
1. Create a Python virtual environment and activate it.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Add your environment variables in `.env`:
   - `GOOGLE_API_KEY`
   - MongoDB connection details as needed by `mongo_clients.py`
   - Pinecone API key and environment as needed by `pine_client.py`

## Usage
1. Load the dataset into MongoDB:
   ```bash
   python dataload.py
   ```
2. Run the RAG query pipeline:
   ```bash
   python rag_pipeline.py
   ```
3. For live sync between MongoDB and Pinecone:
   ```bash
   python updation.py
   ```

## Notes
- Ensure your MongoDB cluster has enough storage before loading large datasets.
- If you want the project to generate questions from the dataset, update `rag_pipeline.py` accordingly.
- Use supported Gemini model names like `gemini-2.5-flash` or `gemini-2.0-flash`.
