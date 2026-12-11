---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa hasil `"python"[1:4]`?
   - [ ] `"pyt"`
   - [x] `"yth"`
   - [ ] `"ytho"`
   > Slice dimulai dari indeks pertama dan berhenti sebelum indeks kedua: indeks 1, 2, dan 3.
2. Apa yang terjadi pada `s = "cat"; s[0] = "b"`?
   - [ ] `s` menjadi `"bat"`
   - [x] `TypeError`: string tidak bisa diubah
   - [ ] Karakter baru disisipkan
   > String bersifat immutable. Buat string baru: `"b" + s[1:]`.
3. Apa hasil `"a,b,,c".split(",")`?
   - [ ] `['a', 'b', 'c']`
   - [x] `['a', 'b', '', 'c']`
   - [ ] `"abc"`
   > Dengan pemisah, `split` mempertahankan bagian kosong di antara dua pemisah. Tanpa argumen, ia memisah berdasarkan spasi berurutan dan membuang bagian kosong.
4. Panggilan mana yang menggabungkan `["a", "b", "c"]` menjadi `"a-b-c"`?
   - [ ] `["a", "b", "c"].join("-")`
   - [x] `"-".join(["a", "b", "c"])`
   - [ ] `join("-", ["a", "b", "c"])`
   > `join` adalah method dari string pemisah dan menerima list-nya.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap dengan campuran huruf besar dan kecil, dengan satu spasi di antara kata. Cetak nama dengan setiap kata berhuruf kapital di awal pada baris pertama, dan inisialnya dalam huruf besar di baris kedua.

```text
input: budi SANTOSO     output: Budi Santoso
                                BS
```

```python starter
name = input()
# tulis kodemu di sini
```

```python solution
name = input()
words = name.split()
print(" ".join(w.capitalize() for w in words))
print("".join(w[0].upper() for w in words))
```

```tests
in:
budi SANTOSO
out:
Budi Santoso
BS
---
in:
ada lovelace
out:
Ada Lovelace
AL
---
in:
guido van rossum
out:
Guido Van Rossum
GVR
---
in:
X
out:
X
X
```

<!-- explain -->
**Teori.** `split()` memecah teks menjadi kata, `capitalize()` memberi satu huruf besar diikuti huruf kecil, dan `"pemisah".join(isi)` menyatukan kembali potongannya. Indeks `w[0]` mengambil karakter pertama.

**Praktik.** `name.title()` menggoda, tetapi juga mengubah huruf setelah apostrof (`o'neil` → `O'Neil`) dan tidak selalu sesuai harapan; memecah menjadi kata membuatmu tetap memegang kendali. Ekspresi generator di dalam `join` menghindari membuat list sementara secara manual.
<!-- /task -->

<!-- task -->
## Palindrom

Baca satu baris teks lalu cetak `YES` jika terbaca sama dari belakang ketika spasi dan huruf besar/kecil diabaikan, selain itu `NO`.

```text
input: Never odd or even     output: YES
```

```python starter
text = input()
# tulis kodemu di sini
```

```python solution
text = input()
cleaned = text.replace(" ", "").lower()
print("YES" if cleaned == cleaned[::-1] else "NO")
```

```tests
in:
Never odd or even
out:
YES
---
in:
kasur rusak
out:
YES
---
in:
codepedia
out:
NO
---
in:
A
out:
YES
---
in:
ab ba c
out:
NO
```

<!-- explain -->
**Teori.** `[::-1]` adalah slice dengan langkah -1: ia berjalan mundur di string dan membuat salinan terbalik. `lower()` membuat perbandingan mengabaikan huruf besar/kecil.

**Praktik.** Bersihkan teksnya dulu, lalu bandingkan dengan kebalikannya. Lupa menghapus spasi membuat "Never odd or even" gagal: setelah dibalik, spasinya berada di tempat lain ("neve ro ddo reven").
<!-- /task -->
