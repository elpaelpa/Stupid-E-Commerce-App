import os
from getpass import getpass
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import URL, make_url


def connect_database(url=None):
    url = url or os.environ.get('DATABASE_URL')
    if not url:
        password = os.environ.get('DB_PASSWORD')
        if password is None:
            password = getpass('MySQL password: ')
        url = URL.create(
            'mysql+pymysql',
            username=os.environ.get('DB_USER', 'root'),
            password=password,
            host=os.environ.get('DB_HOST', '127.0.0.1'),
            port=int(os.environ.get('DB_PORT', '3306')),
            database=os.environ.get('DB_NAME', 'ecommerce'),
            query={'charset': 'utf8mb4'},
        )
    url = make_url(url)
    if url.get_backend_name() != 'mysql':
        raise ValueError('Campus Supply requires a MySQL database.')
    return create_engine(url.set(drivername='mysql+pymysql'), pool_pre_ping=True)


def initialize_database(engine):
    # Create and populate the database with sql/mysql.sql before starting Flask.
    # Never overwrite database records when the application restarts.
    required = {'category', 'vendor', 'product', 'warehouse', 'inventory', 'review'}
    missing = required - set(inspect(engine).get_table_names())
    if missing:
        raise RuntimeError('Missing tables: ' + ', '.join(sorted(missing)) +
                           '. Run sql/mysql.sql in MySQL first.')


# Aggregate inventory and reviews separately so multiple warehouses/reviews
# do not multiply the stock total when the tables are joined.
PRODUCT_QUERY = '''
SELECT p.product_id, p.name, p.description, p.price,
       c.name AS category_name, v.name AS vendor_name,
       COALESCE(s.stock, 0) AS stock, r.average_rating,
       COALESCE(r.review_count, 0) AS review_count
FROM product p
JOIN category c ON p.category_id = c.category_id
JOIN vendor v ON p.vendor_id = v.vendor_id
LEFT JOIN (
    SELECT product_id, SUM(quantity) AS stock
    FROM inventory GROUP BY product_id
) s ON p.product_id = s.product_id
LEFT JOIN (
    SELECT product_id, AVG(rating) AS average_rating, COUNT(*) AS review_count
    FROM review GROUP BY product_id
) r ON p.product_id = r.product_id
'''


def get_categories(connection):
    return connection.execute(text('SELECT name, description FROM category ORDER BY name')).mappings().all()


def search_products(connection, name='', category_name=''):
    sql = PRODUCT_QUERY + ' WHERE 1 = 1'
    params = {}
    if name:
        sql += " AND LOWER(p.name) LIKE LOWER(:name) ESCAPE '!'"
        # Escape LIKE wildcards so search input is treated as literal text.
        params['name'] = '%' + name.replace('!', '!!').replace('%', '!%').replace('_', '!_') + '%'
    if category_name:
        sql += ' AND LOWER(c.name) = LOWER(:category)'
        params['category'] = category_name
    return connection.execute(text(sql + ' ORDER BY p.name'), params).mappings().all()


def get_product(connection, product_id):
    item = connection.execute(text(PRODUCT_QUERY + ' WHERE p.product_id = :id'),
                              {'id': product_id}).mappings().first()
    if item is None:
        return None
    locations = connection.execute(text('''
        SELECT w.name, w.address, w.city, w.state, w.capacity, i.quantity, i.last_updated
        FROM inventory i JOIN warehouse w ON i.warehouse_id = w.warehouse_id
        WHERE i.product_id = :id ORDER BY w.name
    '''), {'id': product_id}).mappings().all()
    reviews = connection.execute(text('''
        SELECT reviewer_name, rating, comment, review_date FROM review
        WHERE product_id = :id ORDER BY review_date DESC, review_id DESC
    '''), {'id': product_id}).mappings().all()
    seller = connection.execute(text('''
        SELECT v.name, v.email, v.phone, v.address FROM vendor v
        JOIN product p ON p.vendor_id = v.vendor_id WHERE p.product_id = :id
    '''), {'id': product_id}).mappings().one()
    return dict(product=item, locations=locations, reviews=reviews, seller=seller)
