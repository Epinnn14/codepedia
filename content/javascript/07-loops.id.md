---
title: Perulangan
level: beginner
minutes: 25
summary: for, while, dan do…while, for…of atas nilai, for…in atas kunci, break dan continue, label, dan forEach.
---

## for untuk menghitung

`for` klasik punya tiga bagian: persiapan, kondisi, dan langkah. Deklarasikan penghitung dengan `let` agar setiap putaran punya salinannya sendiri (penting untuk closure, pelajaran 16).

```javascript run
for (let i = 1; i <= 5; i++) {
  console.log(i, "squared is", i * i);
}
for (let i = 10; i > 0; i -= 3) console.log("countdown", i);
```
```output
1 squared is 1
2 squared is 4
3 squared is 9
4 squared is 16
5 squared is 25
countdown 10
countdown 7
countdown 4
countdown 1
```

## for…of dan for…in

`for…of` menelusuri **nilai** dari apa pun yang iterable: array, string, map, set. `for…in` menelusuri **kunci** sebuah objek (sebagai string). Jangan pakai `for…in` pada array: ia memberi indeks sebagai string dan ikut menyertakan properti tambahan.

```javascript run
const fruits = ["mango", "salak", "durian"];
for (const fruit of fruits) console.log(fruit);
for (const [i, fruit] of fruits.entries()) console.log(i, fruit);
for (const ch of "hey") console.log(ch);
const prices = { tea: 4500, bread: 12000 };
for (const key in prices) console.log(key, prices[key]);
for (const [key, value] of Object.entries(prices)) console.log(`${key}=${value}`);
```
```output
mango
salak
durian
0 mango
1 salak
2 durian
h
e
y
tea 4500
bread 12000
tea=4500
bread=12000
```

## while dan do…while

`while` memeriksa sebelum setiap putaran, jadi bisa saja tidak berjalan sama sekali. `do…while` memeriksa sesudahnya, jadi berjalan minimal sekali.

```javascript run
let n = 27;
let steps = 0;
while (n !== 1) {
  n = n % 2 === 0 ? n / 2 : 3 * n + 1;
  steps++;
}
console.log("Collatz steps for 27:", steps);
let tries = 0;
do {
  tries++;
} while (tries < 0);
console.log("do…while ran", tries, "time");
```
```output
Collatz steps for 27: 111
do…while ran 1 time
```

## break, continue, dan label

`break` keluar dari loop, `continue` melompat ke putaran berikutnya. Untuk keluar dari loop luar dari dalam loop dalam, beri label pada loop luar.

```javascript run
for (let i = 1; i <= 10; i++) {
  if (i % 2 === 0) continue;
  if (i > 7) break;
  console.log("odd", i);
}
const grid = [[1, 2], [3, 42], [5, 6]];
search: for (const [r, row] of grid.entries()) {
  for (const [c, value] of row.entries()) {
    if (value === 42) {
      console.log("found 42 at", r, c);
      break search;
    }
  }
}
```
```output
odd 1
odd 3
odd 5
odd 7
found 42 at 1 1
```

## forEach

Array juga punya `forEach(callback)`. Enak dibaca untuk efek samping, tetapi kamu tidak bisa `break` darinya dan ia mengabaikan `await`; utamakan `for…of` jika butuh salah satunya.

```javascript run
["a", "b", "c"].forEach((letter, i) => console.log(i, letter));
let total = 0;
[5, 10, 15].forEach((x) => (total += x));
console.log("total", total);
```
```output
0 a
1 b
2 c
total 30
```

<!-- quiz -->
1. Loop mana yang memberi nilai-nilai sebuah array?
   - [ ] `for…in`
   - [x] `for…of`
   - [ ] Keduanya sama
   > `for…of` memberi nilai; `for…in` memberi kunci sebagai string.
2. Berapa kali `do { } while (false)` menjalankan isinya?
   - [ ] 0
   - [x] 1
   - [ ] Selamanya
   > Kondisinya diperiksa setelah putaran pertama.
3. Bagaimana keluar dari loop luar dari dalam loop dalam?
   - [ ] `break` dua kali
   - [x] Beri label loop luar lalu pakai `break label`
   - [ ] Tidak mungkin
   > `break` berlabel keluar dari loop yang dinamai. Sering kali fungsi dengan `return` malah lebih mudah dibaca.
4. Mengapa `for (let i ...)` lebih disukai daripada `for (var i ...)`?
   - [ ] `let` lebih cepat
   - [x] `let` membuat ikatan baru di setiap putaran, sehingga closure menangkap nilai yang benar
   - [ ] `var` tidak boleh dipakai di loop
   > Dengan `var`, callback yang dibuat di dalam loop semuanya melihat nilai akhir `i`.
<!-- /quiz -->
