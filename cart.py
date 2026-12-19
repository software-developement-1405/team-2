"""Shopping cart helpers."""


def add_item(cart, name, qty=1):
    cart[name] = cart.get(name, 0) + qty
    return cart


def total_price(cart, prices):
    total = 0
    for name, qty in cart.items():
        total += prices[name] * qty
    return round(total, 2)


def item_count(cart):
    return sum(cart.values())


def cheapest_price(prices):
    return min(prices.values())


def format_receipt(cart, prices):
    lines = []

    for name, qty in cart.items():
        item_total = prices[name] * qty
        lines.append(f"{name} x {qty} = {item_total}")

    lines.append(f"Total: {total_price(cart, prices)}")

    return "\n".join(lines)

def remove_item(cart, name):
    cart.pop(name, None)
    return cart


def shipping_cost(total):
    return 0 if total >= 50 else 4.99


def price_with_vat(total, rate=0.2):
    result = total * (1 + rate)
    return round(result, 2)

def is_empty(cart):
    return len(cart) == 0

def most_expensive_item(cart, prices):
    if not cart:
        return None
    return max(cart.keys(), key=lambda item: prices.get(item, 0))


def apply_coupon_code(total, code):
    rates = {"OFF10": 0.10, "OFF20": 0.20}
    return round(total * (1 - rates.get(code, 0)), 2)
