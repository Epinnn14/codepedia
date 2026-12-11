---
title: List, array, dan tuple
level: intermediate
minutes: 25
summary: Array bertipe (T[]), array readonly, tuple berlabel, menambah, menghapus, mencari, dan mengurutkan, serta versi tanpa-salin dari sort dan reverse.
---

## Tipe array

`number[]` (atau `Array<number>`) adalah array berisi angka. Array kosong butuh tipe, kalau tidak pemeriksa tidak bisa tahu isinya apa. Array bisa bertambah dan berkurang; mengakses indeks di luar ujungnya menghasilkan `undefined` saat berjalan.

<!-- diagram: list-index -->

```typescript run
const scores: number[] = [78, 92, 85];
const names: string[] = [];
names.push("Ana", "Budi");
scores.push(66);
console.log(scores, scores.length, scores[0], scores.at(-1));
console.log(names, names.includes("Ana"), names.indexOf("Cici"));
```
```output
[ 78, 92, 85, 66 ] 4 78 66
[ 'Ana', 'Budi' ] true -1
```

Tipe elemen ditegakkan pada setiap perubahan:

```typescript run
const scores: number[] = [78, 92];
scores.push("90");
```
```output
main.ts:2:13 - error TS2345: Argument of type 'string' is not assignable to parameter of type 'number'.
```

## Menambah dan menghapus

| Method | Efek |
| --- | --- |
| `push(x)`, `pop()` | menambah atau menghapus di akhir |
| `unshift(x)`, `shift()` | menambah atau menghapus di awal |
| `splice(i, n, ...item)` | menghapus `n` item di `i`, bisa sambil menyisipkan item lain |
| `slice(a, b)` | menyalin sebagian, array aslinya tidak berubah |
| `concat(...)`, `[...a, ...b]` | menggabungkan array menjadi array baru |

`pop()` dan `shift()` mengembalikan `T | undefined`, karena array-nya mungkin kosong.

```typescript run
const queue: string[] = ["Ana", "Budi", "Cici", "Dedi"];
const first = queue.shift();          // string | undefined
queue.splice(1, 1, "Eka", "Fajar");   // remove "Cici", insert two
console.log(first ?? "nobody", queue);
console.log(queue.slice(0, 2), [...queue, "Gita"].length, queue.length);
```
```output
Ana [ 'Budi', 'Eka', 'Fajar', 'Dedi' ]
[ 'Budi', 'Eka' ] 5 4
```

## Mencari dan mengurutkan

`find` mengembalikan kecocokan pertama atau `undefined`; `findIndex` posisinya atau `-1`; `some` dan `every` menjawab ya atau tidak. `sort` mengubah array di tempat dan, tanpa fungsi pembanding, mengurutkan sebagai teks, sehingga `[10, 9, 1]` menjadi `[1, 10, 9]`. Selalu berikan `(a, b) => a - b` untuk angka. `toSorted` dan `toReversed` mengembalikan array baru dan membiarkan aslinya.

```typescript run
const nums = [10, 9, 1, 25];
console.log(nums.toSorted(), nums.toSorted((a, b) => a - b), nums);
type Product = { name: string; price: number };
const products: Product[] = [{ name: "tea", price: 5000 }, { name: "cake", price: 18000 }, { name: "rice", price: 12000 }];
const cheapFirst = products.toSorted((a, b) => a.price - b.price).map((p) => p.name);
const pricey = products.find((p) => p.price > 15000);
console.log(cheapFirst, pricey?.name, products.some((p) => p.price < 1000), products.every((p) => p.price > 0));
```
```output
[ 1, 10, 25, 9 ] [ 1, 9, 10, 25 ] [ 10, 9, 1, 25 ]
[ 'tea', 'rice', 'cake' ] cake false true
```

## Array readonly

`readonly string[]` (atau `ReadonlyArray<string>`) tidak punya `push`, `sort`, atau penugasan indeks. Pakai untuk parameter yang hanya dibaca fungsi: pemanggil jadi tahu array mereka tidak akan diubah.

```typescript run
function longest(words: readonly string[]): string {
  return words.toSorted((a, b) => b.length - a.length)[0] ?? "";
}
function sortInPlace(words: readonly string[]): void {
  words.sort();
}
console.log(longest(["fig", "banana", "kiwi"]));
```
```output
main.ts:5:9 - error TS2339: Property 'sort' does not exist on type 'readonly string[]'.
```

## Tuple

**Tuple** adalah array dengan panjang tetap dan tipe untuk setiap posisi: `[string, number]`. Label seperti `[name: string, age: number]` mendokumentasikan setiap posisi. Tuple berguna untuk mengembalikan beberapa nilai sekaligus; untuk lebih dari tiga, objek dengan properti bernama lebih jelas.

```typescript run
type Range = [min: number, max: number];

function minMax(values: number[]): Range {
  return [Math.min(...values), Math.max(...values)];
}
const [lo, hi] = minMax([7, 3, 9, 4]);
console.log(lo, hi, hi - lo);

const pairs: [string, number][] = [["a", 1], ["b", 2]];
for (const [letter, n] of pairs) console.log(letter.repeat(n));
```
```output
3 9 6
a
bb
```

## Dua dimensi

Array berisi array adalah grid: `number[][]`. Bangun setiap baris secara terpisah (`Array.from` dengan fungsi); `Array(3).fill([])` akan menaruh array yang **sama** di setiap slot.

```typescript run
const rows = 3, cols = 4;
const grid: number[][] = Array.from({ length: rows }, (_, r) =>
  Array.from({ length: cols }, (_, c) => r * cols + c),
);
for (const row of grid) console.log(row.map((v) => String(v).padStart(3)).join(""));
console.log("column 2:", grid.map((row) => row[2]));
```
```output
  0  1  2  3
  4  5  6  7
  8  9 10 11
column 2: [ 2, 6, 10 ]
```

<!-- quiz -->
1. Mengapa `const xs = []` lalu `xs.push(1)` sebaiknya diberi tipe?
   - [ ] Array kosong tidak bisa menampung angka
   - [x] Kalau tidak, pemeriksa tidak tahu tipe elemennya; tulis `const xs: number[] = []`
   - [ ] `push` membutuhkannya
   > Beri anotasi pada koleksi kosong.
2. Apa hasil `[10, 9, 1].toSorted()`?
   - [ ] `[1, 9, 10]`
   - [x] `[1, 10, 9]`
   - [ ] `[10, 9, 1]`
   > Tanpa fungsi pembanding ia mengurutkan sebagai teks.
3. Apa yang dicegah `readonly string[]`?
   - [ ] Membaca elemen
   - [x] Mengubah array, seperti `push` atau `sort`
   - [ ] Mengopernya ke fungsi
   > Diperiksa hanya saat kompilasi.
4. Apa itu `[name: string, age: number]`?
   - [ ] Tipe objek
   - [x] Tipe tuple berlabel
   - [ ] Tipe fungsi
   > Array dengan panjang tetap dan tipe di setiap posisi.
<!-- /quiz -->
