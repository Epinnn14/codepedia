---
title: Interface dan generic
level: intermediate
minutes: 30
summary: interface versus type, implements, anggota opsional dan readonly, fungsi dan tipe generic, batasan dengan extends, keyof, serta utility type bawaan.
---

## Interface

`interface` menamai bentuk sebuah objek: properti dan method-nya. Class bisa berjanji mencocokinya dengan `implements`, tetapi objek apa pun dengan bentuk yang tepat cocok, class atau bukan. Alias `type` bisa menggambarkan bentuk yang sama; perbedaannya kecil:

- `interface` bisa diperluas dengan `extends` dan **digabung** (mendeklarasikannya dua kali menambah anggota), yang dipakai pustaka.
- `type` juga bisa menamai union, tuple, fungsi, dan tipe hasil perhitungan.

Aturan yang umum: `interface` untuk bentuk objek, `type` untuk yang lainnya.

```typescript run
interface Shape {
  readonly name: string;
  area(): number;
  perimeter?(): number;   // optional method
}

class Rect implements Shape {
  readonly name = "rect";
  constructor(private w: number, private h: number) {}
  area() { return this.w * this.h; }
  perimeter() { return 2 * (this.w + this.h); }
}

const circle: Shape = { name: "circle", area: () => Math.PI };   // no class needed

function report(s: Shape): string {
  const p = s.perimeter?.();
  return `${s.name}: area ${s.area().toFixed(2)}${p === undefined ? "" : `, perimeter ${p}`}`;
}
console.log(report(new Rect(2, 3)));
console.log(report(circle));
```
```output
rect: area 6.00, perimeter 10
circle: area 3.14
```

```typescript run
interface Named { name: string }
interface Employee extends Named { salary: number }

class Intern implements Employee {
  name = "Eka";
}
```
```output
main.ts:4:7 - error TS2420: Class 'Intern' incorrectly implements interface 'Employee'.
  Property 'salary' is missing in type 'Intern' but required in type 'Employee'.
```

Error-nya menyebut dengan tepat apa yang kurang. `implements` tidak wajib, tetapi ia memindahkan error ke class, bukan ke tempat objek itu dipakai.

## Fungsi generic

**Parameter tipe** `<T>` memungkinkan satu fungsi bekerja dengan banyak tipe sambil menjaga keterhubungannya: `first<T>(items: T[]): T | undefined` mengembalikan tipe yang sama dengan isi array-nya. Pemanggil jarang menulis `<T>`; ia disimpulkan dari argumen.

```typescript run
function first<T>(items: readonly T[]): T | undefined {
  return items[0];
}
function pair<A, B>(a: A, b: B): [A, B] {
  return [a, b];
}
const n = first([3, 4]);          // number | undefined
const s = first(["a", "b"]);      // string | undefined
const p = pair("age", 30);        // [string, number]
console.log(n, s?.toUpperCase(), p, first([]));
```
```output
3 A [ 'age', 30 ] undefined
```

## Batasan

`<T extends Sesuatu>` membatasi `T`, sehingga fungsinya boleh memakai apa yang dijamin `Sesuatu`. `keyof T` adalah union dari nama-nama properti `T`, dan `T[K]` adalah tipe properti `K`; bersama-sama keduanya memeriksa akses properti berdasarkan nama.

```typescript run
function longest<T extends { length: number }>(a: T, b: T): T {
  return b.length > a.length ? b : a;
}
function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}

type User = { name: string; age: number };
const users: User[] = [{ name: "Ana", age: 31 }, { name: "Budi", age: 24 }];
console.log(longest("kiwi", "banana"), longest([1, 2], [1, 2, 3]));
console.log(pluck(users, "name"), pluck(users, "age"));
```
```output
banana [ 1, 2, 3 ]
[ 'Ana', 'Budi' ] [ 31, 24 ]
```

Meminta properti yang tidak ada akan tertangkap, karena `"email"` tidak ada di `keyof User`:

