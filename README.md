1. Overview
In this phase, we build the foundation of a semantic search system by converting product data into vector embeddings using OpenAI.
These embeddings will later power:
Semantic Search (Phase 02)
Instead of matching keywords, the system:
Understands user intent
Converts query into vector embeddings
Compares against stored product vectors
Ranks results based on similarity

User Query (Natural Language)
        ↓
Generate Query Embedding
        ↓
Load Stored Product Embeddings
        ↓
Cosine Similarity Calculation
        ↓
Rank Top-K Results
        ↓
Display Results


Recommendation Engine (Phase 03)
Retrieval-Augmented Generation (Phase 04)

2. Learning Objectives
By the end of this phase, participants will be able to:
Understand embeddings and vector representation
Generate embeddings using OpenAI API
Structure data for semantic understanding
Store and reuse embeddings efficiently
Build a reusable embedding pipeline

3. Prerequisites
Python 3.10+
VS Code
OpenAI API Key
Basic Python knowledge

4. Use Case
We are building an e-commerce semantic intelligence layer.
Instead of keyword search like:
“laptop i7”
We want systems to understand:
“lightweight laptop for coding with long battery”
To achieve this, we convert product descriptions into dense vectors (embeddings).

5. Solution Architecture
Product Dataset
      ↓
Text Formatting
      ↓
OpenAI Embeddings API
      ↓
Vector Generation
      ↓
Store in JSON
6. Project Structure
semantic-search-demo/

├── .env
├── .env.example
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
├── data/
│   └── products.json
├── embeddings/
│   └── product_embeddings.json
├── services/
│   ├── embedding_service.py
│   ├── rag_service.py
│   ├── recommendation_service.py
│   └── search_service.py
└── utils/
    ├── loader.py
    ├── menu.py
    └── similarity.py
