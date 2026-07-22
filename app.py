import sys
from utils.menu import print_banner, print_menu
from services.embedding_service import generate_and_save_embeddings
from services.search_service import search_products, display_search_results
from services.recommendation_service import get_product_recommendations, display_recommendations
from services.rag_service import answer_product_question, display_rag_results

def main():
    print_banner()
    while True:
        print_menu()
        choice = input("Choice : ").strip()

        if choice == "1":
            print("\n--- Semantic Search Mode ---")
            query = input("Enter your search query:\n> ").strip()
            
            if not query:
                print("\n[!] Search query cannot be empty.")
                continue

            try:
                print("\nGenerating query embedding and calculating vector similarities...")
                results = search_products(query, top_k=5)
                display_search_results(query, results)
            except FileNotFoundError as e:
                print(f"\n[Error] {e}")
            except Exception as e:
                print(f"\n[Unexpected Error] {e}")

        elif choice == "2":
            print("\n--- Product Recommendation Mode ---")
            product_id = input("Enter Product ID (e.g., P101, P103, P107):\n> ").strip()
            
            if not product_id:
                print("\n[!] Product ID cannot be empty.")
                continue

            try:
                print(f"\nFetching vector representation for '{product_id}' and calculating recommendations...")
                target, recs = get_product_recommendations(product_id, top_k=5)
                display_recommendations(target, recs)
            except FileNotFoundError as e:
                print(f"\n[Error] {e}")
            except ValueError as e:
                print(f"\n[Invalid Input] {e}")
            except Exception as e:
                print(f"\n[Unexpected Error] {e}")

        elif choice == "3":
            print("\n--- RAG Question Answering Mode ---")
            question = input("Ask your product question:\n> ").strip()

            if not question:
                print("\n[!] Question cannot be empty.")
                continue

            try:
                print("\nRetrieving grounded context and generating answer...")
                rag_output = answer_product_question(question, top_k=3)
                display_rag_results(rag_output)
            except FileNotFoundError as e:
                print(f"\n[Error] {e}")
            except Exception as e:
                print(f"\n[Unexpected Error] {e}")

        elif choice == "4":
            generate_and_save_embeddings()
        elif choice == "5":
            print("\nExiting AI Semantic Search Studio. Goodbye!")
            sys.exit(0)
        else:
            print("\nInvalid choice. Please select an option between 1 and 5.")

if __name__ == "__main__":
    main()
