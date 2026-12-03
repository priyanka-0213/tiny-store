PRODUCTS = [
    {"title": "Notebook", "price": 120, "in_stock": True},
    {"title": "Pen Set", "price": 250, "in_stock": True},
    {"title": "Water Bottle", "price": 450, "in_stock": False},
    {"title": "Backpack", "price": 1200, "in_stock": True},
  {"title": "Pencil", "price": 20, "in_stock": True},
]


def add_to_cart(cart, title):
    product = next((p for p in PRODUCTS if p["title"] == title), None)
    if product is None:
        raise ValueError(f"Unknown product: {title}")
    if not product["in_stock"]:
        raise ValueError(f"{title} is sold out")
    cart.append(product)
    return product


def cart_total(cart):
    total = 0
    for product in cart:
        total += product["price"]
    return total


def apply_discount(total, code):
    if code == "SALE10":
        return round(total * 0.9, 2)
    return total
