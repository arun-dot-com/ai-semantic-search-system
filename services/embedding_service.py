import os
from typing import List  
from dotenv import load_dotenv
from openai import OpenAI
from utils.loader import load_json, save_json

load_dotenv()

CLIENT = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

RAW_DATA_PATH = os.path.join("data", "products.json")
OUTPUT_DATA_PATH = os.path.join("embeddings", "product_embeddings.json")

def format_product_text(product: dict) -> str:
    return (
        f"Product Name: {product['name']}. "
        f"Category: {product['category']}. "
        f"Price: ${product['price']}. "
        f"Description: {product['description']}"
    )

def generate_and_save_embeddings() -> None:
    print("\n[Phase 1] Starting Embedding Generation Engine...")
    
    products = load_json(RAW_DATA_PATH)
    total_products = len(products)
    print(f"-> Loaded {total_products} products from '{RAW_DATA_PATH}'.")

    input_texts = [format_product_text(p) for p in products]

    print(f"-> Requesting vector embeddings using model: '{MODEL}'...")
    
    response = CLIENT.embeddings.create(
        model=MODEL,
        input=input_texts
    )

    embedded_data = []
    for i, product in enumerate(products):
        vector = response.data[i].embedding
        embedded_item = {
            "id": product["id"],
            "name": product["name"],
            "category": product["category"],
            "price": product["price"],
            "description": product["description"],
            "embedding_text": input_texts[i],
            "embedding": vector
        }
        embedded_data.append(embedded_item)

    save_json(OUTPUT_DATA_PATH, embedded_data)

    print("\n" + "-"*35)
    print("      Phase 1 Complete!")
    print("-"*35)
    print(f"Products Processed : {total_products}")
    print(f"Embedding Model    : {MODEL}")
    print(f"Vector Dimensions  : {len(embedded_data[0]['embedding'])}")
    print(f"Output File Path   : {OUTPUT_DATA_PATH}")
    print("Saved Successfully!\n")

def get_query_embedding(query_text: str) -> List[float]:
    """Generates a 1536-dimensional vector embedding for a single search string."""
    response = CLIENT.embeddings.create(
        model=MODEL,
        input=[query_text]
    )
    return response.data[0].embedding

if __name__ == "__main__":
    generate_and_save_embeddings()
