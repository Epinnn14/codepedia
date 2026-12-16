---
title: Designing a database
minutes: 30
summary: Turning a problem into tables, one-to-many and many-to-many relationships, normalisation (one fact in one place), indexes and what they cost, and views.
---

## From a problem to tables

Start from the things the problem talks about: for a library, **members**, **books** and **loans**. Each kind of thing becomes a table, each property a column, and each table gets a primary key. Then ask how they relate.

## Relationships

- **One-to-many**: one customer has many orders; each order has one customer. Put the key of the "one" side in the "many" table: `orders.customer_id`.
- **Many-to-many**: an order has many products, and a product is in many orders. Neither table can hold the other's id, so a third table, a **junction table**, holds the pairs: `order_items(order_id, product_id, qty)`. It is also the natural place for facts about the pair, such as the quantity.
- **One-to-one**: rare; usually the columns simply belong in the same table.

<!-- diagram: sql-shop -->

## One fact in one place

**Normalisation** means each fact is stored once. Compare a design that copies the customer into every order:

```sql run
CREATE TABLE orders_flat (id INTEGER, customer TEXT, city TEXT, product TEXT);
INSERT INTO orders_flat VALUES
  (1, 'Ana', 'Bandung', 'Kopi Gayo 250g'),
  (2, 'Ana', 'Bandng', 'Teh Melati'),
  (3, 'Ana', 'Bandung', 'Gula Aren');
SELECT city, COUNT(*) AS orders FROM orders_flat GROUP BY city;
```
```output
INSERT: 3 rows changed

city    | orders
--------+-------
Bandng  | 1
Bandung | 2
(2 rows)
```

One typo, and Ana now lives in two cities. In the shop's design her city is stored once in `customers`, so it cannot disagree with itself. The rule of thumb: if you would have to update the same fact in several rows, it belongs in its own table.

## Indexes: fast lookups

Without help, `WHERE city = 'Jakarta'` reads every row: fine for 8 customers, slow for 8 million. An **index** is a sorted structure, like the index at the back of a book, that jumps straight to the matching rows. `EXPLAIN QUERY PLAN` shows how SQLite will run a query.

```sql run
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = 'Jakarta';
CREATE INDEX idx_customers_city ON customers(city);
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = 'Jakarta';
```
```output
QUERY PLAN
`--SCAN customers

QUERY PLAN
`--SEARCH customers USING INDEX idx_customers_city (city=?)
```

"SCAN" reads the whole table; "SEARCH ... USING INDEX" jumps to the rows, the same O(n) versus O(log n) difference as linear and binary search. Indexes are not free: each one takes space and must be updated on every insert and update. Add them for the columns you search, join and sort on often, and primary keys are indexed already.

## Views: a saved query

A **view** gives a name to a query, so a complicated join can be used like a table:

```sql run
CREATE VIEW order_totals AS
SELECT o.id, c.name, SUM(p.price * i.qty) AS total
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
JOIN order_items AS i ON i.order_id = o.id
JOIN products AS p ON p.id = i.product_id
GROUP BY o.id;

SELECT * FROM order_totals WHERE total > 100000 ORDER BY total DESC;
```
```output
id | name  | total
---+-------+-------
5  | Dewi  | 182000
2  | Budi  | 128000
8  | Fajar | 120000
4  | Citra | 114000
(4 rows)
```

A view stores no data of its own: it runs its query each time, so it is always up to date.

<!-- quiz -->
1. Orders and products are many-to-many. How is that stored?
   - [ ] A product_id column in orders
   - [ ] An order_id column in products
   - [x] A junction table with one row per (order, product) pair
   > Neither side can hold a list, so the pairs get their own table.
2. A table stores the customer's city in every order. What can go wrong?
   - [x] The copies can disagree, for example after a typo or a move
   - [ ] Queries become impossible
   - [ ] SQLite refuses the table
   > Storing a fact once is what normalisation is about.
3. What does an index on `customers(city)` speed up?
   - [x] Queries that search, join or sort by city
   - [ ] Every insert into customers
   - [ ] Every query on every table
   > Inserts get slightly slower, because the index must be kept up to date.
4. What is a view?
   - [ ] A copy of a table
   - [x] A named query that is run each time it is used
   - [ ] A backup of the database
   > It stores the query, not the data, so it always shows current data.
<!-- /quiz -->
