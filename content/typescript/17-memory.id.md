---
title: Memori, referensi, dan mutabilitas
level: advanced
minutes: 25
summary: Nilai versus referensi, objek yang dipakai bersama, salinan dangkal dan dalam, readonly dan as const, pembaruan imutabel, dan apa yang dilakukan garbage collector.
---

## Nilai dan referensi

Number, string, boolean, `null`, dan `undefined` adalah **primitif**: menyalinnya berarti menyalin nilainya. Objek, array, map, dan instance class berada di **heap**, dan variabel menyimpan **referensi** ke sana. Memberikan atau mengoper objek menyalin referensinya, sehingga kedua nama menjangkau objek yang sama.

<!-- diagram: names-objects -->

```typescript run
let a = 5;
let b = a;
b++;
console.log(a, b);

const cart: string[] = ["tea"];
const same = cart;
same.push("cake");
console.log(cart, cart === same);

function addRice(list: string[]): void {
  list.push("rice");   // changes the caller's array
}
addRice(cart);
console.log(cart);

const x = [1, 2];
const y = [1, 2];
console.log(x === y, x === x, JSON.stringify(x) === JSON.stringify(y));
```
```output
5 6
[ 'tea', 'cake' ] true
[ 'tea', 'cake', 'rice' ]
false true true
```

`===` pada objek membandingkan referensi, bukan isi: dua array terpisah dengan item yang sama tidak `===`.

## Salinan dangkal dan dalam

Spread (`[...arr]`, `{ ...obj }`) membuat salinan **dangkal**: wadah luar yang baru, sementara objek bersarangnya tetap dipakai bersama. `structuredClone` membuat salinan **dalam** dari data biasa (tidak menyalin fungsi atau method class).

<!-- diagram: shallow-copy -->

```typescript run
type User = { name: string; tags: string[] };
const original: User = { name: "Ana", tags: ["admin"] };
const shallow = { ...original };
const deep = structuredClone(original);

shallow.name = "Budi";        // own property: only the copy changes
shallow.tags.push("editor");  // shared array: the original changes too
deep.tags.push("viewer");
console.log(original);
console.log(shallow);
console.log(deep);
```
```output
{ name: 'Ana', tags: [ 'admin', 'editor' ] }
{ name: 'Budi', tags: [ 'admin', 'editor' ] }
{ name: 'Ana', tags: [ 'admin', 'viewer' ] }
```

## readonly dan as const

Tipe bisa melarang perubahan: properti `readonly`, `readonly T[]`, dan `Readonly<T>`. `as const` mengubah literal menjadi nilai readonly sampai ke dalam dengan tipe literal. Pemeriksaan ini hanya terjadi saat kompilasi; saat berjalan, `Object.freeze` mencegah perubahan (secara dangkal).

```typescript run
const LEVELS = ["beginner", "intermediate", "advanced"] as const;
type Level = (typeof LEVELS)[number];   // "beginner" | "intermediate" | "advanced"

const config = { theme: "dark", sizes: [12, 14] } as const;
const level: Level = LEVELS[1];
console.log(level, config.theme, LEVELS.length);

const frozen = Object.freeze({ count: 1, items: [1] });
frozen.items.push(2);            // allowed: freeze is shallow
console.log(frozen);
```
```output
intermediate dark 3
{ count: 1, items: [ 1, 2 ] }
```

```typescript run
const config = { theme: "dark", sizes: [12, 14] } as const;
config.theme = "light";
config.sizes.push(16);
```
```output
main.ts:2:8 - error TS2540: Cannot assign to 'theme' because it is a read-only property.
main.ts:3:14 - error TS2339: Property 'push' does not exist on type 'readonly [12, 14]'.
```

`(typeof LEVELS)[number]` mengubah array berisi literal menjadi union type, sehingga daftar dan tipenya tetap selaras.

## Pembaruan imutabel

Alih-alih mengubah objek yang dipakai bersama, bangun objek baru: sebar objeknya dan ganti bagian yang berubah, dan pakai `map`, `filter`, `toSorted`, `with`, dan `toSpliced` untuk array. Kode yang menerima sebuah nilai jadi bisa mengandalkan bahwa nilai itu tidak berubah diam-diam. State React, Redux, dan banyak pustaka bekerja dengan cara ini.

```typescript run
type Todo = Readonly<{ id: number; title: string; done: boolean }>;
const todos: readonly Todo[] = [
  { id: 1, title: "Buy rice", done: false },
  { id: 2, title: "Call grandma", done: false },
];

const finished = todos.map((t) => (t.id === 2 ? { ...t, done: true } : t));
const renamed = todos.with(0, { ...todos[0], title: "Buy rice and eggs" });
const without = todos.toSpliced(0, 1);
console.log(todos.map((t) => `${t.id}:${t.done}`), finished.map((t) => `${t.id}:${t.done}`));
console.log(renamed[0].title, without.length, todos.length, finished[0] === todos[0]);
```
```output
[ '1:false', '2:false' ] [ '1:false', '2:true' ]
Buy rice and eggs 1 2 true
```

`finished[0] === todos[0]` bernilai `true`: item yang tidak berubah dipakai ulang, bukan disalin, sehingga pembaruan tetap murah.

## Garbage collection

Kamu tidak pernah membebaskan memori sendiri. **Garbage collector** milik mesin menemukan objek yang tidak lagi terjangkau dari variabel-variabelmu dan mengambil kembali memorinya. Kebocoran terjadi ketika referensi tanpa sengaja tetap terjangkau: cache yang terus membesar, timer atau event listener yang terlupa, closure yang memegang objek besar. `WeakMap` dan `WeakSet` menyimpan kunci tanpa membuatnya tetap hidup.

```typescript run
const metadata = new WeakMap<object, { seen: number }>();
function visit(obj: object): number {
  const entry = metadata.get(obj) ?? { seen: 0 };
  entry.seen++;
  metadata.set(obj, entry);
  return entry.seen;
}
let page: { url: string } | null = { url: "/home" };
visit(page);
console.log(visit(page));
page = null;   // the WeakMap entry can now be collected with the object
console.log("released");
```
```output
2
released
```

<!-- quiz -->
1. Setelah `const b = a; b.push(1)` dengan `a` sebuah array, apa yang terjadi pada `a`?
   - [ ] Tidak ada
   - [x] Ia punya elemen baru: kedua nama merujuk satu array
   - [ ] Error
   > Penugasan menyalin referensinya.
2. Apa yang disalin `{ ...obj }`?
   - [ ] Semuanya, sampai ke dalam
   - [x] Hanya tingkat teratas; objek bersarang dipakai bersama
   - [ ] Tidak ada, itu referensi
   > Pakai `structuredClone` untuk salinan dalam.
3. Kapan `readonly` ditegakkan?
   - [x] Hanya saat kompilasi
   - [ ] Hanya saat berjalan
   - [ ] Keduanya
   > `Object.freeze` adalah padanannya saat berjalan.
4. Apa yang dikembalikan `todos.with(0, x)`?
   - [ ] Tidak ada; ia mengubah `todos`
   - [x] Array baru dengan elemen 0 diganti
   - [ ] Sebuah boolean
   > Ia versi tanpa-mengubah dari `todos[0] = x`.
<!-- /quiz -->
