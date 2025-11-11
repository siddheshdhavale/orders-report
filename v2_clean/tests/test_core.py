# Unit tests written with pytest for repeatable verification
from orders_report.core import Order, build_report, top_items


def test_build_report_basic():
    orders = [
        Order("1", "A", "X", "C1", 1, 10.0, "2025-01-01"),
        Order("2", "B", "Y", "C2", 2, 5.0, "2025-01-02"),  # amount 10
    ]
    r = build_report(orders)
    assert r.total_revenue == 20.0
    assert r.order_count == 2
    assert r.average_order_value == 10.0
    assert r.revenue_by_category["C1"] == 10.0
    assert r.revenue_by_category["C2"] == 10.0


def test_top_items_ordering():
    orders = [
        Order("1", "A", "Mouse", "Peripherals", 1, 25.0, "2025-01-01"),
        Order("2", "B", "Laptop", "Computers", 1, 900.0, "2025-01-02"),
        Order("3", "C", "Monitor", "Displays", 2, 150.0, "2025-01-03"),
    ]
    r = build_report(orders)
    names = [n for n, _ in top_items(r.revenue_by_item, 3)]
    assert names == ["Laptop", "Monitor", "Mouse"]
