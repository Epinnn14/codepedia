---
title: Counting, summing and grouping
minutes: 25
summary: Aggregate functions (COUNT, SUM, AVG, MIN, MAX), DISTINCT, GROUP BY to get one result per group, HAVING to filter groups, and computed columns.
---

## Many rows into one number

An **aggregate function** turns many rows into one value. These five cover most needs:

```sql run
SELECT COUNT(*) AS products,
       MIN(price) AS cheapest,
       MAX(price) AS dearest,
       SUM(price) AS total,
       AVG(price) AS average
FROM products;
```
```output
products | cheapest | dearest | total  | average
---------+----------+---------+--------+--------
10       | 12000    | 65000   | 327000 | 32700
(1 row)
```

`COUNT(*)` counts rows; `COUNT(column)` counts only the rows where that column is not NULL. Combine an aggregate with `WHERE` to aggregate only some rows:

```sql run
SELECT COUNT(*) AS delivered
FROM orders
WHERE status = 'delivered';
```
```output
delivered
---------
6
(1 row)
```

## Distinct values

`DISTINCT` removes duplicate rows from the result, which answers questions like "which cities do our customers live in?".

```sql run
SELECT DISTINCT city FROM customers ORDER BY city;
SELECT COUNT(DISTINCT city) AS cities FROM customers;
```
```output
city
----------
Bandung
Jakarta
Medan
Surabaya
Yogyakarta
(5 rows)

cities
------
5
(1 row)
```

## One result per group: GROUP BY

`GROUP BY` splits the rows into groups with the same value and runs the aggregate once per group. Every column in the `SELECT` must be either a grouping column or an aggregate. `ROUND` keeps the averages readable.

```sql run
SELECT category, COUNT(*) AS products, ROUND(AVG(price)) AS average_price
FROM products
GROUP BY category
ORDER BY average_price DESC;
```
```output
category | products | average_price
---------+----------+--------------
drink    | 3        | 38333
food     | 3        | 34000
snack    | 4        | 27500
(3 rows)
```

```sql run
SELECT status, COUNT(*) AS orders
FROM orders
GROUP BY status
ORDER BY orders DESC;
```
```output
status    | orders
----------+-------
delivered | 6
shipped   | 3
pending   | 2
cancelled | 1
(4 rows)
```

## Filtering groups: HAVING

`WHERE` filters rows **before** grouping; `HAVING` filters groups **after** grouping, so it can use aggregates. Which customers placed more than one order?

```sql run
SELECT customer_id, COUNT(*) AS orders
FROM orders
GROUP BY customer_id
HAVING COUNT(*) > 1
ORDER BY orders DESC, customer_id;
```
```output
customer_id | orders
------------+-------
1           | 3
2           | 3
4           | 2
(3 rows)
```

The full order of clauses is now: `SELECT` … `FROM` … `WHERE` … `GROUP BY` … `HAVING` … `ORDER BY` … `LIMIT`.

## Computing new columns

A column in `SELECT` can be any expression: arithmetic, text functions, or a `CASE` that picks a value by condition.

```sql run
SELECT name,
       price,
       price * 110 / 100 AS with_tax,
       UPPER(category) AS cat,
       CASE WHEN price >= 40000 THEN 'premium' ELSE 'regular' END AS tier
FROM products
WHERE category = 'snack';
```
```output
name             | price | with_tax | cat   | tier
-----------------+-------+----------+-------+--------
Keripik Singkong | 12000 | 13200    | SNACK | regular
Kacang Mete      | 45000 | 49500    | SNACK | premium
Cokelat Bali     | 38000 | 41800    | SNACK | regular
Kerupuk Udang    | 15000 | 16500    | SNACK | regular
(4 rows)
```

In SQLite, dividing two whole numbers gives a whole number, as in many languages: `7 / 2` is 3. Write `7.0 / 2` when you want 3.5.

<!-- quiz -->
1. What does `SELECT COUNT(*) FROM orders WHERE status = 'pending';` return?
   - [x] One number: how many orders are pending
   - [ ] Every pending order
   - [ ] The number of statuses
   > COUNT(*) turns the matching rows into a single count.
2. You want the number of products per category. Which clause do you need?
   - [ ] `ORDER BY category`
   - [x] `GROUP BY category`
   - [ ] `DISTINCT category`
   > GROUP BY makes one group per category, and COUNT runs once per group.
3. Why does `WHERE COUNT(*) > 1` fail?
   - [x] WHERE looks at single rows before grouping; conditions on aggregates go in HAVING
   - [ ] COUNT cannot be compared with numbers
   - [ ] The query needs a LIMIT
   > HAVING filters the groups after the aggregates are computed.
4. What is `SELECT 7 / 2;` in SQLite?
   - [ ] 3.5
   - [x] 3
   - [ ] 4
   > Two whole numbers give whole-number division; use 7.0 / 2 for 3.5.
<!-- /quiz -->
