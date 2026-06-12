import json

# Load products once when the server starts
with open("data/products.json", "r") as f:
    PRODUCTS = json.load(f)


def get_recommendations(query):
    """
    Simple keyword-based recommendation engine.
    Returns matching products.
    If no match is found, returns top 3 products.
    """

    query = query.lower().strip()

    if not query:
        return PRODUCTS[:3]

    results = []

    # Split user query into words
    query_words = query.split()

    for product in PRODUCTS:
        product_name = product["name"].lower()

        # Match if any query word exists in product name
        if any(word in product_name for word in query_words):
            results.append(product)

    # Remove duplicates
    unique_results = []
    seen_ids = set()

    for product in results:
        if product["id"] not in seen_ids:
            unique_results.append(product)
            seen_ids.add(product["id"])

    # If no products found, return default recommendations
    if not unique_results:
        return PRODUCTS[:3]

    return unique_results