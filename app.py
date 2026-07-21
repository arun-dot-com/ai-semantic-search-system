import sys
from utils.menu import print_banner, print_menu
from services.embedding_service import generate_and_save_embeddings
from services.search_service import search_products, display_search_results

def main():
    print_banner()

    while True:
        print_menu()
        choice = input("Choice : ").strip()
        if choice == "1":
            print("\n--- Semantic Search Mode ---")

            query = input("Enter your search query:\n> ").strip()

            if not query:
                print("Query cannot be empty")
                continue

            try:
                results = search_products(query, top_k=5)
                display_search_results(query, results)
            except Exception as e:
                print(f"Error: {e}")

        if choice == "4":
            generate_and_save_embeddings()
        elif choice == "5":
            print("Exiting...")
            sys.exit(0)
        else:
            print("Option reserved for next phases")

if __name__ == "__main__":
    main()