-- The sample shop every SQL example starts with: Toko Sari, a small online shop.
CREATE TABLE customers (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  city TEXT NOT NULL,
  joined TEXT NOT NULL
);
CREATE TABLE products (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  category TEXT NOT NULL,
  price INTEGER NOT NULL
);
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  customer_id INTEGER NOT NULL REFERENCES customers(id),
  ordered_on TEXT NOT NULL,
  status TEXT NOT NULL
);
CREATE TABLE order_items (
  order_id INTEGER NOT NULL REFERENCES orders(id),
  product_id INTEGER NOT NULL REFERENCES products(id),
  qty INTEGER NOT NULL
);
INSERT INTO customers VALUES
  (1, 'Ana', 'Bandung', '2025-01-14'),
  (2, 'Budi', 'Jakarta', '2025-02-03'),
  (3, 'Citra', 'Surabaya', '2025-02-20'),
  (4, 'Dewi', 'Bandung', '2025-03-11'),
  (5, 'Eko', 'Yogyakarta', '2025-04-02'),
  (6, 'Fajar', 'Jakarta', '2025-05-19'),
  (7, 'Gita', 'Medan', '2025-06-07'),
  (8, 'Hadi', 'Jakarta', '2025-06-30');
INSERT INTO products VALUES
  (1, 'Kopi Gayo 250g', 'drink', 65000),
  (2, 'Teh Melati', 'drink', 18000),
  (3, 'Keripik Singkong', 'snack', 12000),
  (4, 'Kacang Mete', 'snack', 45000),
  (5, 'Sambal Bawang', 'food', 25000),
  (6, 'Rendang Kaleng', 'food', 55000),
  (7, 'Gula Aren', 'food', 22000),
  (8, 'Cokelat Bali', 'snack', 38000),
  (9, 'Sirup Markisa', 'drink', 32000),
  (10, 'Kerupuk Udang', 'snack', 15000);
INSERT INTO orders VALUES
  (1, 1, '2025-07-01', 'delivered'),
  (2, 2, '2025-07-02', 'delivered'),
  (3, 1, '2025-07-05', 'delivered'),
  (4, 3, '2025-07-06', 'cancelled'),
  (5, 4, '2025-07-08', 'delivered'),
  (6, 2, '2025-07-10', 'shipped'),
  (7, 5, '2025-07-11', 'delivered'),
  (8, 6, '2025-07-12', 'shipped'),
  (9, 2, '2025-07-15', 'pending'),
  (10, 7, '2025-07-16', 'delivered'),
  (11, 4, '2025-07-18', 'pending'),
  (12, 1, '2025-07-20', 'shipped');
INSERT INTO order_items VALUES
  (1, 1, 1), (1, 3, 2),
  (2, 6, 2), (2, 2, 1),
  (3, 4, 1),
  (4, 8, 3),
  (5, 1, 2), (5, 7, 1), (5, 10, 2),
  (6, 5, 4),
  (7, 9, 1), (7, 3, 3),
  (8, 6, 1), (8, 1, 1),
  (9, 2, 2),
  (10, 8, 1), (10, 4, 1),
  (11, 3, 5),
  (12, 9, 2), (12, 5, 1);
