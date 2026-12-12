from pathlib import Path
import matplotlib.pyplot as plt
from load_data import load_products
from analysis import sum_stock_value_by

def build_charts() -> None:
    base_dir = Path(__file__).resolve().parent.parent
    products = load_products(base_dir / "data" / "source.csv")
    charts_dir = base_dir / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    # 1. Линия: стоимость запасов по группам позиций (Index 1-100, 101-200...)
    by_batch = sum_stock_value_by(products, "batch")
    batches = sorted(by_batch.keys())
    batch_vals = [by_batch[b] / 1_000_000 for b in batches]

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(batches, batch_vals, marker="o", linewidth=2, color="royalblue")
    ax.set_title("Стоимость складских запасов по группам каталога (Index)")
    ax.set_xlabel("Диапазон Index")
    ax.set_ylabel("Стоимость запасов, млн USD")
    ax.grid(True, linestyle="--", alpha=0.5)
    plt.xticks(rotation=30)
    fig.savefig(charts_dir / "by_order.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбцы: топ-10 категорий по стоимости запасов (ось Y с нуля)
    by_cat = sum_stock_value_by(products, "category")
    top10 = sorted(by_cat.items(), key=lambda item: item[1], reverse=True)[:10]
    cats = [item[0] for item in top10]
    cat_vals = [item[1] / 1_000_000 for item in top10]