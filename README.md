# Campus Supply – E-Commerce Database

A student storefront that retrieves product names, categories, vendors, prices, reviews and warehouse availability from a MySQL database. Flask serves the website, SQLAlchemy/PyMySQL connect to MySQL, and SQL queries retrieve the data.

## Setup on Windows

Requires Python 3.10+ and a running MySQL Server 8.0.16 or newer (for enforced CHECK constraints). Open the extracted project folder in CLion, including the `sql` directory.

### 1. Create the database (once)

In the MySQL command-line client, log in with your MySQL account. From the project directory you can use:

```powershell
mysql -u root -p
```

If `mysql` is not on PATH, use the installed MySQL Command Line Client or MySQL Workbench instead. In the MySQL prompt, run the following (replace the path with the full path on your computer, using forward slashes):

```sql
SOURCE C:/path/to/project/sql/mysql.sql;
USE ecommerce;
SHOW TABLES;
SELECT * FROM product;
```

Alternatively, open `sql/mysql.sql` in MySQL Workbench and execute the entire script once against a new database. Do not run the setup again against existing tables. The SQL file creates the database, all six tables and fictional sample rows. It does not delete existing data.

### 2. Run the website (CLion PowerShell terminal)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

Enter the same MySQL password at the prompt (characters are hidden). The default connection is `root` at `127.0.0.1:3306`, database `ecommerce`. If you use a different account or port, set `DB_USER`, `DB_HOST`, `DB_PORT` or `DB_NAME` in PowerShell before running the app. `DB_PASSWORD` and `DATABASE_URL` are also supported as environment variables; never commit credentials. The password prompt handles special characters without URL encoding.

Open http://127.0.0.1:5000. Visit http://127.0.0.1:5000/health to verify `{"database":"mysql","status":"ok"}`. Stop with Ctrl+C. Next time, run only the last command above. The application does not reset data at startup.

## Database demo

- Open `schema.md` for the ER diagram and `sql/mysql.sql` for the database definition and inserts.
- Run `sql/queries.sql` in MySQL to show category filtering, product details, stock sums, warehouse locations and average ratings.
- Select Electronics in the storefront: 4 products. Books: 3 products.
- Search Wireless Mouse: $24.99, 24 units across three warehouses, 4.0 average rating from three reviews.
- Search Headphones or Travel Pouch: out of stock. Travel Pouch has no inventory or reviews.
- Search an unknown name: no results.
- The shopping bag is a browser-side demo, not a real checkout or inventory reservation system.

## Files

- `sql/mysql.sql`: actual database creation, table definitions, constraints and sample data.
- `sql/queries.sql`: read-only SQL examples for demonstration.
- `database.py`: MySQL connection and parameterized SQL queries used by the website.
- `app.py`: Flask routes.
- `schema.md`: ER diagram and relationships.
- `templates/`: HTML templates.
- `static/style.css`, `static/shop.js`: storefront layout and shopping bag.
- `static/assets/images/`: 12 local JPEGs, AI-generated illustrations for the fictional sample products, mapped to product IDs.
- `tests/`: automated checks.

## Tests

The integration tests require a running MySQL server and an account with permission to create and drop temporary test databases. They create a unique `campus_supply_test_...` schema for each test and remove it afterward, without using the production catalog. Set `TEST_DATABASE_URL` using a test account's credentials (URL-encode special characters in the password), then run:

```powershell
$env:TEST_DATABASE_URL = "mysql+pymysql://USERNAME:PASSWORD@127.0.0.1:3306"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The MySQL version needs live testing on your own server. MySQL Server and Flask were not available in the packaging environment. The storefront's design and sample records are unchanged from the previous version.
