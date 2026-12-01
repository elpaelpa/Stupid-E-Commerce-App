from flask import Flask, render_template, request
from sqlalchemy import text
from database import connect_database, initialize_database, get_categories, search_products, get_product


def create_app(database_url=None):
    app = Flask(__name__)
    engine = connect_database(database_url)
    initialize_database(engine)
    app.extensions['catalog_engine'] = engine

    @app.route('/')
    def home():
        name = request.args.get('name', '').strip()[:100]
        category = request.args.get('category', '').strip()[:100]
        sort = request.args.get('sort', 'name')
        with engine.connect() as connection:
            categories = get_categories(connection)
            products = search_products(connection, name, category)
        if sort == 'price_low':
            products = sorted(products, key=lambda p: p.price)
        elif sort == 'price_high':
            products = sorted(products, key=lambda p: p.price, reverse=True)
        elif sort == 'rating':
            products = sorted(products, key=lambda p: (p.average_rating is not None, p.average_rating or 0), reverse=True)
        else:
            sort = 'name'
        return render_template('index.html', products=products, categories=categories,
                               name=name, category=category, sort=sort)

    @app.route('/product/<int:product_id>')
    def product_details(product_id):
        with engine.connect() as connection:
            details = get_product(connection, product_id)
            categories = get_categories(connection)
        if details is None:
            return render_template('not_found.html', categories=categories), 404
        return render_template('product.html', categories=categories, **details)

    @app.route('/health')
    def health():
        try:
            with engine.connect() as connection:
                connection.execute(text('SELECT 1'))
            return {'status': 'ok', 'database': engine.dialect.name}
        except Exception:
            app.logger.exception('Database health check failed')
            return {'status': 'error'}, 500

    return app


if __name__ == '__main__':
    create_app().run()
