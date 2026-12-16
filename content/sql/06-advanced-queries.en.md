---
title: Subqueries, CTEs and window functions
minutes: 30
summary: Queries inside queries, WITH to name the steps of a long query, window functions for rankings and running totals, and a last look at reading queries like a pro.
---

## A query inside a query

A **subquery** is a `SELECT` in parentheses, used where a value or a list is expected. Which products cost more than the average?

```sql run
SELECT name, price
FROM products
WHERE price > (SELECT AVG(price) FROM products)
ORDER BY price DESC;
```
```output
name           | price
---------------+------
Kopi Gayo 250g | 65000
Rendang Kaleng | 55000
Kacang Mete    | 45000
Cokelat Bali   | 38000
(4 rows)
```

With `IN`, a subquery gives a list: the customers who ordered at least once.

```sql run
SELECT name FROM customers
WHERE id IN (SELECT customer_id FROM orders)
ORDER BY name;
```
```output
name
-----
Ana
Budi
Citra
Dewi
Eko
Fajar
Gita
(7 rows)
```

## WITH: naming the steps

A long query is easier to read as steps. `WITH` defines named intermediate results, called **common table expressions** (CTEs), that the final query uses like tables.

```sql run
WITH order_totals AS (
  SELECT i.order_id, SUM(p.price * i.qty) AS total
  FROM order_items AS i
  JOIN products AS p ON p.id = i.product_id
  GROUP BY i.order_id
),
big_orders AS (
  SELECT order_id FROM order_totals WHERE total >= 100000
)
SELECT c.name, COUNT(*) AS big_orders
FROM big_orders AS b
JOIN orders AS o ON o.id = b.order_id
JOIN customers AS c ON c.id = o.customer_id
GROUP BY c.id
ORDER BY big_orders DESC, c.name;
```
```output
name  | big_orders
------+-----------
Budi  | 2
Citra | 1
Dewi  | 1
Fajar | 1
(4 rows)
```

## Window functions

`GROUP BY` squashes each group into one row. A **window function** computes over a group but keeps every row, which makes rankings and running totals easy. `OVER (...)` says which rows form the window.

```sql run
SELECT name, category, price,
       RANK() OVER (PARTITION BY category ORDER BY price DESC) AS rank_in_category
FROM products
ORDER BY category, rank_in_category;
```
```output
name             | category | price | rank_in_category
-----------------+----------+-------+-----------------
Kopi Gayo 250g   | drink    | 65000 | 1
Sirup Markisa    | drink    | 32000 | 2
Teh Melati       | drink    | 18000 | 3
Rendang Kaleng   | food     | 55000 | 1
Sambal Bawang    | food     | 25000 | 2
Gula Aren        | food     | 22000 | 3
Kacang Mete      | snack    | 45000 | 1
Cokelat Bali     | snack    | 38000 | 2
Kerupuk Udang    | snack    | 15000 | 3
Keripik Singkong | snack    | 12000 | 4
(10 rows)
```

`PARTITION BY` restarts the window for each category. A running total adds up the rows so far:

```sql run
SELECT ordered_on,
       COUNT(*) OVER (ORDER BY ordered_on) AS orders_so_far
FROM orders
WHERE ordered_on <= '2025-07-10'
ORDER BY ordered_on;
```
```output
ordered_on | orders_so_far
-----------+--------------
2025-07-01 | 1
2025-07-02 | 2
2025-07-05 | 3
2025-07-06 | 4
2025-07-08 | 5
2025-07-10 | 6
(6 rows)
```

## Reading a query like a pro

SQL is written in one order and run in another. The database works roughly like this:

1. `FROM` and `JOIN`: which rows exist,
2. `WHERE`: which rows stay,
3. `GROUP BY` and `HAVING`: groups and which groups stay,
4. window functions, then `SELECT`: the columns,
5. `ORDER BY`, then `LIMIT`.

That is why an alias defined in `SELECT` cannot be used in `WHERE` (it does not exist yet), but can be used in `ORDER BY`. When a query surprises you, read it in this order and check the rows after each step.

<!-- quiz -->
1. What does `WHERE price > (SELECT AVG(price) FROM products)` compare with?
   - [x] The average price of all products, computed by the subquery
   - [ ] The price of the previous row
   - [ ] Nothing: subqueries are not allowed in WHERE
   > A subquery in parentheses gives one value that the condition uses.
2. What is the main reason to use WITH?
   - [ ] It makes queries faster
   - [x] It names the steps of a long query, so it reads top to bottom
   - [ ] It creates tables that stay after the query
   > CTEs exist only for that one query.
3. How is a window function different from GROUP BY?
   - [x] It computes over a group of rows but keeps every row in the result
   - [ ] It only works on one table
   - [ ] It cannot sort
   > GROUP BY gives one row per group; a window keeps the rows and adds a column.
4. Why can an alias from SELECT not be used in WHERE?
   - [ ] Aliases are only for display
   - [x] WHERE runs before SELECT, so the alias does not exist yet
   - [ ] SQLite does not support aliases
   > The logical order is FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
<!-- /quiz -->
