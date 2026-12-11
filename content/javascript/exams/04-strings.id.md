---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Apa hasil `"script".slice(-3)`?
   - [ ] `"scr"`
   - [x] `"ipt"`
   - [ ] `"t"`
   > Posisi negatif dihitung dari belakang.
2. Setelah `let s = "a"; s.toUpperCase();`, apa isi `s`?
   - [ ] `"A"`
   - [x] `"a"`
   - [ ] `undefined`
   > String bersifat immutable; simpan hasilnya: `s = s.toUpperCase()`.
3. Apa hasil `"a,b,,c".split(",")`?
   - [ ] `['a', 'b', 'c']`
   - [x] `['a', 'b', '', 'c']`
   - [ ] `"abc"`
   > Bagian kosong di antara pemisah tetap disimpan.
4. Bagaimana membalik sebuah string?
   - [ ] `s.reverse()`
   - [x] `[...s].reverse().join("")`
   - [ ] `s.slice(-1)`
   > String tidak punya `reverse`; sebar menjadi array, balik, lalu gabungkan.
<!-- /quiz -->

<!-- task -->
## Inisial dan huruf kapital

Baca nama lengkap dengan campuran huruf besar dan kecil, satu spasi di antara kata. Cetak nama dengan setiap kata berhuruf kapital di awal, lalu inisialnya dalam huruf besar.

```text
input: budi SANTOSO     output: Budi Santoso
                                BS
```

```javascript starter
const name = prompt();
// tulis kodemu di sini
```

```javascript solution
const words = prompt().split(" ");
console.log(words.map((w) => w[0].toUpperCase() + w.slice(1).toLowerCase()).join(" "));
console.log(words.map((w) => w[0].toUpperCase()).join(""));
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
**Teori.** `split(" ")` memberi kata-katanya; `w[0]` adalah karakter pertama dan `w.slice(1)` sisanya; `map` mengubah setiap kata dan `join` menyatukannya kembali.

**Praktik.** Ubah sisanya ke huruf kecil (`slice(1).toLowerCase()`), jika tidak `SANTOSO` tetap berteriak. Merangkai `map` dan `join` menghindari loop manual dan variabel penampung.
<!-- /task -->

<!-- task -->
## Palindrom

Baca satu baris lalu cetak `YES` jika terbaca sama dari belakang ketika spasi dan huruf besar/kecil diabaikan, selain itu `NO`.

```javascript starter
const text = prompt();
// tulis kodemu di sini
```

```javascript solution
const cleaned = prompt().replaceAll(" ", "").toLowerCase();
const reversed = [...cleaned].reverse().join("");
console.log(cleaned === reversed ? "YES" : "NO");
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
**Teori.** String tidak punya method `reverse`, tetapi array punya: sebar string menjadi karakter, balik, lalu `join("")`. `toLowerCase` membuat perbandingan mengabaikan huruf besar/kecil.

**Praktik.** Hapus spasi sebelum membandingkan: setelah dibalik, "Never odd or even" menaruh spasinya di tempat lain ("neve ro ddo reven"). `replaceAll(" ", "")` (atau `split(" ").join("")`) melakukannya.
<!-- /task -->
