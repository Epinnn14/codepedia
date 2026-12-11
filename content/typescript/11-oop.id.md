---
title: Class, struct, dan objek
level: intermediate
minutes: 30
summary: Tipe objek, class dengan field bertipe, parameter property, public, private, dan #private, readonly, getter, pewarisan, abstract class, dan anggota static.
---

## Objek biasa dengan tipe

Banyak program TypeScript sama sekali tidak butuh class: tipe objek menggambarkan datanya dan fungsi bekerja di atasnya. Inilah yang paling mirip dengan **struct**. Pemeriksa membandingkan objek berdasarkan **bentuk** (structural typing): objek apa pun dengan properti yang tepat cocok, siapa pun yang membuatnya.

<!-- diagram: class-instances -->

```typescript run
type Point = { readonly x: number; readonly y: number };

function distance(a: Point, b: Point): number {
  return Math.hypot(a.x - b.x, a.y - b.y);
}
const origin: Point = { x: 0, y: 0 };
const p = { x: 3, y: 4, label: "P" };   // extra property is fine when passed along
console.log(distance(origin, p));
```
```output
5
```

```typescript run
type Point = { readonly x: number; readonly y: number };
const origin: Point = { x: 0, y: 0 };
origin.x = 5;
```
```output
main.ts:3:8 - error TS2540: Cannot assign to 'x' because it is a read-only property.
```

## Class

Class menggabungkan data dengan method yang bekerja di atasnya, dan bisa menegakkan aturan di constructor-nya. Field dideklarasikan dengan tipe. **Parameter property** (`constructor(private balance: number)`) mendeklarasikan sekaligus mengisi field dalam satu langkah.

```typescript run
class Account {
  readonly owner: string;
  private balance: number;

  constructor(owner: string, balance = 0) {
    if (balance < 0) throw new Error("balance cannot be negative");
    this.owner = owner;
    this.balance = balance;
  }

  deposit(amount: number): void {
    if (amount <= 0) throw new Error("amount must be positive");
    this.balance += amount;
  }

  get current(): number {
    return this.balance;
  }
}

const a = new Account("Nina", 50_000);
a.deposit(25_000);
console.log(a.owner, a.current);
console.log(a);
```
```output
Nina 75000
Account { owner: 'Nina', balance: 75000 }
```

## Pengubah akses

- `public` (bawaan): siapa pun boleh memakainya.
- `protected`: class itu dan subclass-nya.
- `private`: hanya class ini, **diperiksa saat kompilasi saja**; saat berjalan field-nya properti biasa.
- `#nama`: field privat milik JavaScript sendiri, ditegakkan juga saat berjalan.
- `readonly`: boleh diisi di constructor, tidak setelahnya.

`private` cukup untuk sebagian besar kode; pakai `#` jika privasinya juga harus berlaku saat berjalan (misalnya di sebuah pustaka).

```typescript run
class Counter {
  #count = 0;
  constructor(public readonly name: string, private step = 1) {}
  tick(): number {
    this.#count += this.step;
    return this.#count;
  }
}
const c = new Counter("visits", 2);
c.tick();
console.log(c.name, c.tick());
```
```output
visits 4
```

```typescript run
class Counter {
  constructor(public readonly name: string, private step = 1) {}
}
const c = new Counter("visits", 2);
console.log(c.step);
```
```output
main.ts:5:15 - error TS2341: Property 'step' is private and only accessible within class 'Counter'.
```

## Pewarisan dan abstract class

`extends` membangun di atas class lain; `super(...)` memanggil constructor-nya dan `override` menandai method yang menggantikan milik induknya (pemeriksa lalu protes jika induknya tidak punya method itu). Class `abstract` tidak bisa dibuat langsung dan bisa mendeklarasikan method yang wajib disediakan subclass.

```typescript run
abstract class Shape {
  constructor(readonly name: string) {}
  abstract area(): number;
  describe(): string {
    return `${this.name} with area ${this.area().toFixed(2)}`;
  }
}

class Circle extends Shape {
  constructor(private radius: number) {
    super("circle");
  }
  area(): number {
    return Math.PI * this.radius ** 2;
  }
}

class Square extends Shape {
  constructor(private side: number) {
    super("square");
  }
  area(): number {
    return this.side ** 2;
  }
  override describe(): string {
    return `${super.describe()} (side ${this.side})`;
  }
}

const shapes: Shape[] = [new Circle(1), new Square(3)];
for (const s of shapes) console.log(s.describe());
```
```output
circle with area 3.14
square with area 9.00 (side 3)
```

## Anggota static

Field dan method `static` milik class itu sendiri, bukan milik instance: penghitung yang dipakai bersama semua objek, atau fungsi pabrik seperti `Temperature.fromFahrenheit`.

```typescript run
class Temperature {
  static created = 0;
  private constructor(readonly celsius: number) {
    Temperature.created++;
  }
  static fromCelsius(c: number): Temperature {
    return new Temperature(c);
  }
  static fromFahrenheit(f: number): Temperature {
    return new Temperature(((f - 32) * 5) / 9);
  }
  toString(): string {
    return `${this.celsius.toFixed(1)}°C`;
  }
}
const temps = [Temperature.fromCelsius(30), Temperature.fromFahrenheit(98.6)];
console.log(temps.join(", "), Temperature.created);
```
```output
30.0°C, 37.0°C 2
```

`private constructor` memaksa pemanggil memakai method pabrik. `toString` adalah yang dipanggil `join` dan template literal untuk mengubah objek menjadi teks.

<!-- quiz -->
1. Apakah `{ x: 1, y: 2, label: "P" }` cocok dengan tipe `{ x: number; y: number }` ketika dioper dari variabel?
   - [ ] Tidak, properti tambahan tidak pernah diizinkan
   - [x] Ya, pengetikannya struktural: ia punya properti yang dibutuhkan
   - [ ] Hanya dengan cast
   > Properti berlebih hanya ditandai untuk object literal yang ditulis langsung di tempat.
2. Apa perbedaan `private x` dan `#x`?
   - [ ] Tidak ada
   - [x] `private` diperiksa hanya saat kompilasi; `#x` juga privat saat berjalan
   - [ ] `#x` publik
   > Field `#` adalah fitur JavaScript.
3. Apa yang dilakukan `constructor(private side: number) {}`?
   - [x] Mendeklarasikan field privat `side` dan mengisinya dengan argumen
   - [ ] Tidak ada; isinya kosong
   - [ ] Membuat constructor-nya privat
   > Singkatan ini disebut parameter property.
4. Apa yang tidak bisa dilakukan dengan abstract class?
   - [ ] Mewarisinya
   - [x] Membuatnya langsung dengan `new`
   - [ ] Memberinya method biasa
   > Subclass yang mengimplementasikan method abstraknya bisa dibuat.
<!-- /quiz -->
