---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Apa yang dilakukan `Number("abc")`?
   - [ ] Melempar `TypeError`
   - [x] Mengembalikan `NaN`
   - [ ] Mengembalikan 0
   > Konversi dan aritmetika tidak melempar error di JavaScript; periksa dengan `Number.isNaN`.
2. Error apa yang dilempar `JSON.parse("{bad}")`?
   - [x] `SyntaxError`
   - [ ] `TypeError`
   - [ ] `RangeError`
   > Teks JSON yang tidak valid adalah masalah sintaks.
3. Apa yang sebaiknya dilakukan blok `catch` terhadap error yang tidak dipahaminya?
   - [ ] Mengabaikannya
   - [x] Melemparnya ulang
   - [ ] Mencetak "ok"
   > Menelan error yang tidak dikenal menyembunyikan bug sungguhan.
4. Apa yang disimpan opsi `cause` pada `new Error(msg, { cause })`?
   - [ ] Nomor baris
   - [x] Error asli yang menyebabkan error ini
   - [ ] Jumlah percobaan ulang
   > Ini merangkai error sehingga tidak ada informasi yang hilang.
<!-- /quiz -->

<!-- task -->
## Membaca angka dengan aman

Baca baris sampai input habis. Setiap baris seharusnya berisi bilangan bulat (boleh ada spasi di sekitarnya). Cetak jumlah angka yang valid, lalu banyaknya baris tidak valid (termasuk baris kosong). Tulis `parseWhole(text)` yang **melempar** `RangeError` untuk teks tidak valid lalu tangkap di dalam loop.

```javascript starter
function parseWhole(text) {
  // tulis kodemu di sini
  return Number(text);
}

let total = 0;
let bad = 0;
let line;
while ((line = prompt()) !== null) {
  total += parseWhole(line);
}
console.log(total);
console.log(bad);
```

```javascript solution
function parseWhole(text) {
  const trimmed = text.trim();
  const n = Number(trimmed);
  if (trimmed === "" || !Number.isInteger(n)) throw new RangeError(`not a whole number: "${text}"`);
  return n;
}

let total = 0;
let bad = 0;
let line;
while ((line = prompt()) !== null) {
  try {
    total += parseWhole(line);
  } catch (err) {
    if (!(err instanceof RangeError)) throw err;
    bad++;
  }
}
console.log(total);
console.log(bad);
```

```tests
in:
10
20
abc
-5
out:
25
1
---
in:
x
y
out:
0
2
---
in:
7

3.5
 8 
out:
15
2
---
in:
100
out:
100
0
```

<!-- explain -->
**Teori.** Karena `Number("")` bernilai 0 dan `Number("abc")` bernilai `NaN`, JavaScript tidak pernah mengeluh sendiri; kamulah yang menentukan apa yang tidak valid lalu `throw`. `Number.isInteger` menolak `NaN`, `Infinity`, dan pecahan dalam satu pemeriksaan.

**Praktik.** Uji string kosong secara eksplisit, karena ia berubah menjadi 0. Tangkap hanya `RangeError` dan lempar ulang yang lain, agar salah ketik di kodemu tidak dihitung sebagai input yang salah.
<!-- /task -->

<!-- task -->
## Kalkulator aman

Setiap baris berisi `a op b` dengan bilangan bulat dan `op` salah satu dari `+ - * /`. Cetak setiap hasil (untuk `/` hasilnya dengan dua desimal). Cetak `error: division by zero`, `error: bad number`, atau `error: unknown operator` alih-alih crash. Lempar error buatan sendiri dari `calc` lalu tangkap di dalam loop.

```javascript starter
class CalcError extends Error {}

function calc(x, op, y) {
  // tulis kodemu di sini
  return "";
}

let line;
while ((line = prompt()) !== null) {
  const [x, op, y] = line.split(" ");
  console.log(calc(x, op, y));
}
```

```javascript solution
class CalcError extends Error {}

function calc(x, op, y) {
  const a = Number(x);
  const b = Number(y);
  if (!Number.isInteger(a) || !Number.isInteger(b)) throw new CalcError("bad number");
  switch (op) {
    case "+": return String(a + b);
    case "-": return String(a - b);
    case "*": return String(a * b);
    case "/":
      if (b === 0) throw new CalcError("division by zero");
      return (a / b).toFixed(2);
    default:
      throw new CalcError("unknown operator");
  }
}

let line;
while ((line = prompt()) !== null) {
  const [x, op, y] = line.split(" ");
  try {
    console.log(calc(x, op, y));
  } catch (err) {
    if (!(err instanceof CalcError)) throw err;
    console.log(`error: ${err.message}`);
  }
}
```

```tests
in:
6 * 7
7 / 2
out:
42
3.50
---
in:
1 / 0
out:
error: division by zero
---
in:
two + 2
5 % 2
9 - 12
out:
error: bad number
error: unknown operator
-3
---
in:
10 / 4
0 - 0
out:
2.50
0
```

<!-- explain -->
**Teori.** `1 / 0` bernilai `Infinity` dan `Number("two")` bernilai `NaN`, jadi kamu harus mendeteksi kedua kasus dan melempar error sendiri. Class `CalcError` buatan sendiri membuat loop bisa menangkap tepat masalah yang dilaporkan `calc`.

**Praktik.** Validasi angka sebelum operator, sesuai urutan pesan yang diharapkan. Di dalam `switch`, `return` mengakhiri setiap case, jadi tidak perlu `break`.
<!-- /task -->
