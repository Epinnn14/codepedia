---
title: Subquery, CTE, dan window function
minutes: 30
summary: Query di dalam query, WITH untuk menamai langkah-langkah query yang panjang, window function untuk peringkat dan total berjalan, dan cara membaca query seperti profesional.
---

## Query di dalam query

**Subquery** adalah `SELECT` di dalam tanda kurung, dipakai di tempat yang mengharapkan sebuah nilai atau daftar. Produk mana yang harganya di atas rata-rata?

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

Dengan `IN`, subquery memberi daftar: pelanggan yang setidaknya pernah memesan sekali.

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

## WITH: menamai langkah-langkahnya

Query yang panjang lebih mudah dibaca sebagai langkah-langkah. `WITH` mendefinisikan hasil antara yang diberi nama, disebut **common table expression** (CTE), yang dipakai query terakhir seperti tabel.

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

## Window function

`GROUP BY` memadatkan setiap kelompok menjadi satu baris. **Window function** menghitung atas sebuah kelompok tetapi tetap menyimpan setiap baris, sehingga peringkat dan total berjalan menjadi mudah. `OVER (...)` menentukan baris mana yang membentuk window-nya.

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

`PARTITION BY` memulai ulang window untuk setiap kategori. Total berjalan menjumlahkan baris-baris sejauh ini:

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

## Membaca query seperti profesional

SQL ditulis dengan satu urutan dan dijalankan dengan urutan lain. Kira-kira database bekerja seperti ini:

1. `FROM` dan `JOIN`: baris apa saja yang ada,
2. `WHERE`: baris mana yang tetap,
3. `GROUP BY` dan `HAVING`: kelompok dan kelompok mana yang tetap,
4. window function, lalu `SELECT`: kolom-kolomnya,
5. `ORDER BY`, lalu `LIMIT`.

Karena itulah alias yang didefinisikan di `SELECT` tidak bisa dipakai di `WHERE` (belum ada), tetapi bisa dipakai di `ORDER BY`. Ketika sebuah query mengejutkanmu, baca dengan urutan ini dan periksa barisnya setelah setiap langkah.

<!-- quiz -->
1. Dengan apa `WHERE price > (SELECT AVG(price) FROM products)` membandingkan?
   - [x] Harga rata-rata semua produk, dihitung oleh subquery
   - [ ] Harga baris sebelumnya
   - [ ] Tidak ada: subquery tidak boleh di WHERE
   > Subquery di dalam kurung memberi satu nilai yang dipakai kondisinya.
2. Apa alasan utama memakai WITH?
   - [ ] Membuat query lebih cepat
   - [x] Menamai langkah-langkah query yang panjang, sehingga terbaca dari atas ke bawah
   - [ ] Membuat tabel yang tetap ada setelah query
   > CTE hanya ada untuk query itu saja.
3. Apa beda window function dengan GROUP BY?
   - [x] Ia menghitung atas sekelompok baris tetapi tetap menyimpan setiap baris di hasilnya
   - [ ] Ia hanya bekerja di satu tabel
   - [ ] Ia tidak bisa mengurutkan
   > GROUP BY memberi satu baris per kelompok; window menyimpan barisnya dan menambah satu kolom.
4. Kenapa alias dari SELECT tidak bisa dipakai di WHERE?
   - [ ] Alias hanya untuk tampilan
   - [x] WHERE berjalan sebelum SELECT, jadi aliasnya belum ada
   - [ ] SQLite tidak mendukung alias
   > Urutan logisnya FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
<!-- /quiz -->
