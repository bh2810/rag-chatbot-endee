# 🤖 AI Study Notes Chatbot - RAG with Endee Vector Database

A **Retrieval-Augmented Generation (RAG)** chatbot that leverages the **Endee vector database** for semantic search and intelligent question answering based on AI/ML study notes.

## 📋 Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Tech Stack](#tech-stack)
- [Architecture](#architecture)
- [Installation](#installation)
- [Setup & Configuration](#setup--configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)

---

## 🔍 Project Overview

This project demonstrates a practical implementation of **Retrieval-Augmented Generation (RAG)** using the **Endee vector database**. The system answers AI/ML-related questions by:

1. Converting study notes into semantic embeddings
2. Storing embeddings in Endee (a high-performance vector database)
3. Performing semantic similarity search on user queries
4. Retrieving and presenting the most relevant notes as answers

**Use Case:** Intelligent knowledge retrieval system for personalized learning and Q&A automation.

---

## ✨ Features

- ✅ **Semantic Search**: Uses advanced embedding models for meaningful search
- ✅ **RAG Pipeline**: Retrieves relevant context before generating responses
- ✅ **Vector Database Integration**: Leverages Endee for fast, scalable vector search
- ✅ **Batch Processing**: Converts multiple documents into embeddings efficiently
- ✅ **Interactive CLI**: User-friendly command-line interface for querying
- ✅ **Metadata Support**: Tracks source documents and relevance scores
- ✅ **Scalable Design**: Can handle large document collections

---

## 🛠️ Tech Stack

| Component | Technology |
|-----------|------------|
| **Vector DB** | Endee (https://github.com/EndeeLabs/endee) |
| **Embeddings** | Sentence Transformers (all-MiniLM-L6-v2) |
| **Language** | Python 3.8+ |
| **NLP** | PyTorch + Transformers |
| **Data Format** | JSON + Msgpack |
| **Similarity Search** | Cosine Similarity (Endee native) |

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    RAG Chatbot System                    │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐         ┌──────────────┐             │
│  │  Study Notes │ ────→   │  Embeddings  │             │
│  │  (AI/ML)     │         │  (384-dim)   │             │
│  └──────────────┘         └──────────────┘             │
│                                 │                       │
│                                 ▼                       │
│                           ┌─────────────┐               │
│                           │   Endee VDB │               │
│                           │  (Vector DB)│               │
│                           └─────────────┘               │
│                                 ▲                       │
│                                 │                       │
│  ┌──────────────┐         ┌──────────────┐             │
│  │  User Query  │ ────→   │  Query Embed │             │
│  │              │         │  (384-dim)   │             │
│  └──────────────┘         └──────────────┘             │
│         ▲                        │                       │
│         │                        ▼                       │
│         └─────── Top-K Results ───                      │
│                                                          │
└─────────────────────────────────────────────────────────┘
```

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Endee running locally or accessible via network

### Step 1: Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/rag-chatbot-endee.git
cd rag-chatbot-endee
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download Embedding Model
The first run will automatically download the Sentence Transformer model (~130MB):
```bash
python embed_and_store.py
```

---

## 🚀 Setup & Configuration

### 1. Prepare Your Study Notes
Place your study notes as `.txt` files in the `data/` directory:

```bash
mkdir -p data
# Add your .txt files here
cp your_notes.txt data/
```

**Example:** `data/ai_notes.txt`, `data/ml_notes.txt`

### 2. Initialize Endee Database
Ensure Endee is running. If using Docker:

```bash
docker run -d -p 8000:8000 endee/endee:latest
```

### 3. Create Embeddings and Store in Endee
```bash
python embed_and_store.py
```

This will:
- Read all `.txt` files from `data/` folder
- Generate embeddings using Sentence Transformers
- Store embeddings in Endee collection `study_notes`

**Output example:**
```
Found 3 text files. Creating embeddings...
✅ Stored 3 embeddings inside Endee!
```

---

## 💬 Usage

### Interactive Chat
```bash
python rag_chat.py
```

**Example session:**
```
🤖 RAG Chatbot Ready! Ask questions from your notes.
Type 'exit' to stop.

You: What is a neural network?

📚 Top relevant notes found:

A neural network is a computational model inspired by biological neural networks...
--------------------------------------------------
Neural networks consist of interconnected layers of artificial neurons...
--------------------------------------------------

You: exit
Goodbye 👋
```

### Programmatic Usage
```python
from sentence_transformers import SentenceTransformer
from endee import Client

# Setup
model = SentenceTransformer("all-MiniLM-L6-v2")
client = Client()
collection = client.get_collection("study_notes")

# Query
question = "What is backpropagation?"
embedding = model.encode(question).tolist()
results = collection.search(vector=embedding, top_k=3)

# Process results
for result in results:
    print(result["metadata"]["text"])
```

---

## 📂 Project Structure

```
rag-chatbot-endee/
├── README.md                  # Project documentation
├── requirements.txt           # Python dependencies
├── .gitignore                 # Git ignore rules
│
├── embed_and_store.py        # Embedding pipeline
├── retrieve.py               # Retrieval functions
├── rag_chat.py               # Interactive chatbot
├── app.py                    # Web interface (optional)
│
├── data/                      # Study notes (user-provided)
│   ├── ai_notes.txt
│   ├── ml_notes.txt
│   └── ...
│
└── tests/                     # Unit tests (future)
    └── test_retrieval.py
```

---

## 🔧 Configuration

Edit connection settings in `embed_and_store.py`:

```python
# Endee server configuration
client = Client(
    host="127.0.0.1",  # Change if Endee is remote
    port=8000,
    timeout=30
)

# Embedding model
MODEL_NAME = "all-MiniLM-L6-v2"  # Lightweight, fast
# Alternative: "all-mpnet-base-v2"  # More accurate but slower
```

---

## 🧪 Testing

Basic sanity test:
```bash
python -c "from sentence_transformers import SentenceTransformer; m = SentenceTransformer('all-MiniLM-L6-v2'); print(m.encode('test')[:5])"
```

Test Endee connection:
```python
from endee import Client
client = Client()
print(client.list_collections())
```

---

## 📊 Performance

| Metric | Value |
|--------|-------|
| Embedding Model | all-MiniLM-L6-v2 |
| Embedding Dimension | 384 |
| Search Speed | <100ms (typical) |
| Memory Usage | ~500MB (with 10k documents) |
| Max Documents | Scalable (Endee native) |

---

## 🤝 Contributing

1. **Fork** the Endee repository (https://github.com/EndeeLabs/endee)
2. **Clone** this RAG project
3. Create a feature branch: `git checkout -b feature/your-feature`
4. Make your changes and test thoroughly
5. Commit: `git commit -m "Add your feature"`
6. Push: `git push origin feature/your-feature`
7. Submit a **Pull Request**

### Development Setup
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # pytest, black, etc.
```

---

## 📝 License

This project is open source and available under the **MIT License**.

---

## 🔗 Resources

- **Endee Repository**: https://github.com/EndeeLabs/endee
- **Sentence Transformers**: https://www.sbert.net/
- **RAG Paper**: https://arxiv.org/abs/2005.11401
- **Vector Databases**: https://myscale.com/blog/vector-databases/

---

## ❓ FAQ

**Q: Can I use a different embedding model?**  
A: Yes! Replace `all-MiniLM-L6-v2` with any Sentence Transformers model. Trade-off: accuracy vs. speed.

**Q: How do I update notes?**  
A: Delete old collection and re-run `embed_and_store.py`.

**Q: Can this run without Endee?**  
A: You can use FAISS as fallback, but Endee is recommended for production.

**Q: How many documents can it handle?**  
A: Endee is built for billions of vectors; limited mainly by available storage.

---

## 📞 Support

For issues or questions:
1. Check existing GitHub issues
2. Open a new issue with detailed context
3. Join our community discussions

---

**Last Updated:** February 2026  
**Status:** Active Development ✅
