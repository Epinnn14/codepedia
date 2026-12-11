---
title: Ujian: Modul dan pustaka standar
---

<!-- quiz -->
1. Apa yang ditinggalkan `import type { Item } from "./cart.js"` di output JavaScript?
   - [x] Tidak ada
   - [ ] Import dari cart.js
   - [ ] Salinan Item
   > Import khusus tipe dihapus.
2. Import mana yang mendapatkan default export?
   - [x] `import Cart from "./cart.js"`
   - [ ] `import { Cart } from "./cart.js"`
   - [ ] `import type * from "./cart.js"`
   > Kurung kurawal mengimpor named export.
3. Apa yang diaktifkan `"strict": true` di tsconfig?
   - [ ] Build lebih cepat
   - [x] Sekelompok pemeriksaan penting seperti pemeriksaan null
   - [ ] Output yang diperkecil
   > Proyek baru sebaiknya selalu memakainya.
<!-- /quiz -->

<!-- task -->
## Format mata uang

Setiap baris berisi `kode nominal` dengan kode `IDR`, `USD`, atau `EUR`. Format dengan `Intl.NumberFormat` dari pustaka standar dalam locale `en-US` dengan style `currency`; pakai 0 digit pecahan untuk IDR dan 2 untuk lainnya. Cetak nominal yang terformat, atau `unsupported <kode>` untuk kode lain.

```typescript starter
const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
type Code = keyof typeof DIGITS;

function format(code: Code, amount: number): string {
  // tulis kodemu di sini
  return String(amount);
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [code, amount] = line.split(" ");
  if (code in DIGITS) console.log(format(code as Code, Number(amount)));
  else console.log(`unsupported ${code}`);
}
```

```typescript solution
const DIGITS = { IDR: 0, USD: 2, EUR: 2 } as const;
type Code = keyof typeof DIGITS;

function format(code: Code, amount: number): string {
  const f = new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: code,
    minimumFractionDigits: DIGITS[code],
    maximumFractionDigits: DIGITS[code],
  });
  return f.format(amount);
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [code, amount] = line.split(" ");
  if (code in DIGITS) console.log(format(code as Code, Number(amount)));
  else console.log(`unsupported ${code}`);
}
```

```tests
in:
USD 1234.5
out:
$1,234.50
---
in:
IDR 1500000
EUR 9.999
out:
IDR 1,500,000
€10.00
---
in:
JPY 100
out:
unsupported JPY
```

<!-- explain -->
**Teori.** `Intl` adalah bagian dari pustaka standar, tersedia di mana saja tanpa import, dan bertipe lengkap: salah mengetik opsi seperti `currency` adalah error kompilasi.

**Praktik.** Objek `as const` sekaligus menjadi tabel pencarian dan sumber tipe `Code` (`keyof typeof DIGITS`). Atur digit pecahan minimum dan maksimum agar pembulatan nominal konsisten.
<!-- /task -->

<!-- task -->
## Modul dalam satu file

Simulasikan sebuah modul: taruh logika keranjang di objek seperti namespace bernama `Cart` yang dibuat oleh fungsi yang langsung dipanggil, yang hanya membuka `add(name, price, qty)`, `total()`, dan `count()`, sementara daftar item tetap privat. Setiap baris berisi `nama harga jumlah`; cetak `items <jumlah>` dan `total <total>` dengan pajak 11% dibulatkan ke bilangan bulat.

```typescript starter
interface CartApi {
  add(name: string, price: number, qty: number): void;
  total(): number;
  count(): number;
}

const Cart: CartApi = (() => {
  // tulis kodemu di sini
  return { add: () => {}, total: () => 0, count: () => 0 };
})();

let line: string | null;
while ((line = prompt()) !== null) {
  const [name, price, qty] = line.split(" ");
  Cart.add(name, Number(price), Number(qty));
}
console.log(`items ${Cart.count()}`);
console.log(`total ${Cart.total()}`);
```

```typescript solution
interface CartApi {
  add(name: string, price: number, qty: number): void;
  total(): number;
  count(): number;
}

const Cart: CartApi = (() => {
  const TAX = 0.11;
  const items: { name: string; price: number; qty: number }[] = [];
  return {
    add(name, price, qty) {
      items.push({ name, price, qty });
    },
    total: () => Math.round(items.reduce((s, i) => s + i.price * i.qty, 0) * (1 + TAX)),
    count: () => items.reduce((s, i) => s + i.qty, 0),
  };
})();

let line: string | null;
while ((line = prompt()) !== null) {
  const [name, price, qty] = line.split(" ");
  Cart.add(name, Number(price), Number(qty));
}
console.log(`items ${Cart.count()}`);
console.log(`total ${Cart.total()}`);
```

```tests
in:
tea 5000 2
cake 18000 1
out:
items 3
total 31080
---
in:
rice 12345 1
out:
items 1
total 13703
---
in:
out:
items 0
total 0
```

<!-- explain -->
**Teori.** Tugas modul adalah menyembunyikan detail dan membuka permukaan yang kecil. Sebelum ada modul ES, JavaScript melakukannya dengan closure di dalam fungsi yang langsung dipanggil; variabel di dalamnya tetap privat seperti nama yang tidak diekspor.

**Praktik.** Interface `CartApi` adalah daftar "export", dan pemeriksa memastikan objek yang dikembalikan menyediakannya. Di proyek sungguhan, kode yang sama menjadi `cart.ts` dengan `export function add…`.
<!-- /task -->
