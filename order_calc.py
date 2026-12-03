def calculate_order_total(items, has_student_card=False):
    if not items:
        raise ValueError("Список блюд не может быть пустым")
    total = sum(price * qty for price, qty in items)
    if has_student_card and total >= 200:
        total = round(total * 0.85, 2)
    return total


def is_preorder_time_valid(hour):
    return 8 <= hour <= 16
