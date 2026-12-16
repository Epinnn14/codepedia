---
title: Himpunan, relasi, dan fungsi
minutes: 25
summary: Himpunan dan operasinya (gabungan, irisan, selisih), himpunan bagian dan perkalian Kartesius, relasi, serta fungsi sebagai pemetaan, dengan set dan dictionary Python.
---

## Himpunan

**Himpunan** adalah kumpulan elemen yang berbeda tanpa urutan. `set` di Python adalah ide yang sama, karena itulah set membuang duplikat dan menjawab "apakah x ada di dalamnya?" dalam satu langkah.

<!-- diagram: set-venn -->

```python run
python_club = {"Ana", "Budi", "Citra", "Dewi"}
data_club = {"Citra", "Dewi", "Eko"}

print(sorted(python_club | data_club))   # gabungan: ada di salah satu
print(sorted(python_club & data_club))   # irisan: ada di keduanya
print(sorted(python_club - data_club))   # selisih: hanya di yang pertama
print(sorted(python_club ^ data_club))   # selisih simetris: tepat di satu
```
```output
['Ana', 'Budi', 'Citra', 'Dewi', 'Eko']
['Citra', 'Dewi']
['Ana', 'Budi']
['Ana', 'Budi', 'Eko']
```

Ukuran gabungan menghitung irisannya sekali saja: |A ∪ B| = |A| + |B| − |A ∩ B|, di sini 4 + 3 − 2 = 5. Aturan **inklusi-eksklusi** ini adalah awal dari ilmu menghitung, di bab berikutnya.

## Himpunan bagian dan himpunan kosong

A adalah **himpunan bagian** dari B (A ⊆ B) jika setiap elemen A juga ada di B. Himpunan kosong ∅ adalah himpunan bagian dari setiap himpunan.

```python run
admins = {"Ana"}
users = {"Ana", "Budi", "Citra"}
print(admins <= users, users <= admins, set() <= admins)
```
```output
True False True
```

## Perkalian Kartesius

**Perkalian Kartesius** A × B adalah himpunan semua pasangan (a, b). Itu adalah setiap sel dalam sebuah grid, setiap kombinasi pilihan, dan persis yang dihasilkan `JOIN` database tanpa syarat.

```python run
from itertools import product

sizes = ["S", "M", "L"]
colours = ["red", "blue"]
pairs = list(product(sizes, colours))
print(len(pairs), "=", len(sizes), "x", len(colours))
print(pairs[:3])
```
```output
6 = 3 x 2
[('S', 'red'), ('S', 'blue'), ('M', 'red')]
```

## Relasi dan fungsi

**Relasi** adalah himpunan pasangan yang menyatakan elemen mana yang berhubungan, misalnya "mahasiswa s mengambil mata kuliah c". **Fungsi** f: A → B adalah relasi di mana setiap elemen A punya tepat satu pasangan di B. Dictionary adalah fungsi dari key ke value-nya.

Dua sifat yang sering penting:

- **injektif** (satu-satu): input berbeda menghasilkan output berbeda, jadi kamu bisa kembali dari output ke input;
- **surjektif** (pada): setiap elemen B adalah output dari sesuatu.

```python run
student_id = {"Ana": 101, "Budi": 102, "Citra": 103}
grade = {"Ana": "A", "Budi": "B", "Citra": "A"}

injective = lambda f: len(set(f.values())) == len(f)
print(injective(student_id), injective(grade))

# fungsi injektif bisa dibalik
by_id = {v: k for k, v in student_id.items()}
print(by_id[102])
```
```output
True False
Budi
```

Fungsi hash sengaja dibuat **tidak** injektif (banyak input berbagi output yang sama), karena itulah dua kata sandi berbeda secara teori bisa punya hash yang sama.

<!-- quiz -->
1. A = {1, 2, 3}, B = {2, 3, 4}. Berapa A ∩ B?
   - [x] {2, 3}
   - [ ] {1, 2, 3, 4}
   - [ ] {1}
   > Irisan berisi elemen yang ada di keduanya.
2. |A| = 10, |B| = 8, dan |A ∩ B| = 3. Berapa |A ∪ B|?
   - [ ] 18
   - [x] 15
   - [ ] 21
   > 10 + 8 menghitung 3 elemen bersama dua kali, jadi kurangi sekali.
3. Ada berapa pasangan di A × B jika |A| = 4 dan |B| = 5?
   - [ ] 9
   - [x] 20
   - [ ] 45
   > Setiap elemen A berpasangan dengan setiap elemen B.
4. Dictionary mana yang menggambarkan fungsi injektif?
   - [x] `{"a": 1, "b": 2, "c": 3}`
   - [ ] `{"a": 1, "b": 1, "c": 2}`
   - [ ] `{"a": 0, "b": 0, "c": 0}`
   > Injektif berarti tidak ada dua key yang berbagi value.
<!-- /quiz -->
