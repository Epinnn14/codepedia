---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Apa yang dilakukan `new`?
   - [ ] Menyalin class
   - [x] Membuat objek lalu menjalankan constructor dengan `this` terikat padanya
   - [ ] Meng-import modul
   > Memanggil class tanpa `new` melempar `TypeError`.
2. Di mana method sebuah class disimpan?
   - [x] Di prototype, dipakai bersama semua instance
   - [ ] Disalin ke setiap instance
   - [ ] Di tabel global
   > Itulah sebabnya `a.deposit === b.deposit` bernilai true.
3. Field mana yang benar-benar privat?
   - [ ] `this._balance`
   - [x] `this.#balance`
   - [ ] `private balance`
   > Field `#` ditegakkan oleh bahasa; `_` hanya kebiasaan.
4. Apa yang dipanggil `super.speak()`?
   - [x] `speak` milik class induk
   - [ ] Method yang sama lagi
   - [ ] Method static
   > Ini membuat method yang menimpa bisa memperluas perilaku induknya.
<!-- /quiz -->

<!-- task -->
## Rekening bank

Lengkapi class `Account`: `deposit(amount)` menambah uang; `withdraw(amount)` menguranginya tetapi harus melempar `Error` jika saldo tidak cukup. Program membaca perintah sampai input habis (`deposit 100`, `withdraw 30`, `balance`) lalu mencetak saldo untuk `balance` dan `refused` ketika penarikan gagal.

```javascript starter
class Account {
  #balance = 0;
  get balance() {
    return this.#balance;
  }
  deposit(amount) {
    // tulis kodemu di sini
  }
  withdraw(amount) {}
}

const acc = new Account();
let line;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "deposit") acc.deposit(Number(arg));
  else if (cmd === "withdraw") {
    try {
      acc.withdraw(Number(arg));
    } catch {
      console.log("refused");
    }
  } else if (cmd === "balance") console.log(acc.balance);
}
```

```javascript solution
class Account {
  #balance = 0;
  get balance() {
    return this.#balance;
  }
  deposit(amount) {
    this.#balance += amount;
  }
  withdraw(amount) {
    if (amount > this.#balance) throw new Error("insufficient funds");
    this.#balance -= amount;
  }
}

const acc = new Account();
let line;
while ((line = prompt()) !== null) {
  const [cmd, arg] = line.split(" ");
  if (cmd === "deposit") acc.deposit(Number(arg));
  else if (cmd === "withdraw") {
    try {
      acc.withdraw(Number(arg));
    } catch {
      console.log("refused");
    }
  } else if (cmd === "balance") console.log(acc.balance);
}
```

```tests
in:
deposit 100
withdraw 30
balance
out:
70
---
in:
withdraw 5
balance
out:
refused
0
---
in:
deposit 50
withdraw 50
balance
withdraw 1
out:
0
refused
---
in:
balance
deposit 7
deposit 8
balance
out:
0
15
```

<!-- explain -->
**Teori.** Field privat (`#balance`) hanya bisa diubah lewat method class, sehingga aturan "tidak pernah di bawah nol" berada di satu tempat. Getter memperlihatkan nilainya secara hanya-baca.

**Praktik.** Periksa sebelum mengurangi, agar penarikan yang ditolak tidak mengubah saldo. Melempar error membuat pemanggil yang memutuskan cara melaporkan masalahnya.
<!-- /task -->

<!-- task -->
## Persegi-persegi panjang

Tulis class `Rectangle` dengan `width`, `height`, `area()`, `perimeter()`, dan `toString()` yang mengembalikan `Rectangle(WxH)`. Baca baris `lebar tinggi` sampai input habis lalu cetak setiap persegi panjang sebagai `Rectangle(WxH) area=A perimeter=P`, diurutkan menurut luas dari terbesar ke terkecil (urutan input jika seri).

```javascript starter
class Rectangle {
  // tulis kodemu di sini
}

const shapes = [];
let line;
while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
  console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
}
```

```javascript solution
class Rectangle {
  constructor(width, height) {
    this.width = width;
    this.height = height;
  }
  area() {
    return this.width * this.height;
  }
  perimeter() {
    return 2 * (this.width + this.height);
  }
  toString() {
    return `Rectangle(${this.width}x${this.height})`;
  }
}

const shapes = [];
let line;
while ((line = prompt()) !== null) shapes.push(new Rectangle(...line.split(" ").map(Number)));
for (const r of shapes.toSorted((a, b) => b.area() - a.area())) {
  console.log(`${r} area=${r.area()} perimeter=${r.perimeter()}`);
}
```

```tests
in:
2 3
5 5
out:
Rectangle(5x5) area=25 perimeter=20
Rectangle(2x3) area=6 perimeter=10
---
in:
1 1
out:
Rectangle(1x1) area=1 perimeter=4
---
in:
2 6
3 4
10 1
out:
Rectangle(2x6) area=12 perimeter=16
Rectangle(3x4) area=12 perimeter=14
Rectangle(10x1) area=10 perimeter=22
```

<!-- explain -->
**Teori.** Template literal memanggil `toString()` pada objek, jadi `${r}` mencetak `Rectangle(5x5)`. Pengurutan di JavaScript stabil: luas yang sama tetap pada urutan input.

**Praktik.** Hitung `area()` dari field alih-alih menyimpannya, agar tidak pernah basi. `new Rectangle(...nums)` menyebar kedua angka ke parameter constructor.
<!-- /task -->
