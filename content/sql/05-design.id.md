---
title: Merancang database
minutes: 30
summary: Mengubah sebuah masalah menjadi tabel, relasi one-to-many dan many-to-many, normalisasi (satu fakta di satu tempat), index dan biayanya, serta view.
---

## Dari masalah ke tabel

Mulailah dari hal-hal yang dibicarakan masalahnya: untuk perpustakaan, **anggota**, **buku**, dan **peminjaman**. Setiap jenis hal menjadi tabel, setiap sifatnya menjadi kolom, dan setiap tabel mendapat primary key. Lalu tanyakan bagaimana mereka berhubungan.

## Relasi

- **One-to-many**: satu pelanggan punya banyak pesanan; setiap pesanan punya satu pelanggan. Taruh key sisi "satu" di tabel "banyak": `orders.customer_id`.
- **Many-to-many**: sebuah pesanan punya banyak produk, dan sebuah produk ada di banyak pesanan. Tidak ada tabel yang bisa menyimpan id tabel lainnya, jadi tabel ketiga, **tabel penghubung** (junction table), menyimpan pasangannya: `order_items(order_id, product_id, qty)`. Tabel ini juga tempat yang wajar untuk fakta tentang pasangan itu, seperti jumlahnya.
- **One-to-one**: jarang; biasanya kolom-kolomnya memang seharusnya ada di tabel yang sama.

<!-- diagram: sql-shop -->

## Satu fakta di satu tempat

**Normalisasi** berarti setiap fakta disimpan sekali. Bandingkan dengan rancangan yang menyalin pelanggan ke setiap pesanan:

```sql run
CREATE TABLE orders_flat (id INTEGER, customer TEXT, city TEXT, product TEXT);
INSERT INTO orders_flat VALUES
  (1, 'Ana', 'Bandung', 'Kopi Gayo 250g'),
  (2, 'Ana', 'Bandng', 'Teh Melati'),
  (3, 'Ana', 'Bandung', 'Gula Aren');
SELECT city, COUNT(*) AS orders FROM orders_flat GROUP BY city;
```
```output
INSERT: 3 rows changed

city    | orders
--------+-------
Bandng  | 1
Bandung | 2
(2 rows)
```

Satu salah ketik, dan Ana sekarang tinggal di dua kota. Di rancangan toko, kotanya disimpan sekali di `customers`, jadi tidak mungkin bertentangan dengan dirinya sendiri. Pegangannya: kalau kamu harus memperbarui fakta yang sama di beberapa baris, fakta itu layak punya tabel sendiri.

## Index: pencarian cepat

Tanpa bantuan, `WHERE city = 'Jakarta'` membaca setiap baris: tidak masalah untuk 8 pelanggan, lambat untuk 8 juta. **Index** adalah struktur terurut, seperti indeks di bagian belakang buku, yang langsung melompat ke baris yang cocok. `EXPLAIN QUERY PLAN` menunjukkan bagaimana SQLite akan menjalankan sebuah query.

```sql run
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = 'Jakarta';
CREATE INDEX idx_customers_city ON customers(city);
EXPLAIN QUERY PLAN SELECT * FROM customers WHERE city = 'Jakarta';
```
```output
QUERY PLAN
`--SCAN customers

QUERY PLAN
`--SEARCH customers USING INDEX idx_customers_city (city=?)
```

"SCAN" membaca seluruh tabel; "SEARCH ... USING INDEX" melompat ke barisnya, beda O(n) dan O(log n) yang sama seperti linear search dan binary search. Index tidak gratis: setiap index memakan ruang dan harus diperbarui di setiap insert dan update. Tambahkan untuk kolom yang sering kamu cari, join, dan urutkan; primary key sudah ber-index.

## View: query yang disimpan

**View** memberi nama pada sebuah query, sehingga join yang rumit bisa dipakai seperti tabel:

```sql run
CREATE VIEW order_totals AS
SELECT o.id, c.name, SUM(p.price * i.qty) AS total
FROM orders AS o
JOIN customers AS c ON c.id = o.customer_id
JOIN order_items AS i ON i.order_id = o.id
JOIN products AS p ON p.id = i.product_id
GROUP BY o.id;

SELECT * FROM order_totals WHERE total > 100000 ORDER BY total DESC;
```
```output
id | name  | total
---+-------+-------
5  | Dewi  | 182000
2  | Budi  | 128000
8  | Fajar | 120000
4  | Citra | 114000
(4 rows)
```

View tidak menyimpan data sendiri: ia menjalankan query-nya setiap kali dipakai, jadi selalu terbaru.

<!-- quiz -->
1. Pesanan dan produk berelasi many-to-many. Bagaimana menyimpannya?
   - [ ] Kolom product_id di orders
   - [ ] Kolom order_id di products
   - [x] Tabel penghubung dengan satu baris per pasangan (pesanan, produk)
   > Tidak ada sisi yang bisa menyimpan daftar, jadi pasangannya mendapat tabel sendiri.
2. Sebuah tabel menyimpan kota pelanggan di setiap pesanan. Apa yang bisa salah?
   - [x] Salinannya bisa saling bertentangan, misalnya setelah salah ketik atau pindah kota
   - [ ] Query menjadi mustahil
   - [ ] SQLite menolak tabelnya
   > Menyimpan fakta sekali adalah inti normalisasi.
3. Apa yang dipercepat index pada `customers(city)`?
   - [x] Query yang mencari, join, atau mengurutkan berdasarkan city
   - [ ] Setiap insert ke customers
   - [ ] Setiap query di setiap tabel
   > Insert justru sedikit lebih lambat, karena index harus ikut diperbarui.
4. Apa itu view?
   - [ ] Salinan sebuah tabel
   - [x] Query bernama yang dijalankan setiap kali dipakai
   - [ ] Cadangan database
   > View menyimpan query-nya, bukan datanya, jadi selalu menampilkan data terbaru.
<!-- /quiz -->