```typescript run
function pluck<T, K extends keyof T>(items: T[], key: K): T[K][] {
  return items.map((item) => item[key]);
}
const users = [{ name: "Ana", age: 31 }];
console.log(pluck(users, "email"));
```
```output
main.ts:5:26 - error TS2345: Argument of type '"email"' is not assignable to parameter of type '"name" | "age"'.
```

## Tipe dan class generic

Tipe dan class juga bisa menerima parameter tipe. `Result<T>` di bawah adalah discriminated union yang menyimpan nilai atau pesan error; `Stack<T>` adalah wadah kecil yang bertipe.

```typescript run
type Result<T> = { ok: true; value: T } | { ok: false; error: string };

function parseAge(text: string): Result<number> {
  const n = Number(text);
  return Number.isInteger(n) && n >= 0 ? { ok: true, value: n } : { ok: false, error: `"${text}" is not an age` };
}

class Stack<T> {
  private items: T[] = [];
  push(item: T): void { this.items.push(item); }
  pop(): T | undefined { return this.items.pop(); }
  get size(): number { return this.items.length; }
}

for (const text of ["42", "-1"]) {
  const r = parseAge(text);
  console.log(r.ok ? `age ${r.value}` : `error: ${r.error}`);
}
const stack = new Stack<string>();
stack.push("a");
stack.push("b");
console.log(stack.pop(), stack.size);
```
```output
age 42
error: "-1" is not an age
b 1
```

## Utility type

Pustaka standar menyertakan tipe generic yang mengubah tipe lain. Yang paling sering dipakai:

| Tipe | Arti |
| --- | --- |
| `Partial<T>` | setiap properti opsional (untuk pembaruan) |
| `Required<T>` | setiap properti wajib |
| `Readonly<T>` | setiap properti readonly |
| `Pick<T, "a" \| "b">`, `Omit<T, "a">` | mempertahankan atau membuang beberapa properti |
| `Record<K, V>` | objek dengan kunci `K` dan nilai `V` |
| `ReturnType<typeof f>`, `Parameters<typeof f>` | tipe hasil atau parameter sebuah fungsi |
| `NonNullable<T>` | `T` tanpa `null` dan `undefined` |

```typescript run
interface Product {
  id: number;
  name: string;
  price: number;
  stock: number;
}
type ProductUpdate = Partial<Omit<Product, "id">>;
type Summary = Pick<Product, "name" | "price">;

function update(p: Product, changes: ProductUpdate): Product {
  return { ...p, ...changes };
}
const tea: Product = { id: 1, name: "tea", price: 5000, stock: 10 };
const cheaper = update(tea, { price: 4500 });
const summary: Summary = { name: cheaper.name, price: cheaper.price };
console.log(cheaper, summary);
```
```output
{ id: 1, name: 'tea', price: 4500, stock: 10 } { name: 'tea', price: 4500 }
```

<!-- quiz -->
1. Apakah sebuah class harus menyatakan `implements Shape` agar bisa dipakai di tempat yang mengharapkan `Shape`?
   - [ ] Ya
   - [x] Tidak, punya bentuk yang tepat sudah cukup
   - [ ] Hanya untuk abstract class
   > `implements` hanya meminta pemeriksa memverifikasi class lebih awal.
2. Apa yang diizinkan `<T extends { length: number }>` di dalam fungsi?
   - [x] Memakai `.length` pada nilai bertipe `T`
   - [ ] Hanya string
   - [ ] Mengubah `T` saat berjalan
   > Batasannya menjamin properti itu ada.
3. Apa itu `keyof { name: string; age: number }`?
   - [ ] `string`
   - [x] `"name" | "age"`
   - [ ] `string | number`
   > Itu adalah union dari nama-nama properti.
4. Tipe mana yang membuat setiap properti `Product` menjadi opsional?
   - [ ] `Readonly<Product>`
   - [x] `Partial<Product>`
   - [ ] `Pick<Product>`
   > Berguna untuk objek "perbarui sebagian field".
<!-- /quiz -->
