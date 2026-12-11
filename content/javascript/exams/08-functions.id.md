---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dikembalikan fungsi tanpa `return`?
   - [ ] `null`
   - [x] `undefined`
   - [ ] `0`
   > Hasil memanggilnya adalah `undefined`.
2. Apa yang dikembalikan `x => { value: x }`?
   - [ ] Objek `{ value: x }`
   - [x] `undefined`: kurung kurawalnya adalah blok dengan label
   - [ ] Error
   > Bungkus objek literal dengan kurung: `x => ({ value: x })`.
3. Pada `function f(a, b = a * 2)`, berapa `b` untuk `f(3)`?
   - [ ] `undefined`
   - [x] 6
   - [ ] 2
   > Nilai bawaan dihitung saat dipanggil dan boleh memakai parameter sebelumnya.
4. Apa yang dibutuhkan setiap fungsi rekursif?
   - [x] Kasus dasar
   - [ ] Loop
   - [ ] `async`
   > Tanpanya, stack meluap dengan `RangeError`.
<!-- /quiz -->

<!-- task -->
## Bilangan prima sampai n

Tulis `isPrime(n)` yang mengembalikan `true` untuk bilangan prima. Baca `n` lalu cetak semua bilangan prima dari 2 sampai `n` dalam satu baris, dipisah spasi (baris kosong jika tidak ada).

```javascript starter
function isPrime(n) {
  // tulis kodemu di sini
  return false;
}

const n = Number(prompt());
const primes = [];
for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
console.log(primes.join(" "));
```

```javascript solution
function isPrime(n) {
  if (n < 2) return false;
  for (let d = 2; d * d <= n; d++) {
    if (n % d === 0) return false;
  }
  return true;
}

const n = Number(prompt());
const primes = [];
for (let k = 2; k <= n; k++) if (isPrime(k)) primes.push(k);
console.log(primes.join(" "));
```

```tests
in:
10
out:
2 3 5 7
---
in:
2
out:
2
---
in:
1
out:

---
in:
30
out:
2 3 5 7 11 13 17 19 23 29
---
in:
97
out:
2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 79 83 89 97
```

<!-- explain -->
**Teori.** Fungsi memberi satu tugas sebuah nama serta input dan output yang jelas. `return` langsung mengakhiri fungsi, sehingga keluar lebih awal terasa wajar.

**Praktik.** Mencoba pembagi sampai akar kuadrat (`d * d <= n`) sudah cukup. Tangani `n < 2` lebih dulu. `primes.join(" ")` mencetak baris kosong ketika array-nya kosong, sesuai dengan tes.
<!-- /task -->

<!-- task -->
## Faktor persekutuan terbesar

Tulis `gcd(a, b)` yang **rekursif** dengan aturan Euclid: `gcd(a, 0) = a`, selain itu `gcd(b, a % b)`. Baca dua bilangan bulat tidak negatif dalam satu baris lalu cetak FPB-nya.

```javascript starter
function gcd(a, b) {
  // tulis kodemu di sini
  return a;
}

const [a, b] = prompt().split(" ").map(Number);
console.log(gcd(a, b));
```

```javascript solution
function gcd(a, b) {
  if (b === 0) return a;
  return gcd(b, a % b);
}

const [a, b] = prompt().split(" ").map(Number);
console.log(gcd(a, b));
```

```tests
in:
48 18
out:
6
---
in:
17 5
out:
1
---
in:
0 9
out:
9
---
in:
100 0
out:
100
---
in:
1071 462
out:
21
```

<!-- explain -->
**Teori.** Setiap panggilan rekursif mendapat frame sendiri dengan `a` dan `b` miliknya; `a % b` mengecilkan angkanya dengan cepat, sehingga hanya butuh sedikit panggilan.

**Praktik.** Letakkan kasus dasar di awal dan `return` hasil rekursifnya; lupa `return` membuat fungsi menghasilkan `undefined`.
<!-- /task -->
