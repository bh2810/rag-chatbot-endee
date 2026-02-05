import os
from sentence_transformers import SentenceTransformer
from endee import Client

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to Endee
client = Client()

# Create / get collection
collection = client.create_collection("study_notes")


def read_notes():
    texts = []
    DATA_FOLDER = "data"

    for file in os.listdir(DATA_FOLDER):
        if file.endswith(".txt"):
            path = os.path.join(DATA_FOLDER, file)
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                texts.append(f.read())

    return texts


notes = read_notes()
print(f"Found {len(notes)} text files. Creating embeddings...")

for idx, note in enumerate(notes):
    embedding = model.encode(note).tolist()

    collection.insert(
        ids=[f"doc_{idx}"],
        vectors=[embedding],
        metadata=[{"text": note}]
    )

print(f"✅ Stored {len(notes)} embeddings inside Endee!")
