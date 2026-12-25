import unittest

from clean import BASE_PRICE, clean, demo, price


class CleaningTests(unittest.TestCase):
    def test_recovery(self):
        sales, report = clean(demo())
        self.assertEqual(report, {"rows_in": 6, "prices_recovered": 1, "names_recovered": 1,
                                  "rows_removed": 3, "rows_out": 3})
        self.assertEqual(list(sales.Produk), ["Latte", "Latte", "Espresso"])
        self.assertEqual(sales.Harga_Per_Unit.iloc[-1], 22880)

    def test_every_price_points_to_one_product(self):
        for year in (2021, 2022, 2023):
            self.assertEqual(len({price(p, year) for p in BASE_PRICE}), len(BASE_PRICE))

    def test_source_is_left_untouched(self):
        source = demo()
        clean(source)
        self.assertTrue(source.equals(demo()))


if __name__ == "__main__":
    unittest.main()
