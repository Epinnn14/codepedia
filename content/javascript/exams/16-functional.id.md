---
title: Ujian: Alat fungsional
---

<!-- quiz -->
1. Apa hasil `[1, 2, 3, 4].filter((x) => x % 2).map((x) => x * 10)`?
   - [ ] `[20, 40]`
   - [x] `[10, 30]`
   - [ ] `[10, 20, 30, 40]`
   > `x % 2` bernilai 1 (truthy) untuk bilangan ganjil, yang disimpan lalu dikalikan.
2. Apa yang ditangkap sebuah closure?
   - [ ] Salinan nilai
   - [x] Variabel itu sendiri
   - [ ] Hanya konstanta
   > Itulah sebabnya closure melihat perubahan berikutnya pada `let` yang ditangkapnya.
3. Apa yang dideklarasikan `function*`?
   - [ ] Fungsi async
   - [x] Generator
   - [ ] Pointer
   > Generator menghasilkan nilai secara malas.
4. Mengapa memberi nilai awal ke `reduce`?
   - [ ] Hanya hiasan
   - [x] Tanpanya, array kosong melempar `TypeError`
   - [ ] Membuat `reduce` malas
   > `[].reduce((a, b) => a + b)` melempar error; dengan `, 0` hasilnya 0.
<!-- /quiz -->

<!-- task -->
## Mengurutkan orang

Setiap baris berisi `nama umur`. Cetak orang-orangnya diurutkan menurut umur dari tertua ke termuda (A sampai Z jika seri) sebagai `nama (umur)`, lalu nama semua yang di bawah 18 tahun sesuai urutan input, dipisah `, ` (atau `-` jika tidak ada). Pakai `toSorted`, `filter`, dan `map`.

```javascript starter
const people = [];
let line;
while ((line = prompt()) !== null) {
  const [name, age] = line.split(" ");
  people.push({ name, age: Number(age) });
}
// tulis kodemu di sini
```

```javascript solution
const people = [];
let line;
while ((line = prompt()) !== null) {
  const [name, age] = line.split(" ");
  people.push({ name, age: Number(age) });
}
for (const p of people.toSorted((a, b) => b.age - a.age || a.name.localeCompare(b.name))) {
  console.log(`${p.name} (${p.age})`);
}
const young = people.filter((p) => p.age < 18).map((p) => p.name);
console.log(young.join(", ") || "-");
```

```tests
in:
Rina 17
Andi 30
Budi 30
Cici 9
out:
Andi (30)
Budi (30)
Rina (17)
Cici (9)
Rina, Cici
---
in:
Sam 40
out:
Sam (40)
-
---
in:
b 1
a 1
out:
a (1)
b (1)
b, a
```

<!-- explain -->
**Teori.** Fungsi pembanding bisa menggabungkan beberapa kunci: `b.age - a.age` mengurutkan umur menurun, dan `|| a.name.localeCompare(b.name)` memecah nilai seri menurut nama. `filter` lalu `map` terbaca sebagai "siapa, lalu apa".

**Praktik.** `toSorted` membiarkan `people` dalam urutan input, sehingga daftar di bawah 18 tahun tetap pada urutan aslinya tanpa usaha tambahan. `join` pada array kosong menghasilkan `""`, yang diubah `||` menjadi `-`.
<!-- /task -->

<!-- task -->
## Generator Fibonacci

Tulis generator `fib()` yang menghasilkan 0, 1, 1, 2, 3, 5, … tanpa akhir, dan generator `take(it, n)` yang menghasilkan `n` nilai pertama. Baca `n`, cetak `n` bilangan Fibonacci pertama dalam satu baris, lalu jumlah bilangan genap di antaranya.

```javascript starter
function* fib() {
  // tulis kodemu di sini
}
function* take(it, n) {
}

const n = Number(prompt());
const first = [...take(fib(), n)];
console.log(first.join(" "));
console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
```

```javascript solution
function* fib() {
  let [a, b] = [0, 1];
  while (true) {
    yield a;
    [a, b] = [b, a + b];
  }
}
function* take(it, n) {
  if (n <= 0) return;
  for (const x of it) {
    yield x;
    if (--n === 0) return;
  }
}

const n = Number(prompt());
const first = [...take(fib(), n)];
console.log(first.join(" "));
console.log(first.filter((x) => x % 2 === 0).reduce((a, b) => a + b, 0));
```

```tests
in:
7
out:
0 1 1 2 3 5 8
10
---
in:
1
out:
0
0
---
in:
12
out:
0 1 1 2 3 5 8 13 21 34 55 89
44
---
in:
0
out:

0
```

<!-- explain -->
**Teori.** Generator berhenti sejenak di setiap `yield`; generator tak terbatas aman karena nilainya hanya dihitung saat diminta. `take` berhenti meminta setelah `n` nilai, dan keluar dari `take` juga menutup generator di dalamnya.

**Praktik.** Perbarui kedua angka sekaligus dengan destructuring (`[a, b] = [b, a + b]`); dua penugasan terpisah akan memakai `a` yang baru. Tangani `n = 0` sebelum loop, atau `take` akan menghasilkan satu nilai.
<!-- /task -->
