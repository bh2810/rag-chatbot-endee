from sentence_transformers import SentenceTransformer
from endee import Client

# Load model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to Endee
client = Client()
collection = client.get_collection("study_notes")

print("\n🤖 RAG Chatbot Ready! Ask questions from your notes.")
print("Type 'exit' to stop.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye 👋")
        break

    query_embedding = model.encode(question).tolist()

    results = collection.search(
        vector=query_embedding,
        top_k=2
    )

    print("\n📚 Top relevant notes found:\n")

    for r in results:
        print(r["metadata"]["text"])
        print("-" * 50)
