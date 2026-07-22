# Semantic Search Demo

## AI-Powered E-Commerce Semantic Intelligence System

---

# Project Overview

This project demonstrates how to build an end-to-end AI-powered semantic intelligence system for an e-commerce platform using OpenAI Embeddings and Large Language Models (LLMs).

The project is implemented in four progressive phases:

```text
Phase 01 → Product Embedding Generation
Phase 02 → Semantic Search
Phase 03 → Recommendation Engine
Phase 04 → Retrieval-Augmented Generation (RAG)
```

Each phase builds on the previous one, creating a reusable vector-based architecture for intelligent product discovery.

---

# Solution Architecture

```text
                    Product Dataset
                           │
                           ▼
                Phase 01: Embeddings
                           │
                           ▼
          Stored Product Vector Embeddings
                           │
          ┌────────────────┼────────────────┐
          │                │                │
          ▼                ▼                ▼
 Phase 02: Search   Phase 03: Recommend   Phase 04: RAG
```

---

# Project Structure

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

---

# Phase 01: Product Embedding Generation

---

## 1. Overview

In this phase, we build the foundation of a **Semantic Search System** by converting product data into **vector embeddings** using the OpenAI Embeddings API.

These embeddings become the core data layer used by all subsequent phases.

### Downstream Usage

- Phase 02: Semantic Search
- Phase 03: Recommendation Engine
- Phase 04: Retrieval-Augmented Generation (RAG)

---

## 2. Learning Objectives

By the end of this phase, participants will be able to:

- Understand embeddings and vector representations
- Generate embeddings using OpenAI API
- Structure product data for semantic understanding
- Store embeddings efficiently
- Build a reusable embedding pipeline
- Prepare data for search and recommendation systems

---

## 3. Prerequisites

Before starting, ensure:

- Python 3.10+
- Visual Studio Code
- OpenAI API Key
- Basic Python knowledge
- Understanding of JSON

---

## 4. Use Case

We are building an **E-Commerce Semantic Intelligence Layer**.

### Traditional Keyword Search

Keyword searches depend on exact matches.

Example:

```text
laptop i7
```

Relevant products may be missed if wording differs.

---

### Semantic Search Preparation

User intent:

```text
lightweight laptop for coding with long battery life
```

To support this behavior, product descriptions are converted into dense vector embeddings.

---

## 5. Solution Architecture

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

#### 1. Product Dataset

Contains:

- Product Name
- Category
- Description
- Features

#### 2. Text Formatting

Combines product attributes into a meaningful text representation.

#### 3. OpenAI Embeddings API

Converts text to vector embeddings.

#### 4. Vector Generation

Creates numerical representations.

#### 5. JSON Storage

Stores embeddings for future retrieval.

---

## 6. Workflow

### How Embedding Generation Works

```text
Product Data
        ↓
Create Searchable Text
        ↓
Generate Embedding
        ↓
Store Vector
        ↓
Save to JSON
```

---

## Expected Outcome

✅ Product data loaded successfully

✅ Product descriptions converted into embeddings

✅ Embeddings stored in JSON

✅ Reusable vector generation pipeline

✅ Data ready for Semantic Search, Recommendation, and RAG

---

# Phase 02: Semantic Search

---

## 1. Overview

In this phase, we build a **Semantic Search System** using the embeddings generated in Phase 01.

Instead of matching keywords, semantic search retrieves products based on meaning and intent.

---

## 2. Learning Objectives

By the end of this phase, participants will be able to:

- Convert user queries into embeddings
- Compare vectors using cosine similarity
- Perform semantic product search
- Rank products based on relevance
- Return Top-K matching results

---

## 3. Prerequisites

Before starting:

- Phase 01 completed
- Product embeddings generated
- OpenAI API configured

---

## 4. Use Case

User Search:

```text
best ultrabook for software development
```

Traditional search may not return relevant products.

Semantic search retrieves products based on context and meaning.

---

## 5. Solution Architecture

```text
User Query
       ↓
Generate Query Embedding
       ↓
Load Product Embeddings
       ↓
Cosine Similarity Calculation
       ↓
Rank Top-K Results
       ↓
Display Results
```

---

## 6. Workflow

```text
User Search Query
          │
          ▼
Generate Query Embedding
          │
          ▼
Load Stored Product Embeddings
          │
          ▼
Calculate Cosine Similarity
          │
          ▼
Rank Matching Products
          │
          ▼
Return Top Results
```

---

## Architecture Components

### 1. User Query

Natural language search request.

Example:

```text
lightweight laptop for coding
```

---

### 2. Query Embedding

Convert query into vector format.

---

### 3. Similarity Calculation

Compare query vector against all product vectors.

---

### 4. Ranking

Sort products according to similarity score.

---

### 5. Search Results

Return the most relevant products.

---

## Expected Outcome

✅ Query converted into embedding

✅ Product vectors searched

✅ Similarity scores calculated

✅ Results ranked by relevance

✅ Semantic search engine implemented

---

# Phase 03: Recommendation Engine

---

## 1. Overview

In this phase, we build a **Recommendation Engine** using stored product embeddings.

Recommendations are generated by finding products semantically similar to a selected product.

