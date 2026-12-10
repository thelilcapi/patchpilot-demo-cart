from cart import calculate_total

def test_basic_total():
    assert calculate_total([{"price": 50.0, "qty": 2}]) == 100.0
