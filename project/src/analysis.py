from pathlib import Path
import numpy as np
from load_data import load_products


def calc_average_price(products: list[dict]) -> float:
    if not products:
        return 0.0
    return sum(p["price"] for p in products) / len(products)


def sum_stock_value_by(products: list[dict], key: str) -> dict[str, float]:
    totals: dict[str, float] = {}
    for p in products:
        group = p[key]
        totals[group] = totals.get(group, 0.0) + p["price"] * p["stock"]
    return totals
