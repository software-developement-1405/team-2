from cart import *


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0
    assert item_count({"pen": 2, "book": 1}) == 3
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5


def test_format_receipt():
    cart = {"pen": 2, "book": 1}
    prices = {"pen": 1.5, "book": 4.0}

    expected = (
        "pen x 2 = 3.0\n"
        "book x 1 = 4.0\n"
        "Total: 7.0"
    )

    assert format_receipt(cart, prices) == expected


def test_remove_item():
    assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}
    assert remove_item({"book": 1}, "pen") == {"book": 1}

def test_shipping_cost():
    assert shipping_cost(49.99) == 4.99
    assert shipping_cost(50) == 0

def test_is_empty():
    assert is_empty({}) is True
    assert is_empty({"apple": 1}) is False

def test_most_expensive_item():
    prices = {"apple": 10, "banana": 25, "orange": 15}
    cart = {"apple": 2, "banana": 1}
    assert most_expensive_item(cart, prices) == "banana"
    assert most_expensive_item({}, prices) is None

if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")
    
    
def test_price_with_vat():
    assert price_with_vat(100) == 120.0
    assert price_with_vat(50, 0.1) == 55.0
    assert price_with_vat(10, 0.15) == 11.5
    assert price_with_vat(10.123, 0.2) == 12.15



def test_apply_coupon_code():
    assert apply_coupon_code(200, "OFF10") == 180.0
    assert apply_coupon_code(200, "OFF20") == 160.0
    assert apply_coupon_code(200, "XYZ") == 200
