---
title: Logika dan tabel kebenaran
minutes: 25
summary: Pernyataan yang benar atau salah, and, or, not dan implikasi, tabel kebenaran yang dibuat oleh program, hukum De Morgan untuk menyederhanakan kondisi, serta "untuk semua" dan "ada" sebagai all() dan any().
---

## Pernyataan dan penghubung

Logika membahas **pernyataan** yang bernilai benar atau salah, dan cara menggabungkannya. Setiap `if` yang kamu tulis adalah logika, jadi dengan memahami aturannya kamu bisa menulis kondisi yang benar dan sederhana.

| Penghubung | Python | Benar ketika |
| --- | --- | --- |
| not p | `not p` | p salah |
| p and q | `p and q` | keduanya benar |
| p or q | `p or q` | minimal satu benar |
| p implies q | `(not p) or q` | p salah, atau q benar |

## Tabel kebenaran lewat program

**Tabel kebenaran** mendaftar setiap kombinasi input. Dengan dua pernyataan ada 2 × 2 = 4 baris; program bisa menuliskan semuanya:

```python run
from itertools import product

print(" p     q     p and q  p or q  p implies q")
for p, q in product([True, False], repeat=2):
    implies = (not p) or q
    print(f" {p!s:5} {q!s:5} {p and q!s:8} {p or q!s:7} {implies}")
```
```output
 p     q     p and q  p or q  p implies q
 True  True  True     True    True
 True  False False    True    False
 False True  False    True    True
 False False False    False   True
```

**Implikasi** sering membingungkan: "jika hujan, tanah basah" hanya salah ketika hujan turun dan tanahnya kering. Ketika tidak hujan, pernyataan itu tidak mengklaim apa pun, jadi dianggap benar.

## Kondisi yang setara: hukum De Morgan

Dua kondisi **setara** jika hasilnya sama di setiap baris. Hukum De Morgan menjelaskan cara `not` masuk ke dalam kurung, sambil menukar `and` dan `or`:

- `not (a and b)` sama dengan `(not a) or (not b)`
- `not (a or b)` sama dengan `(not a) and (not b)`

Program bisa memeriksanya untuk setiap kasus, dan itulah bukti dengan tabel kebenaran:

```python run
from itertools import product

same_1 = all((not (a and b)) == ((not a) or (not b)) for a, b in product([True, False], repeat=2))
same_2 = all((not (a or b)) == ((not a) and (not b)) for a, b in product([True, False], repeat=2))
print(same_1, same_2)

age, member = 15, False
# "not (dewasa and anggota)" lebih mudah dibaca sebagai "tidak dewasa or bukan anggota"
print(not (age >= 18 and member), age < 18 or not member)
```
```output
True True
True True
```

Begitulah cara menyederhanakan `if not (...)` yang ruwet: dorong `not` ke dalam dan tukar setiap `and`/`or`.

## Untuk semua, dan ada

"Setiap nilai minimal 50" adalah pernyataan tentang semua elemen: **untuk semua** (∀). "Ada nilai 100" menyatakan **ada** (∃) satu. Python punya keduanya:

```python run
scores = [72, 88, 95, 64]
print(all(s >= 50 for s in scores))   # untuk semua
print(any(s == 100 for s in scores))  # ada
print(not all(s >= 70 for s in scores), any(s < 70 for s in scores))  # De Morgan lagi
```
```output
True
False
True True
```

`all([])` bernilai `True` dan `any([])` bernilai `False`: klaim tentang setiap elemen list kosong tidak punya contoh yang membantahnya. Ingat ini ketika list kosong sampai ke `if` kamu.

<!-- quiz -->
1. Kapan `p and q` benar?
   - [x] Hanya ketika p dan q sama-sama benar
   - [ ] Ketika minimal satu benar
   - [ ] Ketika tepat satu benar
   > and butuh keduanya; or butuh minimal satu.
2. "Jika hujan, saya membawa payung." Tidak hujan dan saya membawa payung. Apakah pernyataannya salah?
   - [ ] Ya
   - [x] Tidak: implikasi hanya salah ketika syaratnya terpenuhi dan hasilnya tidak
   - [ ] Tidak bisa ditentukan
   > p implies q hanya salah untuk p benar dan q salah.
3. Kondisi mana yang setara dengan `not (x > 0 and y > 0)`?
   - [ ] `x <= 0 and y <= 0`
   - [x] `x <= 0 or y <= 0`
   - [ ] `x > 0 or y > 0`
   > De Morgan: not masuk ke dalam dan mengubah and menjadi or.
4. Berapa nilai `all(x > 0 for x in [])`?
   - [x] True
   - [ ] False
   - [ ] Error
   > Tidak ada elemen yang membantah klaimnya, jadi klaim itu berlaku.
<!-- /quiz -->
