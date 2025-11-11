from __future__ import annotations

from dataclasses import dataclass   # for structured immutable data
from typing import Dict, Iterable, List, Tuple  # type hints for clarity and static hints
import csv
from collections import defaultdict


# data class for representing each order record
@dataclass(frozen=True)
class Order:
    order_id: str
    customer: str
    item: str
    category: str
    quantity: int
    price: float
    date: str  # keep as string for this demo


# data class for computed report values
@dataclass
class Report:
    total_revenue: float
    order_count: int
    revenue_by_category: Dict[str, float]
    revenue_by_item: Dict[str, float]

    @property
    def average_order_value(self) -> float:
        return 0.0 if self.order_count == 0 else self.total_revenue / self.order_count


# function with explicit type hints for static analysis (mypy)
def load_orders(csv_path: str) -> List[Order]:
    orders: List[Order] = []
    with open(csv_path, newline="") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            orders.append(
                Order(
                    order_id=row["order_id"],
                    customer=row["customer"],
                    item=row["item"],
                    category=row["category"],
                    quantity=int(row["quantity"]),
                    price=float(row["price"]),
                    date=row["date"],
                )
            )
    return orders


def build_report(orders: Iterable[Order]) -> Report:
    total = 0.0
    by_cat: Dict[str, float] = defaultdict(float)
    by_item: Dict[str, float] = defaultdict(float)

    count = 0
    for o in orders:
        amount = o.quantity * o.price
        total += amount
        by_cat[o.category] += amount
        by_item[o.item] += amount
        count += 1

    #All results rounded for consistency and readability
    return Report(
        total_revenue=round(total, 2),
        order_count=count,
        revenue_by_category=dict(sorted(by_cat.items())),
        revenue_by_item=dict(sorted(by_item.items(), key=lambda kv: kv[1], reverse=True)),
    )


def top_items(revenue_by_item: Dict[str, float], n: int = 5) -> List[Tuple[str, float]]:
    return list(revenue_by_item.items())[:n]
