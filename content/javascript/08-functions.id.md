---
title: Fungsi
level: beginner
minutes: 30
summary: Deklarasi, ekspresi, dan arrow function, parameter dengan nilai bawaan dan rest, nilai kembalian, scope dan hoisting, serta rekursi.
---

## Tiga cara menulis fungsi

**Deklarasi** (`function nama() {}`) di-hoist: kamu bisa memanggilnya sebelum baris tempat ia ditulis. **Ekspresi fungsi** dan **arrow function** adalah nilai yang diberikan ke sebuah nama, dan baru tersedia setelah baris itu. Arrow function ringkas dan biasa dipilih untuk callback.

```javascript run
console.log(area(3, 4));
function area(w, h) {
  return w * h;
}
const perimeter = function (w, h) {
  return 2 * (w + h);
};
const diagonal = (w, h) => Math.hypot(w, h);
const square = (x) => x * x;
console.log(perimeter(3, 4), diagonal(3, 4), square(9));
```
```output
12
14 5 81
```

Arrow function dengan badan berupa ekspresi otomatis mengembalikan ekspresi itu; dengan kurung kurawal kamu butuh `return`. Fungsi tanpa `return` menghasilkan `undefined`.

## Parameter

Argumen yang tidak diberikan bernilai `undefined`, kecuali parameternya punya **nilai bawaan**. Parameter **rest** (`...items`) mengumpulkan sisa argumen menjadi array, dan **destructuring** di daftar parameter mengubah objek pengaturan menjadi nama-nama.

```javascript run
function greet(name = "teman", greeting = "Halo") {
  return `${greeting}, ${name}!`;
}
console.log(greet(), greet("Sari"), greet("Budi", "Hai"));
function sum(...numbers) {
  return numbers.reduce((a, b) => a + b, 0);
}
console.log(sum(), sum(1, 2, 3), sum(...[10, 20]));
function order({ item, qty = 1, express = false }) {
  return `${qty} × ${item}${express ? " (kilat)" : ""}`;
}
console.log(order({ item: "teh" }), order({ item: "beras", qty: 2, express: true }));
```
```output
Halo, teman! Halo, Sari! Hai, Budi!
0 6 30
1 × teh 2 × beras (kilat)
```

## Scope

`let`, `const`, dan parameter hidup di dalam blok `{ }` tempat mereka dideklarasikan. Fungsi di dalam bisa membaca nama di sekitarnya; kode di luar tidak bisa melihat ke dalam. Shadowing (nama di dalam menutupi nama di luar) sah tetapi membingungkan.

```javascript run
const rate = 0.11;
function withTax(price) {
  const tax = price * rate;
  return price + tax;
}
console.log(withTax(10000));
{
  const rate = 0.5;
  console.log("inner rate", rate);
}
console.log("outer rate", rate);
console.log(typeof tax);
```
```output
11100
inner rate 0.5
outer rate 0.11
undefined
```

## Rekursi dan call stack

Setiap panggilan mendapat frame sendiri di call stack dengan parameternya sendiri. Fungsi rekursif memanggil dirinya sendiri pada masalah yang lebih kecil dan butuh kasus dasar.

<!-- diagram: call-stack -->

```javascript run
function factorial(n) {
  if (n <= 1) return 1;
  return n * factorial(n - 1);
}
console.log(factorial(5), factorial(20), factorial(25));
const big = (n) => (n <= 1n ? 1n : n * big(n - 1n));
console.log(big(25n));
```
```output
120 2432902008176640000 1.5511210043330986e+25
15511210043330985984000000n
```

`factorial(25)` melewati batas bilangan bulat yang aman dan kehilangan presisi; versi `bigint` tetap tepat. Mesin membatasi kedalaman stack (beberapa ribu frame di dalam worker seperti ini), sehingga rekursi yang sangat dalam melempar error seperti `RangeError: Maximum call stack size exceeded`; pakai loop untuk urutan yang panjang.

<!-- quiz -->
1. Fungsi mana yang bisa dipanggil sebelum baris tempat ia didefinisikan?
   - [x] `function f() {}`
   - [ ] `const f = () => {}`
   - [ ] `const f = function () {}`
   > Deklarasi fungsi di-hoist; nama `const` tidak bisa dipakai sebelum barisnya.
2. Apa yang dikembalikan `const f = (x) => { x * 2 };` untuk `f(3)`?
   - [ ] 6
   - [x] `undefined`
   - [ ] Error
   > Dengan kurung kurawal kamu wajib menulis `return`. Tanpa kurung kurawal, `(x) => x * 2` mengembalikan 6.
3. Apa isi `args` pada `function f(...args)` yang dipanggil `f(1, 2)`?
   - [ ] `1`
   - [x] `[1, 2]`
   - [ ] `undefined`
   > Parameter rest mengumpulkan argumen menjadi array sungguhan.
4. Mengapa memakai `bigint` untuk `factorial(25)`?
   - [ ] Lebih cepat
   - [x] Hasilnya lebih besar dari 2⁵³ dan angka biasa kehilangan presisi
   - [ ] Rekursi mewajibkannya
   > Angka adalah float 64-bit; di atas `Number.MAX_SAFE_INTEGER` tidak setiap bilangan bulat bisa direpresentasikan.
<!-- /quiz -->
