---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Mana pilihan yang lebih baik untuk menghitung kata yang bertambah selama program berjalan?
   - [x] `Map<string, number>`
   - [ ] Tuple
   - [ ] `Set<number>`
   > Map dibuat untuk kunci yang dinamis.
2. Berapa `new Set([1, 1, 2]).size`?
   - [ ] 3
   - [x] 2
   - [ ] 1
   > Duplikat disimpan sekali.
3. Apa yang diwajibkan `Record<"a" | "b", number>`?
   - [ ] Hanya salah satu kunci
   - [x] Kedua kunci
   - [ ] Kunci apa saja
   > Setiap anggota union kunci harus ada.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca semua baris, pecah menjadi kata berdasarkan spasi, ubah ke huruf kecil, dan buang karakter `.,!?` dari kedua ujung setiap kata; abaikan kata kosong. Cetak kata beserta jumlahnya sebagai `kata jumlah`, dari yang paling sering dan A sampai Z jika seri.

```typescript starter
const counts = new Map<string, number>();
let line: string | null;
while ((line = prompt()) !== null) {
  // tulis kodemu di sini
}
```

```typescript solution
const counts = new Map<string, number>();
let line: string | null;
while ((line = prompt()) !== null) {
  for (const raw of line.split(" ")) {
    const word = raw.toLowerCase().replace(/^[.,!?]+|[.,!?]+$/g, "");
    if (word) counts.set(word, (counts.get(word) ?? 0) + 1);
  }
}
const sorted = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
for (const [word, n] of sorted) console.log(word, n);
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Teori.** `Map.get` mengembalikan `V | undefined`, sehingga `(counts.get(word) ?? 0) + 1` benar sekaligus aman tipe. Menyebarkan Map menghasilkan tuple `[kunci, nilai]` yang bisa diurutkan seperti array biasa.

**Praktik.** Normalkan setiap kata sekali (huruf kecil, tanda baca dipangkas dengan regex berjangkar) sebelum menghitung, dan lewati kata yang menjadi kosong. Pembandingnya mengurutkan menurut jumlah, lalu menurut kata.
<!-- /task -->

<!-- task -->
## Irisan kelas

Dua baris masing-masing mendaftar nama siswa yang mengambil sebuah kelas (dipisah spasi). Cetak tiga baris: `both: …`, `only first: …`, `only second: …`, nama diurutkan A sampai Z dan digabung dengan `, `, atau `-` jika kosong. Pakai method `Set`.

```typescript starter
const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
const first = toSet(prompt());
const second = toSet(prompt());
const show = (s: Set<string>): string => {
  // tulis kodemu di sini
  return "-";
};
console.log(`both: ${show(first)}`);
```

```typescript solution
const toSet = (line: string | null) => new Set((line ?? "").split(" ").filter(Boolean));
const first = toSet(prompt());
const second = toSet(prompt());
const show = (s: Set<string>): string => (s.size ? [...s].toSorted().join(", ") : "-");
console.log(`both: ${show(first.intersection(second))}`);
console.log(`only first: ${show(first.difference(second))}`);
console.log(`only second: ${show(second.difference(first))}`);
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Teori.** Set memodelkan keanggotaan: `intersection` menyimpan nama yang ada di keduanya, `difference` nama yang ada di satu tetapi tidak di yang lain. Masing-masing mengembalikan `Set<string>` baru, bertipe seperti inputnya.

**Praktik.** Helper kecil `show` menangani pengurutan, penggabungan, dan kasus kosong sekali saja. `filter(Boolean)` membuang string kosong, sehingga baris input kosong menghasilkan set kosong.
<!-- /task -->
