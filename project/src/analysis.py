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


def top_group(totals: dict[str, float]) -> tuple[str, float]:
    best = max(totals, key=totals.get)
    return best, totals[best]


def calc_avg_inventory_value(products: list[dict]) -> float:
    if not products:
        return 0.0
    return sum(p["price"] * p["stock"] for p in products) / len(products)


def run_numpy_analysis(products: list[dict]) -> None:
    prices = np.array([p["price"] for p in products])
    print("--- NumPy анализ цен ---")
    print("Форма массива цен:", prices.shape)
    print(f"Средняя цена: {prices.mean():.2f}, Максимальная цена: {prices.max():.2f}")

    above_average = prices[prices > prices.mean()]
    print("Товаров дороже среднего:", len(above_average))

    table = np.array([[p["price"], p["stock"]] for p in products])
    print("Форма таблицы (Price, Stock):", table.shape)
    print("Первые 3 строки и 2 столбца:\n", table[:3, :2])


def main() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    data_path = base_dir / "data" / "source.csv"
    out_path = base_dir / "results" / "answers.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    products = load_products(data_path)

    avg_price = calc_average_price(products)
    by_category = sum_stock_value_by(products, "category")
    best_cat, best_cat_val = top_group(by_category)
    by_batch = sum_stock_value_by(products, "batch")
    by_avail = sum_stock_value_by(products, "availability")
    avg_inv_value = calc_avg_inventory_value(products)

    lines = [
        f"Строк в файле: {len(products)}",
        f"Средняя цена товара: {avg_price:.2f} USD",
        f"Категория с наибольшей стоимостью запасов: {best_cat} ({best_cat_val:,.2f} USD)".replace(
            ",", " "
        ),
        "Стоимость запасов по группам позиций (Index):",
    ]
    for b in sorted(by_batch):
        lines.append(f"  {b}: {by_batch[b]:,.2f} USD".replace(",", " "))

    in_stock_val = by_avail.get("in_stock", 0.0)
    disc_val = by_avail.get("discontinued", 0.0)
    lines.extend(
        [
            f"Стоимость товаров в наличии (in_stock): {in_stock_val:,.2f} USD".replace(
                ",", " "
            ),
            f"Стоимость снятых с производства (discontinued): {disc_val:,.2f} USD".replace(
                ",", " "
            ),
            f"Средняя стоимость запаса одной позиции (Price * Stock): {avg_inv_value:,.2f} USD".replace(
                ",", " "
            ),
        ]
    )

    report = "\n".join(lines) + "\n"
    print(report)
    out_path.write_text(report, encoding="utf-8")

    run_numpy_analysis(products)


if __name__ == "__main__":
    main()
