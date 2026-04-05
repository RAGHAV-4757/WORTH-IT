import requests

SERP_API_KEY = "569668a6754ff69fef526cb51860713bdf63d22b6af38b98042b3cda81a0d739"

def extract_price(price_string):
    if not price_string:
        return 0

    cleaned = (
        price_string
        .replace("₹", "")
        .replace(",", "")
        .strip()
    )

    try:
        return float(cleaned)
    except:
        return 0


def search_google_shopping(query):

    url = "https://serpapi.com/search.json"

    params = {
        "engine": "google_shopping",
        "q": query,
        "gl": "in",
        "hl": "en",
        "api_key": SERP_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    products = []

    for item in data.get("shopping_results", []):

        products.append({
            "name": item.get("title"),
            "listed_price": extract_price(item.get("price")),
            "bank_discount": 0,
            "cashback": 0,
            "coupon": 0,
            "rating": item.get("rating", 4),
            "review_count": item.get("reviews", 100),
            "source": item.get("source"),
            "link": item.get("product_link") or item.get("link"),
            "image": item.get("thumbnail")
        })

    return products