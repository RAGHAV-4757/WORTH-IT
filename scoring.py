import math

def calculate_effective_price(product):
    return (
        product["listed_price"]
        - product.get("bank_discount", 0)
        - product.get("cashback", 0)
        - product.get("coupon", 0)
    )

def normalize_prices(products):
    prices = [p["effective_price"] for p in products]
    min_price = min(prices)
    max_price = max(prices)

    for p in products:
        if max_price == min_price:
            p["price_score"] = 1
        else:
            p["price_score"] = (
                max_price - p["effective_price"]
            ) / (max_price - min_price)

    return products

def calculate_score(product, max_reviews):
    rating_score = product["rating"] / 5

    offer_score = (
        product["listed_price"] - product["effective_price"]
    ) / product["listed_price"]

    review_confidence = (
        math.log(product["review_count"] + 1)
        / math.log(max_reviews + 1)
    )

    score = (
        0.30 * rating_score +
        0.40 * product["price_score"] +
        0.20 * offer_score +
        0.10 * review_confidence
    )

    return round(score, 4)