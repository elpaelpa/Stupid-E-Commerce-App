-- E-commerce schema and fictional sample data. Run once on a new database.

CREATE DATABASE IF NOT EXISTS ecommerce CHARACTER SET utf8mb4;

USE ecommerce;

CREATE TABLE category (
	category_id INTEGER NOT NULL AUTO_INCREMENT, 
	name VARCHAR(100) NOT NULL, 
	description TEXT, 
	PRIMARY KEY (category_id), 
	UNIQUE (name)
) ENGINE=InnoDB;

CREATE TABLE vendor (
	vendor_id INTEGER NOT NULL AUTO_INCREMENT, 
	name VARCHAR(100) NOT NULL, 
	email VARCHAR(100), 
	phone VARCHAR(30), 
	address VARCHAR(200), 
	PRIMARY KEY (vendor_id)
) ENGINE=InnoDB;

CREATE TABLE warehouse (
	warehouse_id INTEGER NOT NULL AUTO_INCREMENT, 
	name VARCHAR(100) NOT NULL, 
	address VARCHAR(200), 
	city VARCHAR(100), 
	state VARCHAR(30), 
	capacity INTEGER, 
	PRIMARY KEY (warehouse_id), 
	CONSTRAINT ck_warehouse_capacity CHECK (capacity >= 0)
) ENGINE=InnoDB;

CREATE TABLE product (
	product_id INTEGER NOT NULL AUTO_INCREMENT, 
	name VARCHAR(100) NOT NULL, 
	description TEXT, 
	price NUMERIC(10, 2) NOT NULL, 
	category_id INTEGER NOT NULL, 
	vendor_id INTEGER NOT NULL, 
	PRIMARY KEY (product_id), 
	CONSTRAINT ck_product_price CHECK (price >= 0), 
	FOREIGN KEY(category_id) REFERENCES category (category_id), 
	FOREIGN KEY(vendor_id) REFERENCES vendor (vendor_id)
) ENGINE=InnoDB;

CREATE TABLE inventory (
	product_id INTEGER NOT NULL, 
	warehouse_id INTEGER NOT NULL, 
	quantity INTEGER NOT NULL DEFAULT '0', 
	last_updated DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP, 
	PRIMARY KEY (product_id, warehouse_id), 
	CONSTRAINT ck_inventory_quantity CHECK (quantity >= 0), 
	FOREIGN KEY(product_id) REFERENCES product (product_id), 
	FOREIGN KEY(warehouse_id) REFERENCES warehouse (warehouse_id)
) ENGINE=InnoDB;

CREATE TABLE review (
	review_id INTEGER NOT NULL AUTO_INCREMENT, 
	product_id INTEGER NOT NULL, 
	reviewer_name VARCHAR(100), 
	rating INTEGER NOT NULL, 
	comment TEXT, 
	review_date DATE, 
	PRIMARY KEY (review_id), 
	CONSTRAINT ck_review_rating CHECK (rating BETWEEN 1 AND 5), 
	FOREIGN KEY(product_id) REFERENCES product (product_id)
) ENGINE=InnoDB;

START TRANSACTION;

INSERT INTO category (category_id, name, description) VALUES (1, 'Electronics', 'Computer and audio accessories');

INSERT INTO category (category_id, name, description) VALUES (2, 'Books', 'Textbooks and study guides');

INSERT INTO category (category_id, name, description) VALUES (3, 'Home & Office', 'Items for a home or study space');

INSERT INTO category (category_id, name, description) VALUES (4, 'Accessories', 'Everyday carry and travel items');

INSERT INTO vendor (vendor_id, name, email, phone, address) VALUES (1, 'Tech Supply', 'sales@tech.example', '361-555-0101', '100 Demo Rd, Corpus Christi, TX');

INSERT INTO vendor (vendor_id, name, email, phone, address) VALUES (2, 'Campus Books', 'sales@books.example', '361-555-0102', '200 Demo Rd, Corpus Christi, TX');

INSERT INTO vendor (vendor_id, name, email, phone, address) VALUES (3, 'Home Goods', 'sales@home.example', '713-555-0103', '300 Demo Rd, Houston, TX');

INSERT INTO vendor (vendor_id, name, email, phone, address) VALUES (4, 'Trail Outfitters', 'sales@trail.example', '210-555-0104', '400 Demo Rd, San Antonio, TX');

