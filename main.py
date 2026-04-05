from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from google_shopping import search_google_shopping
from scoring import (
    calculate_effective_price,
    normalize_prices,
    calculate_score
)
import os

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Search Endpoint
@app.get("/search")
def search(query: str):

    products = search_google_shopping(query)

    if not products:
        return {"error": "No products found"}

    # Calculate effective price
    for p in products:
        p["effective_price"] = calculate_effective_price(p)

    # Normalize prices
    products = normalize_prices(products)

    # Calculate scores
    max_reviews = max(p["review_count"] for p in products)

    for p in products:
        p["final_score"] = calculate_score(p, max_reviews)

    # Sort by AI score
    sorted_products = sorted(
        products,
        key=lambda x: x["final_score"],
        reverse=True
    )

    return {
        "best_overall": sorted_products[0],
        "highest_rated": max(products, key=lambda x: x["rating"]),
        "best_offer": min(products, key=lambda x: x["effective_price"]),
        "all_products": sorted_products
    }

# Serve Frontend
@app.get("/")
def serve_index():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "index.html")
    return FileResponse(file_path)