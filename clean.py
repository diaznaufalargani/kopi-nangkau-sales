"""Recover missing product names and prices in the Kopi NangKau sales file.

python clean.py                    runs on six invented rows
python clean.py path/to/sales.csv
Each product has one price per year (2% higher every year), so a price identifies its product.
"""
import sys

import numpy as np
import pandas as pd

BASE_PRICE = {"Espresso": 22000, "Latte": 28000, "Cappuccino": 25000,
              "Americano": 21000, "Croissant": 18000, "Donat": 15000}


def price(product, year):
    return np.floor(BASE_PRICE[product] * (1 + 0.02 * (year - 2021)))


def demo():
    rows = [(2021, "Januari", 1, "Latte", 10, 28000), (2021, "Januari", 1, "Latte", 10, 28000),
            (2022, "Januari", 1, None, 8, 28560), (2023, "Januari", 1, "Espresso", 9, None),
            (2023, "Januari", 2, None, 7, None), (2023, "Januari", 3, "Donat", None, 15600)]
    return pd.DataFrame(rows, columns=["Tahun", "Bulan", "Tanggal", "Produk", "Unit_Terjual", "Harga_Per_Unit"])


def clean(data):
    """Return the usable rows and a count of what was recovered or removed."""
    out = data.copy()
    lookup = {(price(p, y), y): p for p in BASE_PRICE for y in out.Tahun.unique()}

    no_price = out.Harga_Per_Unit.isna() & out.Produk.notna()
    no_name = out.Produk.isna() & out.Harga_Per_Unit.notna()
    out.loc[no_price, "Harga_Per_Unit"] = [price(p, y) for p, y in out.loc[no_price, ["Produk", "Tahun"]].values]
    out.loc[no_name, "Produk"] = [lookup.get((h, y)) for h, y in out.loc[no_name, ["Harga_Per_Unit", "Tahun"]].values]

    out = out.dropna(subset=["Produk", "Harga_Per_Unit", "Unit_Terjual"]).drop_duplicates()
    out["Pendapatan"] = out.Unit_Terjual * out.Harga_Per_Unit
    return out, {"rows_in": len(data), "prices_recovered": int(no_price.sum()), "names_recovered": int(no_name.sum()),
                 "rows_removed": len(data) - len(out), "rows_out": len(out)}


def growth(sales, first=2021, last=2023):
    """Split revenue growth into units sold and revenue per unit, in percent."""
    year = sales.groupby("Tahun")[["Unit_Terjual", "Pendapatan"]].sum()
    year["per_unit"] = year.Pendapatan / year.Unit_Terjual
    change = (year.loc[last] / year.loc[first] - 1) * 100
    return change.rename({"Unit_Terjual": "units", "Pendapatan": "revenue", "per_unit": "revenue_per_unit"}).round(1)


if __name__ == "__main__":
    source = pd.read_csv(sys.argv[1], sep=None, engine="python") if len(sys.argv) > 1 else demo()
    sales, report = clean(source)
    print(report)
    print(growth(sales).to_string())
