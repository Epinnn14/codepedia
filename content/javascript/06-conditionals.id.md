---
title: Percabangan
level: beginner
minutes: 20
summary: if dan else, nilai truthy dan falsy, switch beserta fall-through-nya, operator ternary, dan mengganti rangkaian panjang dengan objek pencarian.
---

## if, else if, else

Kondisi ditulis di dalam kurung, blok di dalam kurung kurawal. Hanya cabang pertama yang benar yang dijalankan.

```javascript run stdin="72\n"
const score = Number(prompt());
let grade;
if (score >= 85) {
  grade = "A";
} else if (score >= 70) {
  grade = "B";
} else if (score >= 55) {
  grade = "C";
} else {
  grade = "D";
}
console.log(score, grade);
```
```output
72 B
```

## Truthy dan falsy

`if` menerima nilai apa pun. Tepatnya nilai-nilai ini bersifat **falsy**: `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, dan `NaN`. Semua yang lain truthy, termasuk `"0"`, `"false"`, `[]`, dan `{}`.

```javascript run
const samples = [["0", 0], ['""', ""], ['"0"', "0"], ["[]", []], ["null", null], ['"text"', "text"], ["NaN", NaN], ["{}", {}]];
for (const [label, value] of samples) {
  console.log(label.padEnd(7), value ? "truthy" : "falsy");
}
const cart = [];
if (cart.length === 0) console.log("cart is empty");
if (!cart) console.log("never printed: an empty array is truthy");
```
```output
0       falsy
""      falsy
"0"     truthy
[]      truthy
null    falsy
"text"  truthy
NaN     falsy
{}      truthy
cart is empty
```

Periksa maksudmu: array kosong bersifat truthy, jadi uji `cart.length === 0`, bukan `!cart`.

## switch

`switch` membandingkan satu nilai dengan beberapa case memakai `===`. Setiap case butuh `break`, jika tidak eksekusi **jatuh** ke case berikutnya (fall-through). Kadang berguna untuk mengelompokkan case, dan menjadi bug klasik ketika lupa.

```javascript run
function dayType(day) {
  switch (day) {
    case "sat":
    case "sun":
      return "weekend";
    case "fri":
      console.log("  (almost there)");
    // falls through
    default:
      return "weekday";
  }
}
for (const d of ["sun", "fri", "mon"]) console.log(d, dayType(d));
```
```output
sun weekend
  (almost there)
fri weekday
mon weekday
```

Di dalam fungsi, `return` juga keluar dari `switch`, jadi tidak perlu `break` di sana.

## Ternary dan objek pencarian

`kondisi ? a : b` memilih di antara dua nilai di dalam sebuah ekspresi. Ketika kamu memetakan banyak nilai tetap ke hasil, objek lebih ringkas dan lebih mudah ditambah daripada `if` atau `switch` yang panjang.

```javascript run
const stock = 3;
console.log(stock > 0 ? `${stock} left` : "sold out");
const shipping = { jakarta: 10000, bandung: 15000, medan: 25000 };
for (const city of ["bandung", "papua"]) {
  const cost = shipping[city] ?? 50000;
  console.log(city, cost);
}
```
```output
3 left
bandung 15000
papua 50000
```

<!-- quiz -->
1. Nilai mana yang truthy?
   - [ ] `0`
   - [ ] `""`
   - [x] `[]`
   > Setiap objek, termasuk array kosong, bersifat truthy.
2. Apa yang terjadi pada case `switch` tanpa `break` atau `return`?
   - [ ] Tidak ada lagi yang berjalan
   - [x] Eksekusi berlanjut ke case berikutnya
   - [ ] Error sintaks
   > Fall-through ini sengaja dipakai untuk mengelompokkan case, atau menimbulkan bug jika tidak sengaja.
3. Bagaimana `switch` membandingkan nilai?
   - [ ] Dengan `==`
   - [x] Dengan `===`
   - [ ] Dengan mengubah keduanya menjadi string
   > `switch (x)` dengan `case "1":` tidak cocok dengan angka 1.
4. Apa yang dilakukan `shipping[city] ?? 50000` untuk kota yang tidak ada di objek?
   - [ ] Melempar error
   - [x] Memberi 50000, karena hasil pencariannya `undefined`
   - [ ] Menambahkan kota ke objek
   > Properti yang tidak ada bernilai `undefined`, yang diganti `??` dengan nilai bawaan.
<!-- /quiz -->
