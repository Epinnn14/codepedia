---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Apa yang dilakukan `@ts-expect-error` ketika baris berikutnya tidak punya error?
   - [ ] Tidak ada
   - [x] Melaporkan error direktif yang tidak terpakai
   - [ ] Menghapus barisnya
   > Begitulah cara ia menguji bahwa kode yang salah ditolak.
2. Runner mana yang biasa dipilih di proyek Vite?
   - [x] Vitest
   - [ ] JUnit
   - [ ] pytest
   > Ia berbagi konfigurasi dengan Vite.
3. Mengapa mengoper waktu sekarang ke dalam fungsi alih-alih memanggil `new Date()` di dalamnya?
   - [ ] Tanggal itu lambat
   - [x] Tes bisa memberikan waktu tetap dan mendapat hasil yang bisa diulang
   - [ ] TypeScript mewajibkannya
   > Fungsi murni mudah diuji.
<!-- /quiz -->

<!-- task -->
## Buat tesnya lolos

Kode awal berisi harness tes kecil dan `slugify` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `slugify`; program mencetak hasil harness, lalu slug dari setiap baris input.

```typescript starter
function slugify(title: string): string {
  // tulis kodemu di sini
  return title.toLowerCase().replaceAll(" ", "-");
}

const cases: [string, string][] = [
  ["Hello World", "hello-world"],
  ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
  ["!!!", ""],
];
let failed = 0;
for (const [input, expected] of cases) {
  const actual = slugify(input);
  if (actual !== expected) {
    failed++;
    console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
  }
}
console.log(failed ? `${failed} failed` : "all tests pass");
let line: string | null;
while ((line = prompt()) !== null) console.log(slugify(line));
```

```typescript solution
function slugify(title: string): string {
  return title.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

const cases: [string, string][] = [
  ["Hello World", "hello-world"],
  ["  TypeScript 2026: what's new?  ", "typescript-2026-what-s-new"],
  ["!!!", ""],
];
let failed = 0;
for (const [input, expected] of cases) {
  const actual = slugify(input);
  if (actual !== expected) {
    failed++;
    console.log(`FAIL ${JSON.stringify(input)}: got ${JSON.stringify(actual)}`);
  }
}
console.log(failed ? `${failed} failed` : "all tests pass");
let line: string | null;
while ((line = prompt()) !== null) console.log(slugify(line));
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Teori.** Tes berbasis tabel mendaftar input dan output yang diharapkan bersama-sama; harness membandingkan masing-masing dan melaporkan semua kegagalan, bukan hanya yang pertama. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat kode naif gagal.

**Praktik.** `/[^a-z0-9]+/g` mengganti setiap rangkaian karakter yang tidak diinginkan dengan satu `-`, lalu `/^-+|-+$/g` memangkas tanda strip di kedua ujung. Jalankan tes setelah setiap perubahan sampai semuanya lolos.
<!-- /task -->

<!-- task -->
## Waktu yang bisa diuji

Tulis `isOpen(day: number, minutes: number): boolean` untuk toko yang buka Senin sampai Jumat (hari 1–5) pukul 08:00 sampai 17:00 dan Sabtu (6) pukul 09:00 sampai 13:00, tutup hari Minggu (0); tepat di jam tutup sudah dianggap tutup. Setiap baris berisi `hari HH:MM`; cetak `open` atau `closed`.

```typescript starter
function isOpen(day: number, minutes: number): boolean {
  // tulis kodemu di sini
  return false;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [day, time] = line.split(" ");
  const [h, m] = time.split(":").map(Number);
  console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
}
```

```typescript solution
const HOURS: Record<number, [open: number, close: number] | undefined> = {
  1: [480, 1020], 2: [480, 1020], 3: [480, 1020], 4: [480, 1020], 5: [480, 1020],
  6: [540, 780],
};

function isOpen(day: number, minutes: number): boolean {
  const hours = HOURS[day];
  if (!hours) return false;
  const [open, close] = hours;
  return minutes >= open && minutes < close;
}

let line: string | null;
while ((line = prompt()) !== null) {
  const [day, time] = line.split(" ");
  const [h, m] = time.split(":").map(Number);
  console.log(isOpen(Number(day), h * 60 + m) ? "open" : "closed");
}
```

```tests
in:
1 08:00
out:
open
---
in:
5 16:59
5 17:00
6 12:30
6 13:00
out:
open
closed
open
closed
---
in:
0 10:00
3 07:59
6 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Teori.** Karena hari dan waktunya adalah parameter, fungsinya murni: input yang sama selalu memberi jawaban yang sama, sehingga tes bisa memeriksa hari Minggu atau pukul 16:59 kapan saja tanpa menunggu jam sungguhan.

**Praktik.** Ubah waktu menjadi menit dan pakai rentang setengah terbuka (`buka <= t < tutup`). Tabel jam buka lebih mudah dibaca dan diubah daripada rangkaian `if`; `undefined` menandai hari tutup.
<!-- /task -->
