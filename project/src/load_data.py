import csv
from pathlib import Path


def load_products(filepath: str | Path) -> list[dict]:
    """Читает каталог товаров из CSV и приводит числовые поля к нужным типам."""
    products = []
    with open(filepath, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            idx = int(row["Index"])
            batch_start = ((idx - 1) // 100) * 100 + 1
            batch_label = f"{batch_start:04d}-{batch_start + 99:04d}"
            products.append(
                {
                    "index": idx,
                    "batch": batch_label,
                    "name": row["Name"].strip(),
                    "brand": row["Brand"].strip(),
                    "category": row["Category"].strip(),
                    "price": float(row["Price"]),
                    "stock": int(row["Stock"]),
                    "availability": row["Availability"].strip(),
                }
            )
    return products
