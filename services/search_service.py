import os
from services.embedding_service import get_query_embedding
from utils.loader import load_json
from utils.similarity import cosine_similarity
from typing import List, Dict
EMBEDDINGS_FILE_PATH = os.path.join("embeddings", "product_embeddings.json")

def search_products(query: str, top_k: int = 5) -> List[dict]:

    if not os.path.exists(EMBEDDINGS_FILE_PATH):
        raise FileNotFoundError(
            "Embeddings not found. Run Phase 1 first."
        )

    products_data = load_json(EMBEDDINGS_FILE_PATH)

    query_vector = get_query_embedding(query)

    scored_products = []

    for item in products_data:
        score = cosine_similarity(query_vector, item["embedding"])

        scored_products.append({
            "id": item["id"],
            "name": item["name"],
            "category": item["category"],
            "price": item["price"],
            "description": item["description"],
            "similarity": score
        })

    scored_products.sort(key=lambda x: x["similarity"], reverse=True)

    return scored_products[:top_k]


def display_search_results(query: str, results: List[Dict]):
    print("\n" + "=" * 50)
    print(f" 🔍 SEMANTIC SEARCH RESULTS")
    print("=" * 50)
    print(f"Query: \"{query}\"\n")

    if not results:
        print("No matching products found.")
        return

    for rank, item in enumerate(results, start=1):
        print(f"Rank {rank}: {item['name']} ({item['category']})")
        print(f"  ├── Product ID : {item['id']}")
        print(f"  ├── Price      : ${item['price']:.2f}")
        print(f"  ├── Similarity : {item['similarity']:.4f}")
        print(f"  └── Summary    : {item['description']}")
        print("-" * 50)

