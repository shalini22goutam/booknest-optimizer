'''
Question 6

Testing with pytest. Write pytest tests for the four functions in
pricing.py. Cover the normal cases and the edge cases: a zero discount, a full discount, and
the delivery-fee threshold boundary. Acceptance criteria: a test_*.py file with several
assertions including edge cases; pytest runs green.
'''

from pricing_module.pricing import member_price, add_gst, delivery_fee,loyalty_points


def test_member_price():
    assert member_price(1000, 10) == 900

def test_member_price_zero_discount():
    assert member_price(1000, 0) == 1000

def test_member_price_full_discount():
    assert member_price(1000, 100) == 0

def test_add_gst():
    assert add_gst(1000, 5) == 1050.0 

def test_delivery_fee():
    assert delivery_fee(300) == 40

def test_delivery_fee_above_threshold():
    assert delivery_fee(600) == 0

def test_delivery_fee_at_threshold():
    assert delivery_fee(500) == 0

def test_loyalty_points():
    assert loyalty_points(950) == 9

def test_loyalty_points_zero():
    assert loyalty_points(0) == 0

def test_loyalty_points_boundary():
    assert loyalty_points(99) == 0