---

## 2. Learning Objectives

By the end of this phase, participants will be able to:

- Build content-based recommendation systems
- Reuse product embeddings
- Calculate vector similarity
- Identify nearest neighbors
- Generate related product recommendations

---

## 3. Prerequisites

Before starting:

- Phase 01 completed
- Product embeddings available
- Similarity utility implemented

---

## 4. Use Case

Selected Product:

```text
ThinkPad X1 Carbon
```

Possible Recommendations:

```text
MacBook Air M3
Dell XPS 13
HP Spectre x360
```

Recommendations are based on semantic similarity rather than brand or category alone.

---

## 5. Solution Architecture

```text
Selected Product
       ↓
Load Product Embedding
       ↓
Calculate Similarity
       ↓
Compare Against All Products
       ↓
Rank Results
       ↓
Return Top Recommendations
```

---

## 6. Workflow

```text
User Input: Select Product ID (e.g., "P103")
                                │
                                ▼
                   services/recommendation_service.py
                      (Retrieve Product Vector)
                                │
                                ▼
                       utils/similarity.py
           (Calculate Cosine Similarity against all items)
                                │
                                ▼
                       Rank Nearest Neighbors
                     (Filter out target product)
                                │
                                ▼
                         Display Results
```

---

## Architecture Components

### 1. Product Selection

User selects a product.

### 2. Vector Retrieval

Load selected product embedding.

### 3. Similarity Calculation

Compare against all product vectors.

### 4. Ranking

Sort products by similarity score.

### 5. Recommendations

Return Top-N products.

---

## Expected Outcome

✅ Product embeddings loaded

✅ Similarity scores calculated

✅ Related products identified

✅ Recommendation engine implemented

✅ Top recommendations displayed

---

# Phase 04: Mini Retrieval-Augmented Generation (RAG)

---

## 1. Overview

In this phase, we build a **Mini Retrieval-Augmented Generation (RAG)** system.

The system retrieves relevant products using semantic search and provides that context to an LLM before generating answers.

---

## 2. Learning Objectives

By the end of this phase, participants will be able to:

- Understand RAG architecture
- Retrieve relevant product information
- Build context-aware prompts
- Generate grounded AI responses
- Reduce hallucinations using retrieval

---

## 3. Prerequisites

Before starting:

- Phase 01 completed
- Phase 02 Semantic Search available
- Product embeddings stored
- OpenAI Chat API configured

---

## 4. Use Case

User Question:

```text
Which laptop is best for coding and battery life?
```

The system first retrieves products and then generates an answer using retrieved context.

---

## 5. Solution Architecture

```text
User Question
       ↓
Generate Query Embedding
       ↓
Semantic Search
       ↓
Retrieve Top Products
       ↓
Generate Context
       ↓
Build Prompt
       ↓
OpenAI Chat API
       ↓
Grounded Answer
```

---

## 6. Workflow

```text
User Question: "Which laptop is best for coding and battery?"
                                │
                                ▼
                       services/rag_service.py
                (Search product vector space for Top 3)
                                │
                                ▼
                     Extract Context Snippets
        [Product 1: ThinkPad X1 ..., Product 2: MacBook Air ...]
                                │
                                ▼
                      Inject Prompt Context
     "Context: ... Question: Which laptop is best for battery?
      Answer using ONLY the given context."
                                │
                                ▼
                       Call OpenAI Chat API
                         (e.g., gpt-4o-mini)
                                │
                                ▼
                       Display Final Answer
```

---

## Architecture Components

### 1. User Question

Natural language question.

---

### 2. Query Embedding

Convert question into vector.

---

### 3. Retrieval

Search semantic vector space.

---

### 4. Context Generation

Extract product descriptions and features.

---

### 5. Prompt Construction

Inject retrieved content into prompt.

---

### 6. Response Generation

Generate grounded answer using OpenAI Chat API.

---

## Example

### User Question

```text
Which laptop is best for coding and battery life?
```

### Retrieved Products

```text
1. ThinkPad X1 Carbon
2. MacBook Air M3
3. Dell XPS 13
```

### Generated Answer

```text
Based on the retrieved product information,
ThinkPad X1 Carbon appears to be the best option
for coding and battery life due to its lightweight
design, developer-friendly features, and excellent
battery performance.

MacBook Air M3 is also a strong alternative because
of its exceptional battery life and portability.
```

---

## Expected Outcome

✅ User questions converted into embeddings

✅ Product vectors searched semantically

✅ Relevant products retrieved

✅ Context-based prompts created

✅ GPT-powered grounded answers generated

✅ Mini RAG system implemented

---

# Final Outcome

At the end of all four phases, you will have built:

✅ Product Embedding Pipeline

✅ Semantic Search Engine

✅ Product Recommendation Engine

✅ Retrieval-Augmented Generation (RAG) System

### Complete AI Workflow

```text
Product Dataset
       ↓
Phase 01
Embeddings Generation
       ↓
Stored Product Vectors
       ↓
Phase 02
Semantic Search
       ↓
Phase 03
Recommendations
       ↓
Phase 04
RAG Question Answering
       ↓
AI-Powered E-Commerce Intelligence System
```