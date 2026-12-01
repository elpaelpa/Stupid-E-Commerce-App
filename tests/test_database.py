import sys
import unittest
from pathlib import Path
from sqlalchemy import text, inspect
from sqlalchemy.exc import DBAPIError

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from database import (connect_database, initialize_database, search_products,
                      get_product, get_categories)


from mysql_fixture import test_engine, clean_test_engine


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        fixture = test_engine()
        self.addCleanup(clean_test_engine, fixture)
        self.engine = fixture[0]
        initialize_database(self.engine)

    def tearDown(self):
        self.engine.dispose()

    def test_tables_and_sample_rows(self):
        self.assertEqual(set(inspect(self.engine).get_table_names()),
                         {'category','vendor','product','warehouse','inventory','review'})
        with self.engine.connect() as c:
            self.assertEqual(len(search_products(c)), 12)
            self.assertEqual(len(get_categories(c)), 4)

    def test_category_search(self):
        with self.engine.connect() as c:
            rows = search_products(c, category_name='electronics')
            self.assertEqual(len(rows), 4)
            self.assertTrue(all(p['category_name'] == 'Electronics' for p in rows))

    def test_name_and_combined_search(self):
        with self.engine.connect() as c:
            self.assertEqual(search_products(c, 'wIrElEsS')[0]['name'], 'Wireless Mouse')
            self.assertEqual(len(search_products(c, 'desk', 'Home & Office')), 2)
            self.assertEqual(search_products(c, 'desk', 'Books'), [])

    def test_no_matches_and_literal_input(self):
        with self.engine.connect() as c:
            for name in ('nonexistent', '%', '_', "' OR 1=1 --"):
                self.assertEqual(search_products(c, name), [])
            self.assertIsNone(get_product(c, 9999))

    def test_stock_and_rating_aggregation(self):
        with self.engine.connect() as c:
            detail = get_product(c, 1)
            self.assertEqual(detail['product']['stock'], 24)
            self.assertEqual(detail['product']['average_rating'], 4)
            self.assertEqual(detail['product']['review_count'], 3)
            self.assertEqual(sum(w['quantity'] for w in detail['locations']), 24)
            self.assertEqual(len(detail['reviews']), 3)
            self.assertEqual(detail['seller']['name'], 'Tech Supply')

    def test_out_of_stock_and_no_inventory_or_reviews(self):
        with self.engine.connect() as c:
            self.assertEqual(get_product(c, 3)['product']['stock'], 0)
            item = get_product(c, 12)
            self.assertEqual(item['product']['stock'], 0)
            self.assertIsNone(item['product']['average_rating'])
            self.assertEqual(item['locations'], [])
            self.assertEqual(item['reviews'], [])

    def test_constraints(self):
        for statement in (
            'UPDATE inventory SET quantity = -1 WHERE product_id = 1',
            'UPDATE review SET rating = 6 WHERE review_id = 1',
            'UPDATE product SET price = -5 WHERE product_id = 1',
            'UPDATE product SET vendor_id = 999 WHERE product_id = 1',
            'INSERT INTO inventory(product_id, warehouse_id, quantity) VALUES (1,1,10)',
        ):
            with self.subTest(statement=statement):
                with self.assertRaises(DBAPIError):
                    with self.engine.begin() as c:
                        c.execute(text(statement))

    def test_persistence_and_current_availability(self):
        with self.engine.begin() as c:
            c.execute(text('UPDATE inventory SET quantity=20 WHERE product_id=1 AND warehouse_id=1'))
        engine = connect_database(self.engine.url)
        try:
            initialize_database(engine)
            with engine.connect() as c:
                self.assertEqual(get_product(c,1)['product']['stock'], 32)
                self.assertEqual(len(search_products(c)), 12)
        finally:
            engine.dispose()


if __name__ == '__main__':
    unittest.main()
