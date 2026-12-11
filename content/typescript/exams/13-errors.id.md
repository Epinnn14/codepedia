---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Mengapa kamu harus mempersempit `e` di `catch (e)` sebelum membaca `e.message`?
   - [x] `e` bertipe `unknown`, karena apa saja bisa dilempar
   - [ ] `message` privat
   - [ ] Error tidak punya pesan
   > Pakai `e instanceof Error`.
2. Apa yang disimpan `new Error("x", { cause: e })`?
   - [x] Error aslinya, sebagai `cause`
   - [ ] Tidak ada tambahan
   - [ ] Tumpukan semua error yang pernah dilempar
   > Ia membantu ketika membungkus error tingkat rendah.
3. Kapan mengembalikan union hasil lebih baik daripada melempar error?
   - [x] Untuk kegagalan yang memang diperkirakan dan harus ditangani pemanggil
   - [ ] Untuk bug pemrograman
   - [ ] Tidak pernah
   > Kegagalannya menjadi bagian dari tipe.
<!-- /quiz -->

<!-- task -->
## Mengurai tanggal

Tulis `parseDate(text): Result<{ y: number; m: number; d: number }>` untuk teks `YYYY-MM-DD`. Error: `bad format` jika tidak cocok, `bad month` jika bulannya bukan 1 sampai 12, `bad day` jika harinya tidak sah untuk bulan itu (pakai 29 hari untuk Februari di tahun kabisat). Cetak `ok y/m/d` (tanpa nol di depan) atau `error: <pesan>` per baris.

```typescript starter
type Result<T> = { ok: true; value: T } | { ok: false; error: string };
type Ymd = { y: number; m: number; d: number };

function parseDate(text: string): Result<Ymd> {
  // tulis kodemu di sini
  return { ok: false, error: "bad format" };
}

let line: string | null;
while ((line = prompt()) !== null) {
  const r = parseDate(line);
  console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
}
```

```typescript solution
type Result<T> = { ok: true; value: T } | { ok: false; error: string };
type Ymd = { y: number; m: number; d: number };

function parseDate(text: string): Result<Ymd> {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(text);
  if (!match) return { ok: false, error: "bad format" };
  const [y, m, d] = match.slice(1).map(Number);
  if (m < 1 || m > 12) return { ok: false, error: "bad month" };
  const leap = (y % 4 === 0 && y % 100 !== 0) || y % 400 === 0;
  const days = [31, leap ? 29 : 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31][m - 1];
  if (d < 1 || d > days) return { ok: false, error: "bad day" };
  return { ok: true, value: { y, m, d } };
}

let line: string | null;
while ((line = prompt()) !== null) {
  const r = parseDate(line);
  console.log(r.ok ? `ok ${r.value.y}/${r.value.m}/${r.value.d}` : `error: ${r.error}`);
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Teori.** `Result` yang terdiskriminasi menjadikan kegagalan sebagai nilai biasa: pemanggil memeriksa `r.ok`, dan di dalam setiap cabang pemeriksa hanya mengizinkan `value` atau hanya `error`.

**Praktik.** Validasi berurutan (bentuk, bulan, hari) dan kembalikan di masalah pertama. Tahun kabisat: habis dibagi 4, kecuali tahun abad, kecuali habis dibagi 400; jadi 1900 bukan kabisat dan 2000 kabisat.
<!-- /task -->

<!-- task -->
## Error buatan sendiri

Definisikan `class StockError extends Error` dengan `item` readonly. `take(stock, item, n)` melempar `StockError` dengan pesan `only <k> left` ketika jumlahnya kurang dari `n`, dan `Error("unknown item")` biasa ketika item-nya tidak ada. Baris pertama adalah stok berupa pasangan `item=jumlah`; setiap baris berikutnya `item n`. Cetak `took n item`, `stock error (item): pesan`, atau `other error: pesan`.

```typescript starter
class StockError extends Error {
  readonly item: string = "";
}

function take(stock: Map<string, number>, item: string, n: number): void {
  // tulis kodemu di sini
}

const stock = new Map<string, number>();
for (const pair of (prompt() ?? "").split(" ")) {
  const [item, qty] = pair.split("=");
  stock.set(item, Number(qty));
}
let line: string | null;
while ((line = prompt()) !== null) {
  const [item, n] = line.split(" ");
  try {
    take(stock, item, Number(n));
    console.log(`took ${n} ${item}`);
  } catch (e) {
    if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
    else if (e instanceof Error) console.log(`other error: ${e.message}`);
    else throw e;
  }
}
```

```typescript solution
class StockError extends Error {
  override name = "StockError";
  constructor(readonly item: string, message: string) {
    super(message);
  }
}

function take(stock: Map<string, number>, item: string, n: number): void {
  const have = stock.get(item);
  if (have === undefined) throw new Error("unknown item");
  if (have < n) throw new StockError(item, `only ${have} left`);
  stock.set(item, have - n);
}

const stock = new Map<string, number>();
for (const pair of (prompt() ?? "").split(" ")) {
  const [item, qty] = pair.split("=");
  stock.set(item, Number(qty));
}
let line: string | null;
while ((line = prompt()) !== null) {
  const [item, n] = line.split(" ");
  try {
    take(stock, item, Number(n));
    console.log(`took ${n} ${item}`);
  } catch (e) {
    if (e instanceof StockError) console.log(`stock error (${e.item}): ${e.message}`);
    else if (e instanceof Error) console.log(`other error: ${e.message}`);
    else throw e;
  }
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
other error: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Teori.** Subclass dari `Error` adalah tipe yang bisa diuji pemanggil dengan `instanceof`, yang sekaligus mempersempit `e` sehingga `e.item` tersedia. Nilai yang tidak dikenali dilempar ulang, bukan dibungkam.

**Praktik.** `stock.get` mengembalikan `number | undefined`; memeriksa `undefined` lebih dulu mempersempit `have` menjadi `number` untuk perbandingan. Ubah stok hanya setelah semua pemeriksaan lolos.
<!-- /task -->
