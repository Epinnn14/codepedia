---
title: Pengujian
level: advanced
minutes: 35
summary: console.assert dan runner tes kecil, memilih kasus uji, node:test dan Vitest, menguji kode async, dan mengganti dependensi dengan tiruan.
---

## Mengapa menguji

Tes menjalankan kodemu dengan input yang diketahui lalu memeriksa hasilnya. Tes menangkap kesalahan saat kamu membuatnya, membuatmu aman mengubah kode, dan mendokumentasikan maksud sebuah fungsi.

## console.assert dan runner kecil

`console.assert(kondisi, pesan)` hanya melapor ketika kondisinya salah, lalu tetap berjalan. Runner kecil yang mengumpulkan tes bernama lalu menghitung hasilnya adalah ide di balik setiap framework tes.

```javascript run
function discount(price, percent) {
  if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
  return Math.trunc(price * (100 - percent) / 100);
}
console.assert(discount(200000, 25) === 150000, "typical case");
console.assert(discount(999, 50) === 500, "rounds half up");
const tests = [];
const test = (name, fn) => tests.push({ name, fn });
const expectEqual = (actual, expected) => {
  if (actual !== expected) throw new Error(`expected ${expected}, got ${actual}`);
};
test("typical", () => expectEqual(discount(200000, 25), 150000));
test("no discount", () => expectEqual(discount(200000, 0), 200000));
test("rounds half up", () => expectEqual(discount(999, 50), 500));
test("rejects 120%", () => {
  try {
    discount(100, 120);
  } catch (err) {
    if (err instanceof RangeError) return;
  }
  throw new Error("expected RangeError");
});
let failed = 0;
for (const t of tests) {
  try {
    t.fn();
    console.log("PASS", t.name);
  } catch (err) {
    failed++;
    console.log("FAIL", t.name, "-", err.message);
  }
}
console.log(`${tests.length - failed} passed, ${failed} failed`);
```
```output
PASS typical
PASS no discount
FAIL rounds half up - expected 500, got 499
PASS rejects 120%
3 passed, 1 failed
Assertion failed: rounds half up
```

Tes yang gagal menemukan bug sungguhan: `Math.trunc` memotong `499.5` menjadi 499. Membulatkan setengah ke atas dengan aritmetika bilangan bulat memperbaikinya.

```javascript run
function discount(price, percent) {
  if (percent < 0 || percent > 100) throw new RangeError("percent must be 0 to 100");
  return Math.floor((price * (100 - percent) + 50) / 100);
}
console.log(discount(999, 50), discount(200000, 25), discount(1, 50), discount(1, 51));
```
```output
500 150000 1 0
```

Mengapa bukan `Math.round`? Ia membulatkan nilai setengah **ke atas** menuju +∞ (`Math.round(-2.5)` adalah −2), yang berbeda dari bahasa lain; tuliskan aturannya secara eksplisit lalu uji.

## Memilih kasus uji

Uji kasus yang umum, lalu tepiannya: nol, input kosong, satu item, nilai terbesar dan terkecil, nilai yang perlu dibulatkan, dan input tidak valid yang seharusnya melempar error.

## Framework tes sungguhan

Node.js punya runner bawaan, `node:test`, dengan `assert`; proyek yang dibangun dengan Vite biasanya memakai **Vitest**, dan banyak proyek lama memakai **Jest**. Semuanya menemukan file bernama `*.test.js`, menjalankan setiap tes secara terpisah, dan mencetak kedua nilai ketika sebuah assertion gagal.

```javascript
// shop.test.js, run with: node --test
import { test } from "node:test";
import assert from "node:assert/strict";
import { discount } from "./shop.js";

test("typical case", () => {
  assert.equal(discount(200000, 25), 150000);
});

test("rejects an invalid percent", () => {
  assert.throws(() => discount(100, 120), RangeError);
});

for (const [price, percent, expected] of [[999, 50, 500], [1, 50, 1], [0, 30, 0]]) {
  test(`discount(${price}, ${percent}) is ${expected}`, () => {
    assert.equal(discount(price, percent), expected);
  });
}
```

```text
$ node --test
✔ typical case (0.4ms)
✔ rejects an invalid percent (0.2ms)
✔ discount(999, 50) is 500 (0.1ms)
✔ discount(1, 50) is 1 (0.1ms)
✔ discount(0, 30) is 0 (0.1ms)
ℹ tests 5
ℹ pass 5
ℹ fail 0
```

## Menguji kode async dan mengganti dependensi

Fungsi tes boleh `async`: runner menunggu promise-nya. Kode yang berbicara dengan jaringan, membaca jam, atau memakai keacakan paling mudah diuji ketika hal-hal itu **dioper masuk**, sehingga tes bisa memberikan tiruannya.

```javascript run
async function priceInRupiah(dollars, getRate) {
  const rate = await getRate("USD", "IDR");
  return `Rp ${Math.round(dollars * rate).toLocaleString("en-US")}`;
}
function greeting(now = new Date()) {
  const h = now.getHours();
  return h >= 5 && h < 12 ? "Selamat pagi" : h < 18 && h >= 12 ? "Selamat siang" : "Selamat malam";
}
const calls = [];
const fakeRate = async (from, to) => {
  calls.push([from, to]);
  return 16250;
};
console.log(await priceInRupiah(10, fakeRate), calls);
for (const hour of [4, 5, 11, 12, 17, 18]) {
  console.log(hour, greeting(new Date(2026, 0, 1, hour)));
}
```
```output
Rp 162,500 [ [ 'USD', 'IDR' ] ]
4 Selamat malam
5 Selamat pagi
11 Selamat pagi
12 Selamat siang
17 Selamat siang
18 Selamat malam
```

Framework juga menyediakan mock (`vi.fn()`, `mock.fn()`) dan timer palsu. Mock hanya batas-batas yang tidak bisa kamu kendalikan; jika sebuah tes me-mock semuanya, tes itu tidak lagi menguji kodemu.

Kebiasaan yang layak dijaga: sebelum memperbaiki bug, tulis tes yang gagal karena bug itu; perbaiki kode sampai lolos; simpan tesnya agar bug itu tidak kembali.

<!-- quiz -->
1. Apa yang dilakukan `console.assert(false, "msg")`?
   - [ ] Menghentikan program
   - [x] Melaporkan pesannya lalu lanjut
   - [ ] Tidak ada
   > Berbeda dengan `assert` di Node.js, `console.assert` tidak pernah melempar error.
2. Berapa `Math.round(-2.5)`?
   - [ ] -3
   - [x] -2
   - [ ] -2.5
   > Nilai setengah dibulatkan menuju +∞ di JavaScript, itulah sebabnya aturan pembulatan layak diuji.
3. Modul bawaan Node.js mana yang menjalankan tes?
   - [x] `node:test`
   - [ ] `node:jest`
   - [ ] `node:spec`
   > Jalankan dengan `node --test`; pasangkan dengan `node:assert/strict`.
4. Mengapa `greeting(now = new Date())` menerima waktu sebagai parameter?
   - [ ] Agar lebih cepat
   - [x] Agar tes bisa memberi waktu apa pun dan mendapat hasil yang bisa diulang
   - [ ] Tanggal tidak bisa dibuat di dalam fungsi
   > Mengoper dependensi (di sini jam) membuat kode bisa diuji.
<!-- /quiz -->
