from sentence_transformers import SentenceTransformer

from mongo_clients import client
from pine_client import index, pc

db = client["RAG"]
collection = db["documents"]

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
index_dimension = pc.describe_index("rag").dimension


cursor = collection.watch(full_document='updateLookup')
print("Change stream is now open.")
while True:
    change = next(cursor)
    if change['operationType'] == 'insert':
      document = change['fullDocument']
      answers_text = ' '.join(document['answers']) if isinstance(document['answers'], list) else document['answers']
      vector = embedding_model.encode(answers_text)
      vector = vector.tolist()  
      upsert_data = (
        str(document['_id']), 
        vector,
        {
          'query': document.get('query', ''),
          'answers': answers_text[:500],  # truncate if needed
          'doc_id': str(document.get('doc_id', ''))
        }
      )
      index.upsert(vectors=[upsert_data]) 
      print("insertion completed") 
    elif change['operationType'] == 'update':
      document = change['fullDocument']
      document_id = document['_id']
      updated_fields = change['updateDescription']['updatedFields']
      if updated_fields.get('answers'):
        answers_text = ' '.join(updated_fields['answers']) if isinstance(updated_fields['answers'], list) else updated_fields['answers']
        vector = embedding_model.encode(answers_text)
        upsert_data = (
          str(document_id),
          vector,
          {
            'query': document.get('query', ''),
            'answers': answers_text[:500],
            'doc_id': str(document.get('doc_id', ''))
          }
        )
        index.upsert(vectors=[upsert_data])  
        print("updation completed")
    elif change['operationType'] == 'delete':
      index.delete(ids=[str(change['documentKey']['_id'])])
      print("Deletion completed")
