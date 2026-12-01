import sys
import unittest
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from database import connect_database, initialize_database, get_categories, search_products, get_product


def route_url(endpoint, **params):
    if endpoint == 'static':
        return '/static/' + params['filename']
    if endpoint == 'product_details':
        return '/product/' + str(params['product_id'])
    return '/'


def template_environment():
    env = Environment(loader=FileSystemLoader(ROOT / 'templates'),
                      autoescape=select_autoescape(['html']))
    env.globals['url_for'] = route_url
    return env


from mysql_fixture import test_engine, clean_test_engine


class TemplateTests(unittest.TestCase):
    def setUp(self):
        fixture = test_engine()
        self.addCleanup(clean_test_engine, fixture)
        self.engine = fixture[0]
        initialize_database(self.engine)
        self.env = template_environment()

    def tearDown(self):
        self.engine.dispose()

    def test_catalog_and_filter(self):
        with self.engine.connect() as c:
            page = self.env.get_template('index.html').render(products=search_products(c, category_name='Books'), categories=get_categories(c), name='', category='Books')
        self.assertEqual(page.count('class="product-card"'), 3)
        self.assertIn('Database Systems', page)
        self.assertNotIn('Wireless Mouse</a>', page)

    def test_product_and_empty_states(self):
        with self.engine.connect() as c:
            page = self.env.get_template('product.html').render(**get_product(c,1))
            empty = self.env.get_template('product.html').render(**get_product(c,12))
        for value in ('24</strong> units', 'South Warehouse', 'Central Warehouse', 'West Warehouse', '4.0 / 5', 'Tech Supply'):
            self.assertIn(value, page)
        self.assertIn('No warehouse inventory records', empty)
        self.assertIn('No reviews have been recorded', empty)

    def test_escaped_search_and_not_found(self):
        page = self.env.get_template('index.html').render(products=[], categories=[], name='<script>alert(1)</script>', category='')
        self.assertIn('No products found', page)
        self.assertNotIn('<script>alert(1)</script>', page)
        self.assertIn('Product not found', self.env.get_template('not_found.html').render())


if __name__ == '__main__':
    unittest.main()
