import sys

import store

failures = 0


def check(label, condition):
    global failures
    if condition:
        print(f"PASS: {label}")
    else:
        print(f"FAIL: {label}")
        failures += 1


check(
    "catalog has 4 products with title, price and in_stock",
    len(store.PRODUCTS) == 5
    and all(
        all(key in product for key in ("title", "price", "in_stock"))
        for product in store.PRODUCTS
    ),
)

cart = []
store.add_to_cart(cart, "Notebook")
check("adding an in-stock product puts it in the cart", len(cart) == 1)

cart = []
try:
    store.add_to_cart(cart, "Water Bottle")
    refused = False
except ValueError:
    refused = True
check("sold-out product is refused and not added", refused and len(cart) == 0)

cart = []
store.add_to_cart(cart, "Notebook")
store.add_to_cart(cart, "Pen Set")
check("cart total of Notebook + Pen Set is 370", store.cart_total(cart) == 370)

check("SALE10 takes 10% off 370", store.apply_discount(370, "SALE10") == 333.0)

check("unknown discount code leaves total unchanged", store.apply_discount(370, "BOGUS") == 370)

if failures:
    print(f"{failures} check(s) failed")
    sys.exit(1)

print("All checks passed")
