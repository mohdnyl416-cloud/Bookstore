
from bookstore import calculate_bill


def test_discount_for_5_books():
    bill = calculate_bill(5, 200)
    assert bill["total_amount"] == 1000
    assert bill["discount"] == 0
    assert bill["final_amount"] == 1000


def test_discount_for_6_books():
    bill = calculate_bill(6, 200)
    assert bill["total_amount"] == 1200
    assert bill["discount"] == 60
    assert bill["final_amount"] == 1140


def test_discount_for_10_books():
    bill = calculate_bill(10, 200)
    assert bill["discount_rate"] == 5
    assert bill["discount"] == 100
    assert bill["final_amount"] == 1900


def test_discount_for_15_books():
    bill = calculate_bill(15, 200)
    assert bill["total_amount"] == 3000
    assert bill["discount"] == 300
    assert bill["final_amount"] == 2700


def test_discount_for_more_than_20_books():
    bill = calculate_bill(25, 200)
    assert bill["total_amount"] == 5000
    assert bill["discount"] == 750
    assert bill["final_amount"] == 4250


def test_invalid_quantity():
    try:
        calculate_bill(0, 200)
        assert False
    except ValueError:
        assert True
