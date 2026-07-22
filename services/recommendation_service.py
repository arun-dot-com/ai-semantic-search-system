import os
from typing import List, Dict, Tuple
from utils.loader import load_json
from utils.similarity import cosine_similarity

EMBEDDINGS_FILE_PATH = os.path.join("embeddings", "product_embeddings.json")

def get_product_recommendations(product_id: str, top_k: int = 5) -> Tuple[Dict, List[Dict]]:
    """
    Finds nearest neighbor products in embedding vector space for a given target product.
    
    1. Loads pre-computed product embeddings.
    2. Finds the target product by product_id.
    3. Calculates cosine similarity between target product and all other products.
    4. Excludes the target product itself.
    5. Returns target product details along with top_k recommended products.
    """
    if not os.path.exists(EMBEDDINGS_FILE_PATH):
        raise FileNotFoundError(
            f"Embeddings file not found at '{EMBEDDINGS_FILE_PATH}'. "
            "Please run Phase 1 (Generate Embeddings) first!"
        )

    products_data = load_json(EMBEDDINGS_FILE_PATH)
    
    # Locate target product
    target_product = None
    for p in products_data:
        if p["id"].strip().upper() == product_id.strip().upper():
            target_product = p
            break

    if not target_product:
        raise ValueError(f"Product ID '{product_id}' not found in catalog.")

    target_vector = target_product["embedding"]

    # Calculate similarity against all other products
    recommendations = []
    for item in products_data:
        # Exclude the query product itself
        if item["id"].strip().upper() == target_product["id"].strip().upper():
            continue

        similarity_score = cosine_similarity(target_vector, item["embedding"])
        
        rec_item = {
            "id": item["id"],
            "name": item["name"],
            "category": item["category"],
            "price": item["price"],
            "description": item["description"],
            "similarity": similarity_score
        }
        recommendations.append(rec_item)

    # Sort descending by similarity score
    recommendations.sort(key=lambda x: x["similarity"], reverse=True)

    return target_product, recommendations[:top_k]


def display_recommendations(target_product: Dict, recommendations: List[Dict]) -> None:
    """Formats and displays product recommendations."""
    print("\n" + "=" * 50)
    print(f" 🛍️ PRODUCT RECOMMENDATIONS ENGINE")
    print("=" * 50)
    print(f"Selected Product : {target_product['name']} (ID: {target_product['id']})")
    print(f"Category         : {target_product['category']}")
    print(f"Price            : ${target_product['price']:.2f}")
    print(f"Description      : {target_product['description']}\n")
    print("-" * 50)
    print(f"Top {len(recommendations)} Recommended Products (Nearest Vector Neighbors):")
    print("-" * 50)

    for rank, item in enumerate(recommendations, start=1):
        print(f"Recommendation {rank}: {item['name']} ({item['category']})")
        print(f"  ├── Product ID : {item['id']}")
        print(f"  ├── Price      : ${item['price']:.2f}")
        print(f"  ├── Similarity : {item['similarity']:.4f}")
        print(f"  └── Summary    : {item['description']}")
        print("-" * 50)
