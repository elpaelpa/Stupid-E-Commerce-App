import sys
import unittest
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from database import connect_database


class StaticTests(unittest.TestCase):
    def test_product_images(self):
        for product_id in range(1, 13):
            image = ROOT / 'static' / 'assets' / 'images' / f'product-{product_id}.jpg'
            self.assertTrue(image.is_file())
            self.assertEqual(image.read_bytes()[:2], b'\xff\xd8')

    def test_mysql_only(self):
        with self.assertRaisesRegex(ValueError, 'requires a MySQL database'):
            connect_database('postgresql://localhost/ecommerce')

    def test_templates_and_image_paths(self):
        env = Environment(loader=FileSystemLoader(ROOT / 'templates'),
                          autoescape=select_autoescape(['html']))
        for name in env.list_templates():
            env.get_template(name)
        for name in ('index.html', 'product.html'):
            self.assertIn('assets/images/product-', (ROOT / 'templates' / name).read_text())
        self.assertIn('assets/images/product-', (ROOT / 'static' / 'shop.js').read_text())
