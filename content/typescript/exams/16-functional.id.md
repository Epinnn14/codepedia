---
title: Ujian: Gaya fungsional dan iterator
---

<!-- quiz -->
1. Apa yang dikembalikan `[1, 2, 3].map((n) => n * 2)`?
   - [x] `[2, 4, 6]` sebagai array baru
   - [ ] Tidak ada; ia mengubah array
   - [ ] `12`
   > `map` tidak pernah mengubah aslinya.
2. Apa tipe hasil `function* gen(): Generator<number>` ketika disebar: `[...gen()]`?
   - [x] `number[]`
   - [ ] `Generator[]`
   - [ ] `any[]`
   > Menyebar mengumpulkan nilai-nilai yang di-yield.
3. Mengapa `naturals().map(…).take(3)` bisa bekerja pada generator tanpa akhir?
   - [ ] Menghitung semuanya dulu
   - [x] Iterator helper bersifat malas dan berhenti setelah 3 hasil
   - [ ] Tidak bisa
   > Nilai diproduksi sesuai permintaan.
<!-- /quiz -->

<!-- task -->
## Pipeline penjualan

Setiap baris berisi `wilayah produk nominal`. Tanpa loop, hitung per wilayah total nominal yang minimal 100, lalu cetak `wilayah total` untuk wilayah dengan total positif, dari yang tertinggi (A sampai Z jika seri). Pakai `filter`, `reduce`, dan `toSorted`.

```typescript starter
type Sale = { region: string; product: string; amount: number };
const sales: Sale[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [region, product, amount] = line.split(" ");
  sales.push({ region, product, amount: Number(amount) });
}
// tulis kodemu di sini
```

```typescript solution
type Sale = { region: string; product: string; amount: number };
const sales: Sale[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [region, product, amount] = line.split(" ");
  sales.push({ region, product, amount: Number(amount) });
}
const totals = sales
  .filter((s) => s.amount >= 100)
  .reduce<Record<string, number>>((acc, s) => ({ ...acc, [s.region]: (acc[s.region] ?? 0) + s.amount }), {});
Object.entries(totals)
  .toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))
  .forEach(([region, total]) => console.log(region, total));
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Teori.** Pipeline menyatakan apa yang dihitung, bukan cara mengulangnya: simpan penjualan besar, jumlahkan per wilayah, urutkan. `reduce<Record<string, number>>` memberi tipe pada akumulator yang kosong.

**Praktik.** Menyaring lebih dulu berarti wilayah yang hanya punya penjualan kecil tidak pernah muncul, sehingga pemeriksaan "total positif" tidak diperlukan lagi. `Object.entries` mengubah record menjadi tuple `[wilayah, total]` untuk diurutkan.
<!-- /task -->

<!-- task -->
## Bilangan prima yang malas

Tulis generator `primes(): Generator<number>` yang menghasilkan 2, 3, 5, 7, … tanpa akhir. Baris input berisi `skip take`: cetak bilangan prima setelah melewati `skip` yang pertama, ambil sebanyak `take`, dalam satu baris dipisah spasi. Pakai iterator helper (`drop`, `take`, `toArray`).

```typescript starter
function* primes(): Generator<number> {
  // tulis kodemu di sini
}

const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
console.log(primes().drop(skip).take(take).toArray().join(" "));
```

```typescript solution
function* primes(): Generator<number> {
  const found: number[] = [];
  for (let n = 2; ; n++) {
    if (found.every((p) => p * p > n || n % p !== 0)) {
      found.push(n);
      yield n;
    }
  }
}

const [skip, take] = (prompt() ?? "0 0").split(" ").map(Number);
console.log(primes().drop(skip).take(take).toArray().join(" "));
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Teori.** Generator hanya menghasilkan nilai ketika diminta, sehingga loop tanpa akhir di dalamnya tidak masalah. Iterator helper juga malas: `drop` dan `take` hanya menarik nilai yang mereka butuhkan.

**Praktik.** Uji `n` terhadap bilangan prima yang sudah ditemukan, berhenti begitu `p * p > n` (tidak mungkin ada pembagi yang lebih besar). `every` berhenti di bilangan prima pertama yang gagal.
<!-- /task -->
