


import os
from typing import Dict, List
from dotenv import load_dotenv
from openai import OpenAI
from services.search_service import search_products

load_dotenv()

CLIENT = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o-mini")


def build_rag_prompt(question: str, context_products: List[Dict]) -> str:
    """
    Constructs a structured prompt containing retrieved context snippets 
    and explicit instructions to restrict the response to provided facts.
    """
    context_str = ""
    for i, p in enumerate(context_products, start=1):
        context_str += (
            f"Product {i}:\n"
            f"- Name: {p['name']}\n"
            f"- Category: {p['category']}\n"
            f"- Price: ${p['price']:.2f}\n"
            f"- Description: {p['description']}\n\n"
        )

    prompt = f"""
You are an intelligent e-commerce shopping assistant. Answer the user's question using ONLY the retrieved product context provided below.

--- RETRIEVED PRODUCT CONTEXT ---
{context_str}
--------------------------------

USER QUESTION:
{question}

INSTRUCTIONS:
1. Answer strictly using information from the retrieved products above.
2. If the retrieved context does not contain enough information to answer the question, state politely that the catalog does not have sufficient details.
3. Keep the answer clear, helpful, and concise.
"""
    return prompt.strip()


def answer_product_question(question: str, top_k: int = 3) -> Dict:
    """
    Retrieves relevant product context via vector search and generates 
    a grounded answer using the OpenAI Chat Completion API.
    """
    # Step 1: Retrieval - Find top_k relevant context products
    retrieved_products = search_products(question, top_k=top_k)

    if not retrieved_products:
        return {
            "question": question,
            "context": [],
            "answer": "No relevant products found in the catalog to answer your query."
        }

    # Step 2: Augment - Build prompt with injected context
    prompt = build_rag_prompt(question, retrieved_products)

    # Step 3: Generation - Request grounded response from LLM
    response = CLIENT.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a factual product advisory assistant. Rely strictly on provided context."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    answer = response.choices[0].message.content

    return {
        "question": question,
        "context": retrieved_products,
        "answer": answer
    }


def display_rag_results(rag_output: Dict) -> None:
    """Formats and prints RAG retrieved context and generated answer."""
    print("\n" + "=" * 50)
    print(" 🤖 RAG QUESTION ANSWERING SYSTEM")
    print("=" * 50)
    print(f"Question: \"{rag_output['question']}\"\n")

    print("--- Retreived Context (Top Matches) ---")
    for i, item in enumerate(rag_output["context"], start=1):
        print(f"[{i}] {item['name']} | Price: ${item['price']:.2f} | Similarity: {item['similarity']:.4f}")

    print("\n" + "-" * 50)
    print(" 💡 AI Generated Response")
    print("-" * 50)
    print(rag_output["answer"])
    print("=" * 50 + "\n")
