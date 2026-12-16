---
title: Menghitung, menjumlah, dan mengelompokkan
minutes: 25
summary: Fungsi agregat (COUNT, SUM, AVG, MIN, MAX), DISTINCT, GROUP BY untuk satu hasil per kelompok, HAVING untuk menyaring kelompok, dan kolom hasil perhitungan.
---

## Banyak baris menjadi satu angka

**Fungsi agregat** mengubah banyak baris menjadi satu nilai. Lima fungsi ini mencakup sebagian besar kebutuhan:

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

`COUNT(*)` menghitung baris; `COUNT(kolom)` hanya menghitung baris yang kolom itu tidak NULL. Gabungkan agregat dengan `WHERE` untuk mengagregasi sebagian baris saja:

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

## Nilai yang berbeda

`DISTINCT` membuang baris duplikat dari hasil, yang menjawab pertanyaan seperti "di kota mana saja pelanggan kita tinggal?".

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

## Satu hasil per kelompok: GROUP BY

`GROUP BY` membagi baris menjadi kelompok yang nilainya sama lalu menjalankan agregat sekali per kelompok. Setiap kolom di `SELECT` harus berupa kolom pengelompokan atau agregat. `ROUND` menjaga rata-ratanya tetap mudah dibaca.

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

## Menyaring kelompok: HAVING

`WHERE` menyaring baris **sebelum** pengelompokan; `HAVING` menyaring kelompok **setelah** pengelompokan, jadi bisa memakai agregat. Pelanggan mana yang memesan lebih dari sekali?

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

Urutan lengkap klausanya sekarang: `SELECT` … `FROM` … `WHERE` … `GROUP BY` … `HAVING` … `ORDER BY` … `LIMIT`.

## Menghitung kolom baru

Kolom di `SELECT` bisa berupa ekspresi apa pun: aritmetika, fungsi teks, atau `CASE` yang memilih nilai berdasarkan kondisi.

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

Di SQLite, membagi dua bilangan bulat menghasilkan bilangan bulat, seperti di banyak bahasa: `7 / 2` hasilnya 3. Tulis `7.0 / 2` kalau kamu ingin 3.5.

<!-- quiz -->
1. Apa hasil `SELECT COUNT(*) FROM orders WHERE status = 'pending';`?
   - [x] Satu angka: berapa pesanan yang masih pending
   - [ ] Setiap pesanan yang pending
   - [ ] Jumlah status yang ada
   > COUNT(*) mengubah baris-baris yang cocok menjadi satu hitungan.
2. Kamu ingin jumlah produk per kategori. Klausa apa yang dibutuhkan?
   - [ ] `ORDER BY category`
   - [x] `GROUP BY category`
   - [ ] `DISTINCT category`
   > GROUP BY membuat satu kelompok per kategori, dan COUNT berjalan sekali per kelompok.
3. Kenapa `WHERE COUNT(*) > 1` gagal?
   - [x] WHERE melihat baris satu per satu sebelum pengelompokan; kondisi pada agregat ditaruh di HAVING
   - [ ] COUNT tidak bisa dibandingkan dengan angka
   - [ ] Query-nya butuh LIMIT
   > HAVING menyaring kelompok setelah agregatnya dihitung.
4. Berapa `SELECT 7 / 2;` di SQLite?
   - [ ] 3.5
   - [x] 3
   - [ ] 4
   > Dua bilangan bulat menghasilkan pembagian bulat; pakai 7.0 / 2 untuk 3.5.
<!-- /quiz -->
