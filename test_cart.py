from cart import *
from cart import ..., remove_item


def test_existing():
    assert add_item({}, "pen", 2) == {"pen": 2}
    assert total_price({"pen": 2}, {"pen": 1.5}) == 3.0
    assert item_count({"pen": 2, "book": 1}) == 3
    assert cheapest_price({"pen": 1.5, "book": 12.0}) == 1.5


# Add one test function per story below, for example:
# def test_remove_item():
#     assert remove_item({"pen": 2, "book": 1}, "pen") == {"book": 1}

def test_format_receipt():
    cart = {"pen": 2, "book": 1}
    prices = {"pen": 1.5, "book": 4.0}

    expected = (
        "pen x 2 = 3.0\n"
        "book x 1 = 4.0\n"
        "Total: 7.0"
    )

    assert format_receipt(cart, prices) == expected


if __name__ == "__main__":
    # every test_* function in this file runs here
    for name, fn in list(globals().items()):
        if name.startswith("test_") and callable(fn):
            fn()
    print("OK")

    def test_remove_item(self):
        cart = {"apple": 2, "banana": 1}
        cart = remove_item(cart, "apple")
        self.assertNotIn("apple", cart)
        self.assertEqual(cart["banana"], 1)

    def test_remove_nonexistent_item_raises(self):
        cart = {"apple": 1}
        with self.assertRaises(KeyError):
            remove_item(cart, "orange")

