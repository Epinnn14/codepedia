---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Bisakah object literal biasa memenuhi sebuah interface?
   - [ ] Tidak, hanya class
   - [x] Ya, jika punya anggota yang diwajibkan
   - [ ] Hanya dengan `implements`
   > Pengetikannya struktural.
2. Apa yang dijamin `K extends keyof T`?
   - [x] K adalah nama properti dari T
   - [ ] K adalah subclass dari T
   - [ ] K adalah angka
   > Sehingga `T[K]` adalah tipe yang sah.
3. Apa yang dihasilkan `Omit<User, "password">`?
   - [x] User tanpa properti password
   - [ ] Hanya password
   - [ ] User dengan password opsional
   > `Pick` adalah kebalikannya.
<!-- /quiz -->

<!-- task -->
## Stack generic

Implementasikan `class Stack<T>` dengan `push(item)`, `pop(): T | undefined`, `peek(): T | undefined`, dan getter `size`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`; cetak `empty` ketika `pop` atau `peek` tidak menemukan apa pun.

```typescript starter
class Stack<T> {
  // tulis kodemu di sini
  push(item: T): void {}
  pop(): T | undefined {
    return undefined;
  }
  peek(): T | undefined {
    return undefined;
  }
  get size(): number {
    return 0;
  }
}

const stack = new Stack<string>();
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "push") stack.push(arg);
  else if (cmd === "pop") console.log(stack.pop() ?? "empty");
  else if (cmd === "peek") console.log(stack.peek() ?? "empty");
  else console.log(stack.size);
}
```

```typescript solution
class Stack<T> {
  private items: T[] = [];
  push(item: T): void {
    this.items.push(item);
  }
  pop(): T | undefined {
    return this.items.pop();
  }
  peek(): T | undefined {
    return this.items.at(-1);
  }
  get size(): number {
    return this.items.length;
  }
}

const stack = new Stack<string>();
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "push") stack.push(arg);
  else if (cmd === "pop") console.log(stack.pop() ?? "empty");
  else if (cmd === "peek") console.log(stack.peek() ?? "empty");
  else console.log(stack.size);
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Teori.** `Stack<T>` ditulis sekali dan dipakai dengan tipe elemen apa pun; `new Stack<string>()` menetapkan `T` menjadi `string`, sehingga mendorong angka akan menjadi error kompilasi.

**Praktik.** Serahkan ke array privat: `push`, `pop`, dan `at(-1)` sudah mengembalikan `T | undefined` di tempat yang dibutuhkan. Pemanggil menangani kasus kosong dengan `??`.
<!-- /task -->

<!-- task -->
## Kelompokkan menurut kunci

Tulis `groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]>`. Setiap baris input berisi `nama kota level`; kelompokkan orang-orangnya menurut properti yang disebut di baris pertama (`city` atau `level`) lalu cetak `nilai: nama, nama` per kelompok, sesuai urutan pertama muncul dari nilai dan namanya.

```typescript starter
interface Person {
  name: string;
  city: string;
  level: string;
}

function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
  // tulis kodemu di sini
  return new Map();
}

const key = prompt() === "level" ? "level" : "city";
const people: Person[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, city, level] = line.split(" ");
  people.push({ name, city, level });
}
for (const [value, group] of groupBy(people, key)) {
  console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
}
```

```typescript solution
interface Person {
  name: string;
  city: string;
  level: string;
}

function groupBy<T, K extends keyof T>(items: T[], key: K): Map<T[K], T[]> {
  const groups = new Map<T[K], T[]>();
  for (const item of items) {
    const value = item[key];
    const list = groups.get(value);
    if (list) list.push(item);
    else groups.set(value, [item]);
  }
  return groups;
}

const key = prompt() === "level" ? "level" : "city";
const people: Person[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [name, city, level] = line.split(" ");
  people.push({ name, city, level });
}
for (const [value, group] of groupBy(people, key)) {
  console.log(`${value}: ${group.map((p) => p.name).join(", ")}`);
}
```

```tests
in:
city
ana Medan junior
budi Solo senior
cici Medan senior
out:
Medan: ana, cici
Solo: budi
---
in:
level
ana Medan junior
budi Solo senior
cici Medan senior
out:
junior: ana
senior: budi, cici
---
in:
city
x A a
out:
A: x
```

<!-- explain -->
**Teori.** `K extends keyof T` membatasi `key` pada nama properti yang benar-benar ada, dan `T[K]` adalah tipe properti itu, yang menjadi tipe kunci Map. Salah ketik seperti `"cty"` tidak akan terkompilasi.

**Praktik.** Ambil daftar untuk sebuah nilai, tambahkan ke sana jika sudah ada, kalau tidak mulai daftar baru. `Map` menjaga urutan penambahan, yang memberi urutan pertama muncul seperti yang diminta soal.
<!-- /task -->