INSERT INTO warehouse (warehouse_id, name, address, city, state, capacity) VALUES (1, 'South Warehouse', '100 Example Rd', 'Corpus Christi', 'TX', 500);

INSERT INTO warehouse (warehouse_id, name, address, city, state, capacity) VALUES (2, 'Central Warehouse', '200 Example Rd', 'Houston', 'TX', 1000);

INSERT INTO warehouse (warehouse_id, name, address, city, state, capacity) VALUES (3, 'West Warehouse', '300 Example Rd', 'San Antonio', 'TX', 750);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (1, 'Wireless Mouse', 'Compact 2.4 GHz mouse with a USB receiver.', 24.99, 1, 1);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (2, 'Mechanical Keyboard', 'Wired keyboard with tactile switches and a number pad.', 69.99, 1, 1);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (3, 'Headphones', 'Over-ear wired headphones with an adjustable headband.', 49.99, 1, 1);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (4, 'USB-C Hub', 'Four-port adapter for connecting everyday devices.', 32.50, 1, 1);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (5, 'Database Systems', 'An introductory textbook on relational databases and SQL.', 59.99, 2, 2);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (6, 'Python Basics', 'A beginner programming guide with practice exercises.', 29.99, 2, 2);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (7, 'Data Structures', 'A study guide covering lists, trees, stacks and queues.', 44.95, 2, 2);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (8, 'Desk Lamp', 'Adjustable LED lamp with three brightness settings.', 19.99, 3, 3);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (9, 'Desk Organizer', 'A compact tray for pens, notes and other desk supplies.', 12.50, 3, 3);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (10, 'Water Bottle', 'Reusable 24-ounce stainless steel bottle.', 18.00, 4, 4);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (11, 'Laptop Backpack', 'Everyday backpack with a padded laptop compartment.', 39.95, 4, 4);

INSERT INTO product (product_id, name, description, price, category_id, vendor_id) VALUES (12, 'Travel Pouch', 'Small zippered pouch for cables and accessories.', 9.99, 4, 4);

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (1, 1, 12, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (1, 2, 8, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (1, 3, 4, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (2, 1, 5, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (2, 2, 10, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (3, 1, 0, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (3, 2, 0, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (4, 2, 16, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (4, 3, 5, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (5, 1, 8, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (5, 2, 4, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (6, 1, 3, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (6, 3, 7, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (7, 2, 2, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (8, 1, 6, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (8, 2, 2, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (9, 3, 18, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (10, 1, 14, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (10, 3, 9, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (11, 2, 3, '2026-11-20 10:00:00');

INSERT INTO inventory (product_id, warehouse_id, quantity, last_updated) VALUES (11, 3, 0, '2026-11-20 10:00:00');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (1, 1, 'Alex', 5, 'Easy to connect and comfortable to use.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (2, 1, 'Jordan', 4, 'Good size for my laptop bag.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (3, 1, 'Sam', 3, 'Works fine, but feels a little light.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (4, 2, 'Taylor', 5, 'Keys feel great when typing.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (5, 2, 'Casey', 4, 'A little loud but solid for the price.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (6, 3, 'Morgan', 4, 'Comfortable for longer study sessions.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (7, 4, 'Jamie', 5, 'All four ports work with my laptop.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (8, 5, 'Riley', 5, 'The SQL examples are easy to follow.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (9, 5, 'Avery', 4, 'Helpful for database class.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (10, 6, 'Alex', 4, 'Good exercises for beginners.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (11, 7, 'Sam', 5, 'Clear examples of linked lists and trees.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (12, 8, 'Jordan', 5, 'Bright enough for reading at night.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (13, 8, 'Taylor', 4, 'Fits on a small desk.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (14, 9, 'Casey', 3, 'Useful but smaller than expected.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (15, 10, 'Morgan', 5, 'Keeps water cold during class.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (16, 10, 'Riley', 4, 'Easy to carry around campus.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (17, 11, 'Jamie', 5, 'Fits my laptop and textbooks.', '2026-11-20');

INSERT INTO review (review_id, product_id, reviewer_name, rating, comment, review_date) VALUES (18, 11, 'Avery', 4, 'Comfortable straps.', '2026-11-20');

COMMIT;
