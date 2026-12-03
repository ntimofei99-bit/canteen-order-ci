import pytest
from order_calc import calculate_order_total, is_preorder_time_valid


def test_calculate_order_total_regular():
    assert calculate_order_total([(120, 1), (45, 2)]) == 210


def test_calculate_order_total_with_discount():
    assert calculate_order_total([(150, 2)], has_student_card=True) == 255.0


def test_calculate_order_empty_items():
    with pytest.raises(ValueError):
        calculate_order_total([])


def test_is_preorder_time_valid():
    assert is_preorder_time_valid(12) is True
    assert is_preorder_time_valid(19) is False
