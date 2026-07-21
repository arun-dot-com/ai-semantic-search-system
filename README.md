# Phase 01: Product Embedding Generation

## 1. Overview

In this phase, we build the foundation of a **Semantic Search System** by converting product data into **vector embeddings** using the OpenAI Embeddings API.

These embeddings will serve as the core data layer for the subsequent phases:

- **Phase 02:** Semantic Search
- **Phase 03:** Recommendation Engine
- **Phase 04:** Retrieval-Augmented Generation (RAG)

### How Semantic Search Works

Unlike traditional keyword-based search, semantic search understands the user's intent and meaning behind a query.

```text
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
```

---

## 2. Learning Objectives

By the end of this phase, participants will be able to:

- Understand embeddings and vector representations
- Generate embeddings using the OpenAI API
- Structure product data for semantic understanding
- Store and reuse embeddings efficiently
- Build a reusable embedding generation pipeline
- Prepare data for semantic search and recommendation systems

---

## 3. Prerequisites

Before starting, ensure the following requirements are met:

- Python 3.10+
- Visual Studio Code (VS Code)
- OpenAI API Key
- Basic Python programming knowledge
- Understanding of JSON data structures

---

## 4. Use Case

We are building an **E-Commerce Semantic Intelligence Layer**.

### Traditional Keyword Search

Keyword searches rely on exact term matching.

**Example:**

```text
laptop i7
```

This approach often misses products that are relevant but use different wording.

### Semantic Search

Semantic search understands the meaning and intent behind a search query.

**Example:**

```text
lightweight laptop for coding with long battery life
```

To achieve this, product descriptions are transformed into **dense vector embeddings**, allowing similarity to be measured based on meaning rather than keywords.

---

## 5. Solution Architecture

The embedding generation workflow is illustrated below:

```text
Product Dataset
       ↓
Text Formatting
       ↓
OpenAI Embeddings API
       ↓
Vector Generation
       ↓
Store in JSON
```

### Architecture Components

1. **Product Dataset**
   - Source product information
   - Product name, category, description, features, etc.

2. **Text Formatting**
   - Combine product attributes into a meaningful text representation

3. **OpenAI Embeddings API**
   - Converts text into high-dimensional vector representations

4. **Vector Generation**
   - Generate numerical embeddings for each product

5. **JSON Storage**
   - Persist generated embeddings for future retrieval and search

---

## 6. Project Structure

```text
semantic-search-demo/
│
├── .env
├── .env.example
├── .gitignore
├── README.md
├── app.py
├── requirements.txt
│
├── data/
│   └── products.json
│
├── embeddings/
│   └── product_embeddings.json
│
├── services/
│   ├── embedding_service.py
│   ├── search_service.py
│   ├── recommendation_service.py
│   └── rag_service.py
│
└── utils/
    ├── loader.py
    ├── menu.py
    └── similarity.py
```

### Directory Overview

#### `data/`
Stores the source product dataset.

```text
products.json
```

#### `embeddings/`
Stores generated embedding vectors.

```text
product_embeddings.json
```

#### `services/`
Contains the core business logic.

- `embedding_service.py` – Generates embeddings
- `search_service.py` – Semantic search functionality
- `recommendation_service.py` – Product recommendation logic
- `rag_service.py` – Retrieval-Augmented Generation implementation

#### `utils/`
Contains reusable utility components.

- `loader.py` – Data loading utilities
- `menu.py` – CLI menu functions
- `similarity.py` – Cosine similarity calculations

#### Root Files

- `.env` – Environment variables and API keys
- `.env.example` – Sample configuration
- `.gitignore` – Git exclusions
- `README.md` – Project documentation
- `app.py` – Application entry point
- `requirements.txt` – Python dependencies

---

## Expected Outcome

At the end of this phase, you will have:

✅ Product data loaded successfully  
✅ Product descriptions converted into embeddings  
✅ Embeddings stored in JSON format  
✅ A reusable embedding generation pipeline  
✅ Ready-to-use vector data for Semantic Search, Recommendations, and RAG

This completes the foundational layer required for building an intelligent e-commerce search and recommendation system.