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
    if name not in cart:
        raise KeyError(f"Item '{name}' not found in cart")
    del cart[name]
    return cart

