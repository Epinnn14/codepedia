---
title: Map, dictionary, dan set
level: intermediate
minutes: 25
summary: Tipe objek dan Record, index signature, Map<K, V> dan Set<T>, menghitung dan mengelompokkan, serta memilih antara objek dan Map.
---

## Objek sebagai dictionary

Ketika kuncinya sudah diketahui sebelumnya, gambarkan objeknya dengan tipe. Ketika string apa pun bisa menjadi kunci, pakai `Record<string, V>` (atau index signature `{ [key: string]: V }`). Membaca kunci yang tidak ada menghasilkan `undefined` saat berjalan, tetapi tipenya tetap `V`; opsi compiler `noUncheckedIndexedAccess` membuat pembacaan seperti itu bertipe `V | undefined` sehingga kamu harus memeriksanya.

<!-- diagram: hash-buckets -->

```typescript run
type Level = "beginner" | "intermediate" | "advanced";
const minutes: Record<Level, number> = { beginner: 15, intermediate: 25, advanced: 40 };
const stock: Record<string, number> = { rice: 25, salt: 4 };

stock["coffee"] = 7;
stock.salt -= 1;
console.log(minutes.advanced, stock, "tea" in stock, stock["tea"] ?? 0);
console.log(Object.keys(stock), Object.values(stock));
```
```output
40 { rice: 25, salt: 3, coffee: 7 } false 0
[ 'rice', 'salt', 'coffee' ] [ 25, 3, 7 ]
```

`Record<Level, number>` harus punya **setiap** level: hilangkan satu dan itu menjadi error tipe. Itu membuatnya cocok untuk tabel pencarian dengan kunci berupa union.

## Map

`Map<K, V>` adalah dictionary sungguhan: kunci bertipe apa saja (angka, objek), urutan penambahan terjaga, ada `size`, dan tidak bentrok dengan nama properti bawaan. `get` mengembalikan `V | undefined`, sehingga pemeriksa memaksamu menangani kunci yang tidak ada.

```typescript run
const prices = new Map<string, number>([["tea", 5000], ["cake", 18000]]);
prices.set("rice", 12000);
prices.delete("cake");

const tea = prices.get("tea");      // number | undefined
console.log(tea !== undefined ? tea * 2 : "no tea");
console.log(prices.get("milk") ?? 0, prices.has("rice"), prices.size);
for (const [item, price] of prices) console.log(item, price);
console.log([...prices.keys()]);
```
```output
10000
0 true 2
tea 5000
rice 12000
[ 'tea', 'rice' ]
```

## Menghitung dan mengelompokkan

Dua pekerjaan sehari-hari: menghitung seberapa sering sesuatu muncul, dan mengelompokkan item menurut kunci. `Map.groupBy` (dan `Object.groupBy`) melakukan pengelompokan dalam satu panggilan.

```typescript run
const words = "the cat and the hat and the bat".split(" ");
const counts = new Map<string, number>();
for (const w of words) counts.set(w, (counts.get(w) ?? 0) + 1);
const top = [...counts].toSorted((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]));
console.log(top.slice(0, 3));

type Sale = { city: string; amount: number };
const sales: Sale[] = [
  { city: "Bandung", amount: 120 },
  { city: "Medan", amount: 80 },
  { city: "Bandung", amount: 45 },
];
const byCity = Map.groupBy(sales, (s) => s.city);
for (const [city, list] of byCity) {
  console.log(city, list.length, list.reduce((sum, s) => sum + s.amount, 0));
}
```
```output
[ [ 'the', 3 ], [ 'and', 2 ], [ 'bat', 1 ] ]
Bandung 2 165
Medan 1 80
```

## Set

`Set<T>` menyimpan nilai unik dengan `has` yang cepat. Method yang lebih baru menghitung aljabar himpunan secara langsung: `union`, `intersection`, `difference`, `symmetricDifference`, `isSubsetOf`.

```typescript run
const morning = new Set<string>(["Ana", "Budi", "Cici"]);
const evening = new Set<string>(["Cici", "Dedi"]);
morning.add("Ana");   // already there
console.log(morning.size, morning.has("Budi"));
console.log([...morning.intersection(evening)], [...morning.union(evening)]);
console.log([...morning.difference(evening)], new Set(["Cici"]).isSubsetOf(evening));
const unique = [...new Set([3, 1, 3, 2, 1])];
console.log(unique);
```
```output
3 true
[ 'Cici' ] [ 'Ana', 'Budi', 'Cici', 'Dedi' ]
[ 'Ana', 'Budi' ] true
[ 3, 1, 2 ]
```

## Objek atau Map?

| Pakai tipe objek atau `Record` ketika… | Pakai `Map` ketika… |
| --- | --- |
| kuncinya nama yang sudah diketahui (kumpulan field) | kunci ditambah dan dihapus selama program berjalan |
| kamu akan mengubahnya menjadi JSON | kuncinya bukan string (angka, objek) |
| kuncinya membentuk union yang ingin kamu periksa | kamu butuh `size` dan urutan penambahan yang terjamin |

Objek langsung bisa menjadi JSON; Map perlu dikonversi dulu, misalnya dengan `Object.fromEntries(map)`.

```typescript run
const scores = new Map<string, number>([["Ana", 90], ["Budi", 75]]);
console.log(JSON.stringify(scores));
console.log(JSON.stringify(Object.fromEntries(scores)));
const back = new Map(Object.entries({ x: 1, y: 2 }));
console.log(back);
```
```output
{}
{"Ana":90,"Budi":75}
Map(2) { 'x' => 1, 'y' => 2 }
```

<!-- quiz -->
1. Apa yang diwajibkan `Record<"a" | "b", number>`?
   - [ ] Minimal salah satu kunci
   - [x] Kedua kunci `a` dan `b`, masing-masing berisi angka
   - [ ] Kunci string apa pun
   > Setiap anggota union kunci harus ada.
2. Tipe apa yang dikembalikan `map.get(key)` untuk `Map<string, number>`?
   - [ ] `number`
   - [x] `number | undefined`
   - [ ] `any`
   > Kuncinya mungkin tidak ada.
3. Apa hasil `JSON.stringify(new Map([["a", 1]]))`?
   - [ ] `{"a":1}`
   - [x] `{}`
   - [ ] `[["a",1]]`
   > Konversi dulu dengan `Object.fromEntries`.
4. Mana yang membuang duplikat dari array?
   - [x] `[...new Set(arr)]`
   - [ ] `arr.unique()`
   - [ ] `new Map(arr)`
   > Set menyimpan setiap nilai sekali, sesuai urutan pertama kali muncul.
<!-- /quiz -->
