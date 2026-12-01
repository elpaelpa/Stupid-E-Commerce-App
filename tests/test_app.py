import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
try:
    from app import create_app
except ModuleNotFoundError as error:
    if error.name != 'flask':
        raise
    create_app = None


from mysql_fixture import test_engine, clean_test_engine


@unittest.skipIf(create_app is None, 'Flask is not installed')
class AppTests(unittest.TestCase):
    def setUp(self):
        fixture = test_engine()
        self.addCleanup(clean_test_engine, fixture)
        self.app = create_app(fixture[0].url)
        self.client = self.app.test_client()

    def tearDown(self):
        self.app.extensions['catalog_engine'].dispose()

    def test_home(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'12 products', response.data)

    def test_search(self):
        response = self.client.get('/', query_string={'category':'Electronics'})
        self.assertIn(b'4 products', response.data)
        response = self.client.get('/', query_string={'name':'mouse'})
        self.assertIn(b'1 product', response.data)
        self.assertIn(b'Wireless Mouse', response.data)
        self.assertNotIn(b'Mechanical Keyboard', response.data)

    def test_details_and_missing(self):
        response = self.client.get('/product/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Warehouse availability', response.data)
        self.assertIn(b'24</strong> units', response.data)
        self.assertEqual(self.client.get('/product/999').status_code, 404)

    def test_empty_and_health(self):
        self.assertIn(b'No products found', self.client.get('/?name=unknown').data)
        self.assertEqual(self.client.get('/health').json['status'], 'ok')


if __name__ == '__main__':
    unittest.main()
