USE ecommerce;

-- List all tables and inspect the product structure.
SHOW TABLES;
DESCRIBE product;

-- Search by category.
SELECT p.name, p.price, c.name AS category_name
FROM product p JOIN category c ON p.category_id = c.category_id
WHERE c.name = 'Electronics';

-- Search by product name and show the vendor.
SELECT p.name, p.price, c.name AS category_name, v.name AS vendor_name
FROM product p
JOIN category c ON p.category_id = c.category_id
JOIN vendor v ON p.vendor_id = v.vendor_id
WHERE p.name LIKE '%Mouse%';

-- Total stock, including products that have no inventory rows.
SELECT p.name, COALESCE(SUM(i.quantity), 0) AS stock
FROM product p LEFT JOIN inventory i ON p.product_id = i.product_id
GROUP BY p.product_id, p.name;

-- Individual warehouse quantities for the Wireless Mouse.
SELECT w.name, w.city, w.state, i.quantity
FROM inventory i JOIN warehouse w ON i.warehouse_id = w.warehouse_id
WHERE i.product_id = 1;

-- Average rating and number of reviews per product.
SELECT p.name, AVG(r.rating) AS average_rating, COUNT(r.review_id) AS review_count
FROM product p LEFT JOIN review r ON p.product_id = r.product_id
GROUP BY p.product_id, p.name;

-- Individual customer reviews for the Wireless Mouse.
SELECT reviewer_name, rating, comment, review_date
FROM review WHERE product_id = 1;
