---
title: Creating and changing data
minutes: 30
summary: CREATE TABLE with types and constraints, INSERT, UPDATE and DELETE (and why WHERE matters so much there), and transactions that make several changes all or nothing.
---

## Creating a table

`CREATE TABLE` names the table and its columns, each with a type and optional **constraints**: rules the database enforces for you.

```sql run
CREATE TABLE reviews (
  id INTEGER PRIMARY KEY,
  product_id INTEGER NOT NULL REFERENCES products(id),
  stars INTEGER NOT NULL CHECK (stars BETWEEN 1 AND 5),
  comment TEXT
);
INSERT INTO reviews (product_id, stars, comment) VALUES (1, 5, 'Strong and fresh');
INSERT INTO reviews (product_id, stars) VALUES (3, 4);
SELECT * FROM reviews;
```
```output
INSERT: 1 row changed

INSERT: 1 row changed

id | product_id | stars | comment
---+------------+-------+-----------------
1  | 1          | 5     | Strong and fresh
2  | 3          | 4     | NULL
(2 rows)
```

- `PRIMARY KEY` identifies each row; an `INTEGER PRIMARY KEY` gets the next number on its own when you leave it out.
- `NOT NULL` forbids missing values, `UNIQUE` forbids duplicates, `CHECK` tests any condition.
- `REFERENCES` makes a **foreign key**: the value must exist in the other table.

## Constraints say no

Constraints catch bad data at the door, whatever program sends it:

```sql run
INSERT INTO products (name, category, price) VALUES ('Mystery box', 'snack', NULL);
```
```output
Error: NOT NULL constraint failed: products.price
```

The insert was refused and nothing changed. A database that refuses bad data is much easier to trust than code that has to check everywhere.

## UPDATE and DELETE: mind the WHERE

`UPDATE` changes columns of the rows that match `WHERE`; `DELETE` removes them.

```sql run
UPDATE products SET price = price + 2000 WHERE category = 'drink';
SELECT name, price FROM products WHERE category = 'drink';
```
```output
UPDATE: 3 rows changed

name           | price
---------------+------
Kopi Gayo 250g | 67000
Teh Melati     | 20000
Sirup Markisa  | 34000
(3 rows)
```

Deleting order 4 is refused, because order 4 still has items in `order_items`, and the foreign key will not let an item point at an order that no longer exists:

```sql run
DELETE FROM orders WHERE id = 4;
```
```output
Error: FOREIGN KEY constraint failed
```

Delete the items first, then the order:

```sql run
DELETE FROM order_items WHERE order_id = 4;
DELETE FROM orders WHERE id = 4;
SELECT COUNT(*) AS orders_left FROM orders;
```
```output
DELETE: 1 row changed

DELETE: 1 row changed

orders_left
-----------
11
(1 row)
```

**Without `WHERE`, the change applies to every row.** `UPDATE products SET price = 0;` makes everything free. A safe habit: write the `SELECT` with the same `WHERE` first, check the rows, then turn it into the `UPDATE` or `DELETE`.

## Transactions: all or nothing

Some changes belong together: moving stock from one warehouse to another must subtract **and** add, never only one. A **transaction** groups statements: `COMMIT` keeps all of them, `ROLLBACK` undoes all of them.

```sql run
BEGIN;
UPDATE products SET price = 0;
SELECT COUNT(*) AS free_products FROM products WHERE price = 0;
ROLLBACK;
SELECT COUNT(*) AS free_products FROM products WHERE price = 0;
```
```output
UPDATE: 10 rows changed

free_products
-------------
10
(1 row)

free_products
-------------
0
(1 row)
```

If the program crashes in the middle of a transaction, the database rolls it back by itself. This is what keeps a bank transfer from losing money halfway.

<!-- quiz -->
1. What happens with `DELETE FROM orders;` (no WHERE)?
   - [ ] An error, because WHERE is required
   - [x] Every order is deleted
   - [ ] Only the first order is deleted
   > Without WHERE the statement applies to all rows, which is why you check with SELECT first.
2. An insert sets `price` to NULL, but the column is `NOT NULL`. What happens?
   - [x] The insert is refused and nothing changes
   - [ ] The price is set to 0
   - [ ] The row is inserted with a warning
   > Constraints are enforced by the database itself.
3. What does ROLLBACK do?
   - [ ] Deletes the table
   - [x] Undoes every change made since BEGIN
   - [ ] Repeats the last statement
   > A transaction is all or nothing: ROLLBACK is the nothing.
4. What does `REFERENCES customers(id)` on `orders.customer_id` guarantee?
   - [ ] Customer ids are unique
   - [x] Every order points at a customer that exists
   - [ ] Orders are sorted by customer
   > A foreign key keeps the link between the tables valid.
<!-- /quiz -->
