import streamlit as st
from services import search_service
from services import recommendation_service
from services import rag_service
import pandas as pd
import json
from typing import List, Dict
# Initialize App Layout configurations
st.set_page_config(
    page_title="Semantic Search UI version",
    layout="wide"
)

st.title("Semantic Search UI version")
st.caption(
    "A UI version of semantic search with multiple options."
)

tab1, tab2, tab3 = st.tabs(["Semantic search", "Recommendations", "RAG reasoning"])

# Tab 1 content
with tab1:
    st.write("Semantic Search.")
    
    user_input = st.text_area(
    "User Query Prompt",
    "Analyze this stack trace block and propose fixes...",
    height=100
    )
    result_container = st.container()
    if st.button("Search semantically"):
        if not user_input.strip():
            st.warning(
                "Please provide input text within the User Query prompt."
            )

        else:
            st.markdown("### Streaming Server Output:")
            
            
            results = search_service.search_products(user_input)

            for index, product in enumerate(results, start=1):
                with st.expander(
                    f"#{index} {product['name']} • Score {product['similarity']:.4f}"
                ):
                    st.write(f"**ID:** {product['id']}")
                    st.write(f"**Category:** {product['category']}")
                    st.write(f"**Price:** ${product['price']:,.2f}")
                    st.write(f"**Description:** {product['description']}")

# Tab 2 content
with tab2:
    st.write("Recommendations")

    with open("data/products.json", "r") as file:
        product_data = json.load(file)

    product_names = [product["name"] for product in product_data]

    selected_product = st.selectbox(
        "Select a product:",
        product_names
    )

    if st.button("Find Neighbours"):
        product = next(
            (p for p in product_data if p["name"] == selected_product),
            None
        )
        
        if product:
            target_product, recommendations = (
                recommendation_service.get_product_recommendations(product["id"])
            )
            st.success("neighbours found with top-k values")
            st.subheader(f"Selected Product: {target_product['name']}")

            for idx, item in enumerate(recommendations, start=1):
                st.write(f"### Recommendation {idx}")
                st.write(f"**Product ID:** {item['id']}")
                st.write(f"**Category:** {item['category']}")
                st.write(f"**Price:** ${item['price']:.2f}")
                st.write(f"**Similarity:** {item['similarity']:.4f}")
                st.write(f"**Description:** {item['description']}")
                st.divider()

           

with tab3:
    
    st.write("RAG system.")
    
    user_input_tab3 = st.text_area(
        "User Query Prompt for RAG",
        "Analyze this stack trace block and propose fixes...",
        height=100
    )

    if st.button("Analyse"):
        resultforrag = rag_service.answer_product_question(user_input_tab3)

        st.success("Results from RAG system")

        # Retrieved Product Context
        with st.expander("Retrieved Product Context (Top 3 Items)"):
            for item in resultforrag["context"]:
                st.write(f"**{item['name']}** ({item['id']})")
                st.write(f"Category: {item['category']}")
                st.write(f"Price: ${item['price']:.2f}")
                st.write(f"Similarity: {item['similarity']:.4f}")
                st.write(item["description"])
                st.divider()

        # AI Answer
        st.subheader("AI-Generated Answer")
        st.markdown(resultforrag["answer"])


    