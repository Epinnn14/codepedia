---
title: Joining tables
minutes: 30
summary: Why data is split across tables, INNER JOIN to combine matching rows, LEFT JOIN to keep rows without a match, joining several tables, and answering real questions with joins and grouping.
---

## Why the data is split

An order does not store the customer's name and city; it stores `customer_id`, a reference to a row in `customers`. Each fact lives in one place, so when Ana moves to another city, one row changes and every order is right at once. To see the name next to the order, you **join** the tables.

## INNER JOIN: rows that match

`JOIN ... ON` pairs every row of one table with the rows of another that satisfy the condition. When both tables have a column with the same name (here `id`), write `table.column`; short aliases after the table name (`o`, `c`) keep it readable.

```sql run
SELECT o.id, c.name, o.ordered_on, o.status
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
WHERE o.status = 'shipped';
```
```output
id | name  | ordered_on | status
---+-------+------------+--------
6  | Budi  | 2025-07-10 | shipped
8  | Fajar | 2025-07-12 | shipped
12 | Ana   | 2025-07-20 | shipped
(3 rows)
```

A plain `JOIN` is an **inner join**: a row appears only if it has a match on both sides.

<!-- diagram: sql-join -->

## LEFT JOIN: keep rows without a match

Some customers have never ordered. An inner join drops them; a **LEFT JOIN** keeps every row of the left table and fills the missing side with `NULL`.

```sql run
SELECT c.name, COUNT(o.id) AS orders
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
GROUP BY c.id
ORDER BY orders DESC, c.name;
```
```output
name  | orders
------+-------
Ana   | 3
Budi  | 3
Dewi  | 2
Citra | 1
Eko   | 1
Fajar | 1
Gita  | 1
Hadi  | 0
(8 rows)
```

`COUNT(o.id)` counts only real orders, so Hadi, who never ordered, gets 0. With `COUNT(*)` he would get 1, because his row with NULLs is still a row. To find rows **without** a match, keep the NULLs:

```sql run
SELECT c.name
FROM customers AS c
LEFT JOIN orders AS o ON o.customer_id = c.id
WHERE o.id IS NULL;
```
```output
name
----
Hadi
(1 row)
```

## Joining more than two tables

An order's products are in `order_items`, which links orders to products. Chain the joins: each `JOIN` adds one table.

```sql run
SELECT o.id AS order_id, p.name AS product, i.qty, p.price * i.qty AS subtotal
FROM order_items AS i
JOIN orders AS o ON o.id = i.order_id
JOIN products AS p ON p.id = i.product_id
WHERE o.id = 5;
```
```output
order_id | product        | qty | subtotal
---------+----------------+-----+---------
5        | Kopi Gayo 250g | 2   | 130000
5        | Gula Aren      | 1   | 22000
5        | Kerupuk Udang  | 2   | 30000
(3 rows)
```

## Real questions

Joins and grouping together answer most business questions. How much has each customer spent on orders that were not cancelled?

```sql run
SELECT c.name, SUM(p.price * i.qty) AS spent
FROM customers AS c
JOIN orders AS o ON o.customer_id = c.id
JOIN order_items AS i ON i.order_id = o.id
JOIN products AS p ON p.id = i.product_id
WHERE o.status <> 'cancelled'
GROUP BY c.id
ORDER BY spent DESC;
```
```output
name  | spent
------+-------
Budi  | 264000
Dewi  | 242000
Ana   | 223000
Fajar | 120000
Gita  | 83000
Eko   | 68000
(6 rows)
```

Build such a query in steps: first the joins with `SELECT *` and a `LIMIT`, check the rows look right, then add `WHERE`, then group.

<!-- quiz -->
1. Why does `orders` store `customer_id` instead of the customer's name?
   - [x] So each fact is stored once: changing a customer changes one row
   - [ ] Numbers are faster to type
   - [ ] SQL cannot store names in two tables
   > Keeping data in one place prevents copies that disagree.
2. Which join keeps customers who have no orders?
   - [ ] `JOIN`
   - [x] `customers LEFT JOIN orders`
   - [ ] `orders LEFT JOIN customers`
   > LEFT JOIN keeps every row of the table on its left, here customers.
3. Two joined tables both have a column `id`. What happens with `SELECT id`?
   - [ ] SQLite picks the first table
   - [x] An "ambiguous column name" error; write `orders.id` or `o.id`
   - [ ] It returns both
   > Name the table or its alias to say which id you mean.
4. After a LEFT JOIN, how do you keep only the rows that had no match?
   - [x] `WHERE right_table.id IS NULL`
   - [ ] `WHERE right_table.id = 0`
   - [ ] `HAVING COUNT(*) = 0`
   > The missing side is filled with NULL, so testing for NULL finds them.
<!-- /quiz -->
