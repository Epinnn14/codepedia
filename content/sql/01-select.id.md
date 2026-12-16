---
title: Tabel dan query pertamamu
minutes: 25
summary: Apa itu database relasional, toko contoh yang dipakai di jalur ini, dan SELECT dengan WHERE, ORDER BY, dan LIMIT untuk mengajukan pertanyaan ke sebuah tabel.
---

## Untuk apa database

Variabel program hilang ketika program berhenti. **Database** menyimpan data dengan aman di disk, bisa dipakai banyak program dan orang sekaligus, dan menjawab pertanyaan tentang jutaan baris dalam sekejap. Hampir setiap aplikasi yang kamu pakai, dari toko online, bank, sampai sistem sekolah, menyimpan datanya di database.

**Database relasional** menyimpan data dalam **tabel**. Tabel mirip spreadsheet dengan aturan ketat: setiap **baris** adalah satu hal (seorang pelanggan, sebuah pesanan), dan setiap **kolom** punya nama dan tipe. Kamu berbicara dengannya memakai **SQL** (Structured Query Language), yang bentuknya sama di SQLite, PostgreSQL, MySQL, dan SQL Server, dengan sedikit perbedaan. Contoh di sini berjalan di **SQLite**, langsung di browsermu.

## Toko contoh

Setiap contoh di jalur ini dimulai dengan database kecil yang sama: Toko Sari, sebuah toko online. Ada empat tabel yang terhubung lewat id:

<!-- diagram: sql-shop -->

Jalankan contoh ini untuk melihat pelanggannya. Kamu bisa mengedit contoh mana pun lalu menjalankannya lagi; setiap run dimulai dari salinan toko yang baru, jadi kamu tidak bisa merusak apa pun.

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

`SELECT *` berarti "semua kolom". Di kode sungguhan, sebutkan kolom yang kamu butuhkan: query-nya lebih mudah dibaca, dan tetap jalan ketika seseorang menambah kolom.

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

Kata kunci SQL tidak peka huruf besar-kecil (`select` juga jalan), tetapi menulisnya dengan huruf kapital membuat query lebih mudah dibaca. Akhiri setiap perintah dengan `;`.

## Memilih baris dengan WHERE

`WHERE` hanya menyimpan baris yang kondisinya benar. Teks ditulis di antara tanda kutip tunggal.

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

Kondisi bisa digabung dengan `AND`, `OR`, dan `NOT`, dan dibandingkan dengan `=`, `<>` (tidak sama), `<`, `<=`, `>`, `>=`. Beberapa lainnya juga berguna:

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

`LIKE` mencocokkan pola: `%` mewakili teks apa pun, `_` tepat satu karakter. Jadi `'K%'` berarti "diawali K".

## Mengurutkan dan membatasi

Baris kembali tanpa urutan yang pasti kecuali kamu memintanya. `ORDER BY` mengurutkan, `DESC` membalik urutannya, dan `LIMIT` menyimpan beberapa baris pertama saja.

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

Urutan klausanya selalu begini: `SELECT` … `FROM` … `WHERE` … `ORDER BY` … `LIMIT`. Menulisnya dengan urutan lain adalah kesalahan sintaks yang paling sering.

## Ketika nilai tidak ada: NULL

Nilai yang tidak ada di SQL disebut `NULL`. Ini bukan nol dan bukan teks kosong: artinya "tidak diketahui", jadi `= NULL` tidak pernah benar. Ujilah dengan `IS NULL` atau `IS NOT NULL`.

```sql run
SELECT 1 + NULL AS sum, NULL = NULL AS same, NULL IS NULL AS is_null;
```
```output
sum  | same | is_null
-----+------+--------
NULL | NULL | 1
(1 row)
```

`AS` memberi kolom nama pilihanmu, yang disebut **alias**. Di SQLite, benar dan salah dikembalikan sebagai 1 dan 0.

<!-- quiz -->
1. Apa hasil `SELECT name FROM customers WHERE city = 'Bandung';`?
   - [x] Nama pelanggan yang tinggal di Bandung
   - [ ] Semua kolom pelanggan di Bandung
   - [ ] Jumlah pelanggan di Bandung
   > Query ini memilih satu kolom, name, dan hanya menyimpan baris yang city-nya Bandung.
2. Query mana yang mengembalikan tiga produk termurah?
   - [ ] `SELECT * FROM products LIMIT 3;`
   - [x] `SELECT * FROM products ORDER BY price LIMIT 3;`
   - [ ] `SELECT * FROM products ORDER BY price DESC LIMIT 3;`
   > Tanpa ORDER BY urutannya tidak pasti; DESC akan memberi tiga yang termahal.
3. Bagaimana mencari baris yang `email`-nya tidak berisi nilai?
   - [ ] `WHERE email = NULL`
   - [x] `WHERE email IS NULL`
   - [ ] `WHERE email = ''`
   > NULL berarti tidak diketahui, jadi perbandingan dengan = tidak pernah benar; pakai IS NULL.
4. Apa yang dicocokkan `name LIKE '%a'`?
   - [ ] Nama yang diawali a
   - [x] Nama yang diakhiri a
   - [ ] Nama yang berisi tepat satu a
   > % mewakili teks apa pun, jadi polanya "apa saja, lalu a di akhir".
<!-- /quiz -->
