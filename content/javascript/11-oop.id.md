---
title: Class, struct, dan objek
level: intermediate
minutes: 35
summary: Class dengan constructor dan method, getter dan setter, field privat, anggota static, pewarisan dengan extends dan super, serta prototype di baliknya.
---

## Class adalah cetak biru

**Class** menjelaskan data (field) dan perilaku (method) dari satu jenis objek. `new` membuat **instance** dan menjalankan `constructor`; di dalam method, `this` adalah objek tempat method itu dipanggil.

<!-- diagram: class-instances -->

```javascript run
class Rekening {
  constructor(pemilik, saldo = 0) {
    this.pemilik = pemilik;
    this.saldo = saldo;
  }
  setor(jumlah) {
    this.saldo += jumlah;
    return this;
  }
  keterangan() {
    return `${this.pemilik}: ${this.saldo.toLocaleString("en-US")}`;
  }
}
const a = new Rekening("Nina", 50000);
const b = new Rekening("Omar");
a.setor(25000);
console.log(a.keterangan());
console.log(b.keterangan(), b instanceof Rekening);
console.log(a);
```
```output
Nina: 75,000
Omar: 0 true
Rekening { pemilik: 'Nina', saldo: 75000 }
```

Mengembalikan `this` dari method memungkinkan rangkaian panggilan (`a.setor(5).setor(10)`).

## Field privat, getter, dan setter

Field yang namanya diawali `#` benar-benar privat: kode di luar class tidak bisa membacanya. **Getter** tampak seperti properti tetapi menjalankan kode; **setter** bisa memvalidasi penugasan.

```javascript run
class Temperature {
  #celsius = 0;
  static #count = 0;
  constructor(c) {
    this.celsius = c;
    Temperature.#count++;
  }
  get celsius() {
    return this.#celsius;
  }
  set celsius(value) {
    if (value < -273.15) throw new RangeError("below absolute zero");
    this.#celsius = value;
  }
  get fahrenheit() {
    return this.#celsius * 9 / 5 + 32;
  }
  static get created() {
    return Temperature.#count;
  }
}
const t = new Temperature(25);
t.celsius = 30;
console.log(t.celsius, t.fahrenheit, Temperature.created);
console.log(Object.keys(t), t.secret);
t.celsius = -300;
```
```output
30 86 1
[] undefined
RangeError: below absolute zero
    at main.js:12:32
```

Anggota `static` milik class itu sendiri, bukan milik instance. Baris terakhir menunjukkan setter yang menolak nilai yang salah.

## Pewarisan

`extends` membuat subclass yang mewarisi method. Constructor subclass wajib memanggil `super(...)` sebelum memakai `this`, dan sebuah method bisa memanggil versi induknya dengan `super.method()`.

```javascript run
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    return `${this.name} makes a sound`;
  }
  toString() {
    return `${this.constructor.name}(${this.name})`;
  }
}
class Dog extends Animal {
  constructor(name, breed) {
    super(name);
    this.breed = breed;
  }
  speak() {
    return `${super.speak()}: woof`;
  }
}
const pets = [new Animal("Generic"), new Dog("Rex", "corgi")];
for (const p of pets) console.log(p.speak(), String(p));
console.log(pets[1] instanceof Animal, Object.getPrototypeOf(Dog) === Animal);
```
```output
Generic makes a sound Animal(Generic)
Rex makes a sound: woof Dog(Rex)
true true
```

## Prototype di baliknya

Class adalah sintaks di atas **prototype**: setiap objek punya tautan tersembunyi ke objek lain, dan properti yang tidak ditemukan di objek dicari di sepanjang rantai itu. Method disimpan sekali di prototype dan dipakai bersama oleh semua instance.

```javascript run
class Point {
  constructor(x, y) {
    this.x = x;
    this.y = y;
  }
  length() {
    return Math.hypot(this.x, this.y);
  }
}
const p = new Point(3, 4);
const q = new Point(6, 8);
console.log(Object.keys(p), p.length(), q.length());
console.log(p.length === q.length, Object.getPrototypeOf(p) === Point.prototype);
console.log(Object.hasOwn(p, "length"), "length" in p);
```
```output
[ 'x', 'y' ] 5 10
true true
false true
```

Untuk data sederhana kamu tidak selalu butuh class: objek literal `{ x: 3, y: 4 }` dan beberapa fungsi sering sudah cukup. Pakai class ketika objek membawa perilaku dan aturan (seperti "tidak pernah di bawah nol mutlak").

<!-- quiz -->
1. Apa yang wajib dilakukan constructor subclass sebelum memakai `this`?
   - [ ] Tidak ada
   - [x] Memanggil `super(...)`
   - [ ] Memanggil `new`
   > Sampai constructor induk berjalan, `this` belum ada dan memakainya melempar `ReferenceError`.
2. Di mana method yang didefinisikan di class disimpan?
   - [ ] Disalin ke setiap instance
   - [x] Sekali, di prototype, dipakai bersama semua instance
   - [ ] Di variabel global
   > `p.length === q.length` bernilai true karena keduanya membaca fungsi yang sama dari `Point.prototype`.
3. Apa yang membuat sebuah field privat?
   - [ ] Nama diawali `_`
   - [x] Nama diawali `#`
   - [ ] Mendeklarasikannya dengan `const`
   > `_name` hanya kebiasaan; `#name` ditegakkan oleh bahasa.
4. Apa yang bisa ditulis berkat getter?
   - [x] `t.fahrenheit` tanpa kurung, sambil menjalankan kode
   - [ ] Loop yang lebih cepat
   - [ ] Hanya method privat
   > Getter menghitung nilai saat diakses, sehingga tidak pernah basi.
<!-- /quiz -->
