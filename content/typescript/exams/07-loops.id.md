---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Berapa kali `for (let i = 10; i > 0; i -= 3)` berjalan?
   - [ ] 3
   - [x] 4
   - [ ] 10
   > i bernilai 10, 7, 4, 1.
2. Apa yang dilakukan `continue`?
   - [ ] Keluar dari loop
   - [x] Melompat ke putaran berikutnya
   - [ ] Memulai ulang loop dari awal
   > `break` keluar dari loop.
3. Apa yang kamu dapat dari `for (const [i, x] of arr.entries())`?
   - [x] Indeks dan elemen
   - [ ] Kunci dan nilai objek
   - [ ] Dua elemen sekaligus
   > `entries()` menghasilkan pasangan `[indeks, nilai]`.
<!-- /quiz -->

<!-- task -->
## FizzBuzz dalam rentang

Input berisi dua bilangan bulat `dari sampai`. Untuk setiap angka dalam rentang itu (inklusif, menghitung naik), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jika `dari` lebih besar dari `sampai`, jangan cetak apa pun.

```typescript starter
const [from, to] = (prompt() ?? "").split(" ").map(Number);
// tulis kodemu di sini
```

```typescript solution
const [from, to] = (prompt() ?? "").split(" ").map(Number);
for (let n = from; n <= to; n++) {
  if (n % 15 === 0) console.log("FizzBuzz");
  else if (n % 3 === 0) console.log("Fizz");
  else if (n % 5 === 0) console.log("Buzz");
  else console.log(n);
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Teori.** Loop `for` menghitung yang kondisinya salah sejak awal berjalan nol kali, sehingga `dari > sampai` tertangani tanpa `if` tambahan.

**Praktik.** Uji 15 sebelum 3 dan 5, karena kelipatan 15 juga kelipatan keduanya. Angka negatif dan 0 juga berjalan: `0 % 15` bernilai `0`.
<!-- /task -->

<!-- task -->
## Kata pertama yang berulang

Baca kata-kata yang dipisah spasi di semua baris. Cetak kata pertama (tanpa membedakan huruf besar kecil, dicetak huruf kecil) yang muncul untuk kedua kalinya, bersama posisi (mulai 1) dari kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada kata yang berulang, cetak `no repeats`.

```typescript starter
const seen = new Set<string>();
let position = 0;
let answer: string | null = null;
let line: string | null;
// tulis kodemu di sini
console.log(answer ?? "no repeats");
```

```typescript solution
const seen = new Set<string>();
let position = 0;
let answer: string | null = null;
let line: string | null;
reading: while ((line = prompt()) !== null) {
  for (const raw of line.split(" ")) {
    if (raw === "") continue;
    position++;
    const word = raw.toLowerCase();
    if (seen.has(word)) {
      answer = `${word} at ${position}`;
      break reading;
    }
    seen.add(word);
  }
}
console.log(answer ?? "no repeats");
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Teori.** Label pada `while` luar memungkinkan `break reading` keluar dari kedua loop sekaligus. `Set` menjawab "sudah pernah terlihat?" dalam waktu konstan.

**Praktik.** Hitung posisi lintas baris, lewati string kosong dari spasi berulang, dan bandingkan dalam huruf kecil. Berhenti di pengulangan pertama menghindari membaca sisa input.
<!-- /task -->
