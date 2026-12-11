---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Pemanggilan mana yang membiarkan array asli tidak berubah?
   - [ ] `arr.sort()`
   - [x] `arr.toSorted()`
   - [ ] `arr.reverse()`
   > `toSorted` mengembalikan array baru.
2. Apa tipe `arr.pop()` untuk `arr: string[]`?
   - [ ] `string`
   - [x] `string | undefined`
   - [ ] `string[]`
   > Array-nya mungkin kosong.
3. Apa itu `[name: string, age: number]`?
   - [x] Tipe tuple dengan label
   - [ ] Tipe objek
   - [ ] Dua parameter
   > Setiap posisi punya tipenya sendiri.
<!-- /quiz -->

<!-- task -->
## Tiga teratas

Setiap baris berisi `nama skor`. Cetak tiga skor tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika pemainnya lebih sedikit). Skor seri diurutkan menurut nama A sampai Z. Simpan setiap baris sebagai tuple `[name: string, score: number]`.

```typescript starter
type Entry = [name: string, score: number];
const entries: Entry[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, score] = line.split(" ");
  entries.push([name, Number(score)]);
}
// tulis kodemu di sini
```

```typescript solution
type Entry = [name: string, score: number];
const entries: Entry[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, score] = line.split(" ");
  entries.push([name, Number(score)]);
}
const top = entries.toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0])).slice(0, 3);
for (const [i, [name, score]] of top.entries()) console.log(`${i + 1}. ${name} ${score}`);
```

```tests
in:
ana 70
budi 95
cici 80
dedi 60
out:
1. budi 95
2. cici 80
3. ana 70
---
in:
zaki 50
adi 50
out:
1. adi 50
2. zaki 50
---
in:
x 1
y 3
z 3
w 3
out:
1. w 3
2. y 3
3. z 3
```

<!-- explain -->
**Teori.** Tuple menjaga nama dan skor tetap bersama dengan tipe untuk setiap posisi. Pembanding mengembalikan angka negatif, nol, atau positif; `||` beralih ke nama hanya ketika skornya seri (selisih `0`).

**Praktik.** `slice(0, 3)` menangani entri yang kurang dari tiga. Destructuring bersarang `[i, [name, score]]` membongkar indeks dan tuple dalam satu langkah.
<!-- /task -->

<!-- task -->
## Putar dan potong

Baris pertama berisi angka-angka, baris kedua `k size`. Cetak array yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya) sebagai array JSON, lalu array hasil putaran itu dipotong menjadi bagian berisi `size` elemen sebagai JSON. Tulis `rotate<T>` dan `chunk<T>` yang generic; jangan ubah array input.

```typescript starter
function rotate<T>(items: readonly T[], k: number): T[] {
  // tulis kodemu di sini
  return [...items];
}
function chunk<T>(items: readonly T[], size: number): T[][] {
  return [];
}

const nums = (prompt() ?? "").split(" ").map(Number);
const [k, size] = (prompt() ?? "").split(" ").map(Number);
const rotated = rotate(nums, k);
console.log(JSON.stringify(rotated));
console.log(JSON.stringify(chunk(rotated, size)));
```

```typescript solution
function rotate<T>(items: readonly T[], k: number): T[] {
  if (items.length === 0) return [];
  const s = k % items.length;
  return [...items.slice(s), ...items.slice(0, s)];
}
function chunk<T>(items: readonly T[], size: number): T[][] {
  const out: T[][] = [];
  for (let i = 0; i < items.length; i += size) out.push(items.slice(i, i + size));
  return out;
}

const nums = (prompt() ?? "").split(" ").map(Number);
const [k, size] = (prompt() ?? "").split(" ").map(Number);
const rotated = rotate(nums, k);
console.log(JSON.stringify(rotated));
console.log(JSON.stringify(chunk(rotated, size)));
```

```tests
in:
1 2 3 4 5
2 2
out:
[3,4,5,1,2]
[[3,4],[5,1],[2]]
---
in:
7 8 9
4 3
out:
[8,9,7]
[[8,9,7]]
---
in:
1 2 3 4
0 1
out:
[1,2,3,4]
[[1],[2],[3],[4]]
```

<!-- explain -->
**Teori.** Parameter tipe `<T>` membuat helper bekerja untuk tipe elemen apa pun sambil mempertahankannya: `rotate` dari `number[]` mengembalikan `number[]`. `readonly T[]` berjanji tidak mengubah input.

**Praktik.** `k % panjang` menangani pergeseran besar, dan `slice` dengan langkah `size` membangun potongan; potongan terakhir boleh lebih pendek. Kedua fungsi membangun array baru alih-alih mengubah yang lama.
<!-- /task -->
