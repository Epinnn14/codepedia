---
title: Tables and your first queries
minutes: 25
summary: What a relational database is, the sample shop used in this track, and SELECT with WHERE, ORDER BY and LIMIT to ask questions of a table.
---

## What a database is for

A program's variables disappear when it stops. A **database** keeps data safely on disk, lets many programs and people use it at once, and answers questions about millions of rows in a moment. Almost every app you use, from a shop to a bank to a school system, keeps its data in one.

A **relational database** stores data in **tables**. A table is like a spreadsheet with strict rules: every **row** is one thing (a customer, an order), and every **column** has a name and a type. You talk to it in **SQL** (Structured Query Language), which looks the same in SQLite, PostgreSQL, MySQL and SQL Server, with small differences. The examples here run in **SQLite**, right in your browser.

## The sample shop

Every example in this track starts with the same small database: Toko Sari, an online shop. It has four tables, connected by ids:

<!-- diagram: sql-shop -->

Run this example to see the customers. You can edit any example and run it again; every run starts from a fresh copy of the shop, so you cannot break anything.

```sql run
SELECT * FROM customers;
```
```output
id | name  | city       | joined
---+-------+------------+-----------
1  | Ana   | Bandung    | 2025-01-14
2  | Budi  | Jakarta    | 2025-02-03
3  | Citra | Surabaya   | 2025-02-20
4  | Dewi  | Bandung    | 2025-03-11
5  | Eko   | Yogyakarta | 2025-04-02
6  | Fajar | Jakarta    | 2025-05-19
7  | Gita  | Medan      | 2025-06-07
8  | Hadi  | Jakarta    | 2025-06-30
(8 rows)
```

`SELECT *` means "all columns". In real code, name the columns you need: the query is easier to read, and it keeps working when someone adds a column.

```sql run
SELECT name, price FROM products;
```
```output
name             | price
-----------------+------
Kopi Gayo 250g   | 65000
Teh Melati       | 18000
Keripik Singkong | 12000
Kacang Mete      | 45000
Sambal Bawang    | 25000
Rendang Kaleng   | 55000
Gula Aren        | 22000
Cokelat Bali     | 38000
Sirup Markisa    | 32000
Kerupuk Udang    | 15000
(10 rows)
```

SQL keywords are not case-sensitive (`select` works too), but writing them in capitals makes queries easier to read. End each statement with `;`.

## Choosing rows with WHERE

`WHERE` keeps only the rows for which a condition is true. Text goes in single quotes.

```sql run
SELECT name, city
FROM customers
WHERE city = 'Jakarta';

SELECT name, price
FROM products
WHERE category = 'snack' AND price < 40000;
```
```output
name  | city
------+--------
Budi  | Jakarta
Fajar | Jakarta
Hadi  | Jakarta
(3 rows)

name             | price
-----------------+------
Keripik Singkong | 12000
Cokelat Bali     | 38000
Kerupuk Udang    | 15000
(3 rows)
```

Conditions combine with `AND`, `OR` and `NOT`, and compare with `=`, `<>` (not equal), `<`, `<=`, `>`, `>=`. A few more are handy:

```sql run
SELECT name FROM products WHERE category IN ('drink', 'food');
SELECT name FROM products WHERE price BETWEEN 20000 AND 40000;
SELECT name FROM products WHERE name LIKE 'K%';
```
```output
name
--------------
Kopi Gayo 250g
Teh Melati
Sambal Bawang
Rendang Kaleng
Gula Aren
Sirup Markisa
(6 rows)

name
-------------
Sambal Bawang
Gula Aren
Cokelat Bali
Sirup Markisa
(4 rows)

name
----------------
Kopi Gayo 250g
Keripik Singkong
Kacang Mete
Kerupuk Udang
(4 rows)
```

`LIKE` matches patterns: `%` stands for any text, `_` for exactly one character. So `'K%'` means "starts with K".

## Sorting and limiting

Rows come back in no guaranteed order unless you ask for one. `ORDER BY` sorts, `DESC` reverses, and `LIMIT` keeps the first few rows.

```sql run
SELECT name, price
FROM products
ORDER BY price DESC
LIMIT 3;
```
```output
name           | price
---------------+------
Kopi Gayo 250g | 65000
Rendang Kaleng | 55000
Kacang Mete    | 45000
(3 rows)
```

The clauses always go in this order: `SELECT` … `FROM` … `WHERE` … `ORDER BY` … `LIMIT`. Writing them in another order is the most common syntax error.

## When a value is missing: NULL

A missing value in SQL is `NULL`. It is not zero and not empty text: it means "unknown", so `= NULL` is never true. Test for it with `IS NULL` or `IS NOT NULL`.

```sql run
SELECT 1 + NULL AS sum, NULL = NULL AS same, NULL IS NULL AS is_null;
```
```output
sum  | same | is_null
-----+------+--------
NULL | NULL | 1
(1 row)
```

`AS` gives a column a name of your choice, called an **alias**. In SQLite, true and false come back as 1 and 0.

<!-- quiz -->
1. What does `SELECT name FROM customers WHERE city = 'Bandung';` return?
   - [x] The names of the customers who live in Bandung
   - [ ] Every column of the customers in Bandung
   - [ ] The number of customers in Bandung
   > It selects one column, name, and keeps only the rows whose city is Bandung.
2. Which query returns the three cheapest products?
   - [ ] `SELECT * FROM products LIMIT 3;`
   - [x] `SELECT * FROM products ORDER BY price LIMIT 3;`
   - [ ] `SELECT * FROM products ORDER BY price DESC LIMIT 3;`
   > Without ORDER BY the order is not defined; DESC would give the three most expensive.
3. How do you find rows where `email` has no value?
   - [ ] `WHERE email = NULL`
   - [x] `WHERE email IS NULL`
   - [ ] `WHERE email = ''`
   > NULL means unknown, so a comparison with = is never true; use IS NULL.
4. What does `name LIKE '%a'` match?
   - [ ] Names that start with a
   - [x] Names that end with a
   - [ ] Names that contain exactly one a
   > % stands for any text, so the pattern is "anything, then a at the end".
<!-- /quiz -->
