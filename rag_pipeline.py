from bson.objectid import ObjectId
from dataload import collection, index, embedding_model
from langchain_google_genai import ChatGoogleGenerativeAI
import os


def get_result(query, similar_result=3):
  embedding = embedding_model.encode(query)
  embedding = embedding.tolist()

  result = index.query(
    vector=embedding,
    top_k=similar_result,
  )
  return result
user_query = input("Enter your question: ")
result = get_result(user_query)
print("Retrieved results from Pinecone:", result)

mylist = []
for i in range(len(result["matches"])):
  value = result["matches"][i]['id']
  mylist.append(collection.find_one({"_id": ObjectId(value)}))

combined_information = ""
for i in range(len(mylist)):
  answers = mylist[i]["answers"]
  doc_query = mylist[i]["query"]
  combined_information += f"query:{doc_query}, answers: {answers}\n"

prompt = f"You are a helpful assistant. Based ONLY on the following context, answer the user's question.\n\nUser Question: {user_query}\n\nContext:\n{combined_information}\n\nAnswer:"

gemini_api_key = os.getenv("GOOGLE_API_KEY")

def load_model(model_name):
    if model_name == "gemini-pro":
        llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=gemini_api_key)
    else:
        llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash", google_api_key=gemini_api_key)
    return llm

print("Loading model...")
model_text = load_model("gemini-pro")

response = model_text.invoke(prompt).content
print("Response:", response)