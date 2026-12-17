"""Clean the data with Pandas/NumPy and write an Excel report."""
import numpy as np
import pandas as pd


def clean(products):
    df = pd.DataFrame(products).drop_duplicates(subset="url").dropna(subset=["price"])
    df["price"] = df["price"].astype(float)
    return df.reset_index(drop=True)


def write_excel(products, drops, path="report.xlsx"):
    df = clean(products)
    summary = pd.DataFrame(
        {
            "metric": ["products", "avg_price", "median_price", "min_price", "max_price"],
            "value": [
                len(df),
                round(float(np.mean(df["price"])), 2),
                round(float(np.median(df["price"])), 2),
                df["price"].min(),
                df["price"].max(),
            ],
        }
    )
    with pd.ExcelWriter(path) as xl:
        df.to_excel(xl, sheet_name="products", index=False)
        summary.to_excel(xl, sheet_name="summary", index=False)
        pd.DataFrame(drops, columns=["name", "old_price", "new_price"]).to_excel(
            xl, sheet_name="price_drops", index=False
        )
    return path
