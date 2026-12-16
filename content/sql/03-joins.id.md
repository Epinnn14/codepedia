---
title: Menggabungkan tabel
minutes: 30
summary: Kenapa data dipecah ke beberapa tabel, INNER JOIN untuk menggabungkan baris yang cocok, LEFT JOIN untuk menyimpan baris tanpa pasangan, join beberapa tabel, dan menjawab pertanyaan nyata dengan join dan pengelompokan.
---

## Kenapa datanya dipecah

Sebuah pesanan tidak menyimpan nama dan kota pelanggan; ia menyimpan `customer_id`, rujukan ke sebuah baris di `customers`. Setiap fakta ada di satu tempat, jadi ketika Ana pindah kota, cukup satu baris yang berubah dan semua pesanannya langsung benar. Untuk melihat nama di samping pesanan, kamu **join** tabel-tabelnya.

## INNER JOIN: baris yang cocok

`JOIN ... ON` memasangkan setiap baris satu tabel dengan baris tabel lain yang memenuhi kondisinya. Ketika kedua tabel punya kolom dengan nama sama (di sini `id`), tulis `tabel.kolom`; alias pendek setelah nama tabel (`o`, `c`) membuatnya tetap mudah dibaca.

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

`JOIN` biasa adalah **inner join**: sebuah baris hanya muncul kalau punya pasangan di kedua sisi.

<!-- diagram: sql-join -->

## LEFT JOIN: simpan baris tanpa pasangan

Ada pelanggan yang belum pernah memesan. Inner join membuang mereka; **LEFT JOIN** menyimpan setiap baris tabel kiri dan mengisi sisi yang tidak ada dengan `NULL`.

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

`COUNT(o.id)` hanya menghitung pesanan yang benar-benar ada, jadi Hadi, yang belum pernah memesan, mendapat 0. Dengan `COUNT(*)` ia akan mendapat 1, karena barisnya yang berisi NULL tetap sebuah baris. Untuk mencari baris **tanpa** pasangan, simpan yang NULL:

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

## Join lebih dari dua tabel

Produk sebuah pesanan ada di `order_items`, yang menghubungkan pesanan dengan produk. Rangkai join-nya: setiap `JOIN` menambah satu tabel.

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

## Pertanyaan nyata

Join dan pengelompokan bersama-sama menjawab kebanyakan pertanyaan bisnis. Berapa total belanja setiap pelanggan untuk pesanan yang tidak dibatalkan?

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

Bangun query seperti ini bertahap: mulai dari join-nya dengan `SELECT *` dan `LIMIT`, periksa barisnya sudah benar, lalu tambahkan `WHERE`, lalu kelompokkan.

<!-- quiz -->
1. Kenapa `orders` menyimpan `customer_id`, bukan nama pelanggan?
   - [x] Agar setiap fakta disimpan sekali: mengubah data pelanggan cukup mengubah satu baris
   - [ ] Angka lebih cepat diketik
   - [ ] SQL tidak bisa menyimpan nama di dua tabel
   > Menyimpan data di satu tempat mencegah salinan yang saling bertentangan.
2. Join mana yang menyimpan pelanggan yang belum punya pesanan?
   - [ ] `JOIN`
   - [x] `customers LEFT JOIN orders`
   - [ ] `orders LEFT JOIN customers`
   > LEFT JOIN menyimpan setiap baris tabel di sebelah kirinya, di sini customers.
3. Dua tabel yang di-join sama-sama punya kolom `id`. Apa yang terjadi dengan `SELECT id`?
   - [ ] SQLite memilih tabel pertama
   - [x] Error "ambiguous column name"; tulis `orders.id` atau `o.id`
   - [ ] Keduanya dikembalikan
   > Sebut nama tabel atau aliasnya untuk menunjukkan id yang dimaksud.
4. Setelah LEFT JOIN, bagaimana menyimpan hanya baris yang tidak punya pasangan?
   - [x] `WHERE tabel_kanan.id IS NULL`
   - [ ] `WHERE tabel_kanan.id = 0`
   - [ ] `HAVING COUNT(*) = 0`
   > Sisi yang tidak ada diisi NULL, jadi menguji NULL akan menemukannya.
<!-- /quiz -->
