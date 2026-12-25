# Kopi NangKau: did customers buy more, or did prices rise?

**Prices rose. Revenue grew 1.4% from 2021 to 2023 while units sold fell 2.6%.** The higher revenue hid a drop in demand.

[Interactive case study (Indonesian)](https://diaznaufalargani.github.io/#karya-nangkau) · [Slide deck (PDF)](https://diaznaufalargani.github.io/berkas/nangkau.pdf)

![Change from 2021 to 2023: units −2.6%, revenue per unit +4.1%, total revenue +1.4%](images/growth.png)

| | |
| --- | --- |
| **Role** | Individual project: cleaning, analysis, recommendation |
| **Tools** | Python (pandas, matplotlib) |
| **Data** | Practice dataset from the Harisenin Data Analyst Bootcamp, 6,600 sales rows |
| **Context** | Bootcamp mission, graded 100/100 |

## What I found

1. **Growth came from price.** Revenue per unit rose 4.1%, enough to cover the units that were lost.
2. **Only espresso sold more (+0.9%).** Americano fell the most (−5.4%).
3. **A 10% discount needs about 11% more units to break even.** That is a large jump for a menu where most products are shrinking.

![Change in units sold per product from 2021 to 2023](images/products.png)

## How I cleaned the data

Every product has one price per year. A price therefore identifies its product, and a product identifies its price.

| Step | Rows or cells |
| --- | ---: |
| Prices recovered from the product name | 463 |
| Product names recovered from the price | 463 |
| Rows removed because they were repeated or could not be recovered | 559 |
| Rows left from 6,600 | 6,041 |

## Recommendation

Report units sold next to revenue every month. Test a drink and pastry bundle for four weeks before discounting the whole menu.

## Limits

- The file has no product costs, so profit is unknown.
- 2023 has 17 fewer rows than 2021. Per row, units fell 1.8%.

## Run it

```sh
python -m pip install -r requirements.txt
python clean.py                  # demo on 6 invented rows
python -m unittest               # 3 tests
```

For the notebook, save an authorized copy of the data as `data/sales.csv`. The original file belongs to the course, so it is not in this repository. Column names are Indonesian: `Produk` is product, `Unit_Terjual` is units sold and `Harga_Per_Unit` is price per unit.

| File | Content |
| --- | --- |
| [analysis.ipynb](analysis.ipynb) | Full analysis with charts and output |
| [clean.py](clean.py) | Recovers prices and names, then splits revenue growth |
| [test_clean.py](test_clean.py) | Checks the recovery, the price list and that the source stays unchanged |

---

Diaz Naufal Argani · [LinkedIn](https://www.linkedin.com/in/diaz-naufal-argani-9aa937455/)
