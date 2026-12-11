---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Apa yang ditampilkan `print("a", "b")`?
   - [ ] `ab`
   - [x] `a b`
   - [ ] `a, b`
   > `print` menaruh satu spasi di antara argumennya secara bawaan (`sep=" "`) dan diakhiri baris baru.
2. Baris mana yang merupakan komentar di Python?
   - [ ] `// catatan`
   - [x] `# catatan`
   - [ ] `<!-- catatan -->`
   > Komentar Python diawali `#` dan berlaku sampai akhir baris. `//` di Python adalah pembagian bulat.
3. Python membaca programmu lalu menjalankannya pernyataan demi pernyataan. Apa nama program yang melakukan ini?
   - [x] Interpreter
   - [ ] Linker
   - [ ] Browser
   > CPython adalah interpreter: ia mengubah kodemu menjadi bytecode lalu langsung menjalankannya, tanpa langkah build terpisah.
4. Apa yang diubah oleh `print("x", end="")`?
   - [ ] Tidak ada yang dicetak
   - [x] Tidak ada baris baru setelah `x`
   - [ ] `x` dicetak dua kali
   > `end` adalah yang ditulis `print` setelah argumen terakhir; bawaannya `"\n"`.
<!-- /quiz -->

<!-- task -->
## Salam

Baca sebuah nama (satu baris) lalu cetak dua baris:

```text
Hello, <nama>!
Welcome to codepedia.
```

Contoh: untuk input `Sari` outputnya `Hello, Sari!` lalu `Welcome to codepedia.`

```python starter
name = input()
# tulis kodemu di sini
```

```python solution
name = input()
print(f"Hello, {name}!")
print("Welcome to codepedia.")
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to codepedia.
---
in:
Budi
out:
Hello, Budi!
Welcome to codepedia.
---
in:
Ada Lovelace
out:
Hello, Ada Lovelace!
Welcome to codepedia.
```

<!-- explain -->
**Teori.** `input()` mengembalikan satu baris teks tanpa karakter baris barunya. f-string (`f"...{name}..."`) menyisipkan nilai ke dalam teks, dan setiap panggilan `print` menulis satu baris.

**Praktik.** Kesalahan umum adalah `print("Hello,", name, "!")`: koma menambah spasi, sehingga outputnya menjadi `Hello, Sari !`. Susun teks persisnya dengan f-string, atau dengan `+` (`"Hello, " + name + "!"`). Jangan mencetak teks pertanyaan seperti `input("Nama: ")` dalam ujian: teks itu ikut menjadi output dan tesnya gagal.
<!-- /task -->

<!-- task -->
## Kata berbingkai

Baca satu kata lalu cetak di dalam bingkai `*`, dengan satu spasi di kiri dan kanan:

```text
********
* code *
********
```

Baris atas dan bawah sama panjang dengan baris tengah.

```python starter
word = input()
# tulis kodemu di sini
```

```python solution
word = input()
middle = f"* {word} *"
print("*" * len(middle))
print(middle)
print("*" * len(middle))
```

```tests
in:
code
out:
********
* code *
********
---
in:
a
out:
*****
* a *
*****
---
in:
Python
out:
**********
* Python *
**********
```

<!-- explain -->
**Teori.** String dikali angka akan diulang: `"*" * 5` menjadi `*****`. `len(teks)` menghitung jumlah karakter.

**Praktik.** Susun baris tengah dulu lalu ukur panjangnya; bingkainya `len(middle)` bintang. Menghitung sendiri (`len(word) + 4`) juga bisa, tetapi mengukur baris yang benar-benar dicetak tidak akan meleset kalau nanti jarak spasinya kamu ubah.
<!-- /task -->
