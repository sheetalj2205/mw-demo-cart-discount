from shop.cart import Cart


def test_total_with_a_15_percent_discount_rounds_to_the_nearest_cent():
    # 1999 cents at 15% off is 1699.15 cents, which rounds to 1699.
    cart = Cart(percent_off=15)
    cart.add("book", 1999)
    assert cart.total() == 1699
