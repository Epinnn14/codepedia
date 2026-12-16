---
title: Membuat dan mengubah data
minutes: 30
summary: CREATE TABLE dengan tipe dan constraint, INSERT, UPDATE, dan DELETE (dan kenapa WHERE sangat penting di sana), serta transaksi yang membuat beberapa perubahan terjadi semua atau tidak sama sekali.
---

## Membuat tabel

`CREATE TABLE` menamai tabel dan kolom-kolomnya, masing-masing dengan tipe dan **constraint** opsional: aturan yang ditegakkan database untukmu.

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

- `PRIMARY KEY` mengenali setiap baris; `INTEGER PRIMARY KEY` otomatis mendapat nomor berikutnya kalau kamu tidak mengisinya.
- `NOT NULL` melarang nilai kosong, `UNIQUE` melarang duplikat, `CHECK` menguji kondisi apa pun.
- `REFERENCES` membuat **foreign key**: nilainya harus ada di tabel lain.

## Constraint berkata tidak

Constraint menahan data yang salah di pintu masuk, program mana pun yang mengirimnya:

```sql run
INSERT INTO products (name, category, price) VALUES ('Mystery box', 'snack', NULL);
```
```output
Error: NOT NULL constraint failed: products.price
```

Insert-nya ditolak dan tidak ada yang berubah. Database yang menolak data yang salah jauh lebih mudah dipercaya daripada kode yang harus memeriksa di mana-mana.

## UPDATE dan DELETE: perhatikan WHERE

`UPDATE` mengubah kolom baris-baris yang cocok dengan `WHERE`; `DELETE` menghapusnya.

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

Menghapus pesanan 4 ditolak, karena pesanan 4 masih punya item di `order_items`, dan foreign key tidak membiarkan sebuah item menunjuk pesanan yang sudah tidak ada:

```sql run
DELETE FROM orders WHERE id = 4;
```
```output
Error: FOREIGN KEY constraint failed
```

Hapus item-itemnya dulu, baru pesanannya:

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

**Tanpa `WHERE`, perubahannya berlaku untuk setiap baris.** `UPDATE products SET price = 0;` membuat semua produk gratis. Kebiasaan yang aman: tulis dulu `SELECT` dengan `WHERE` yang sama, periksa barisnya, baru ubah menjadi `UPDATE` atau `DELETE`.

## Transaksi: semua atau tidak sama sekali

Beberapa perubahan harus terjadi bersama: memindahkan stok dari satu gudang ke gudang lain harus mengurangi **dan** menambah, tidak boleh hanya salah satu. **Transaksi** mengelompokkan perintah: `COMMIT` menyimpan semuanya, `ROLLBACK` membatalkan semuanya.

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

Kalau program crash di tengah transaksi, database membatalkannya sendiri. Inilah yang menjaga transfer bank tidak kehilangan uang di tengah jalan.

<!-- quiz -->
1. Apa yang terjadi dengan `DELETE FROM orders;` (tanpa WHERE)?
   - [ ] Error, karena WHERE wajib
   - [x] Semua pesanan dihapus
   - [ ] Hanya pesanan pertama yang dihapus
   > Tanpa WHERE perintahnya berlaku untuk semua baris, karena itu periksa dulu dengan SELECT.
2. Sebuah insert mengisi `price` dengan NULL, padahal kolomnya `NOT NULL`. Apa yang terjadi?
   - [x] Insert-nya ditolak dan tidak ada yang berubah
   - [ ] Harganya diisi 0
   - [ ] Barisnya masuk dengan peringatan
   > Constraint ditegakkan oleh database itu sendiri.
3. Apa yang dilakukan ROLLBACK?
   - [ ] Menghapus tabel
   - [x] Membatalkan setiap perubahan sejak BEGIN
   - [ ] Mengulang perintah terakhir
   > Transaksi itu semua atau tidak sama sekali: ROLLBACK adalah "tidak sama sekali".
4. Apa yang dijamin `REFERENCES customers(id)` pada `orders.customer_id`?
   - [ ] Id pelanggan unik
   - [x] Setiap pesanan menunjuk pelanggan yang benar-benar ada
   - [ ] Pesanan diurutkan per pelanggan
   > Foreign key menjaga hubungan antartabel tetap sah.
<!-- /quiz -->
