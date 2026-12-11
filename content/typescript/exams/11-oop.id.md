---
title: Ujian: Class, struct, dan objek
---

<!-- quiz -->
1. Anggota mana yang hanya bisa diisi di constructor?
   - [x] `readonly`
   - [ ] `static`
   - [ ] `protected`
   > Setelah konstruksi ia tidak bisa diberi nilai baru.
2. Apa yang ditambahkan `override` pada sebuah method?
   - [ ] Membuatnya privat
   - [x] Pemeriksaan bahwa induknya memang punya method itu
   - [ ] Membuatnya static
   > Override yang salah ketik menjadi error.
3. Siapa yang bisa memanggil `private constructor`?
   - [ ] Siapa saja
   - [x] Hanya kode di dalam class, seperti factory static
   - [ ] Hanya subclass
   > Ia memaksa pemakaian method pabrik.
<!-- /quiz -->

<!-- task -->
## Class rekening bank

Implementasikan class `Account` dengan `readonly owner`, saldo privat, `deposit(n)` dan `withdraw(n)` yang melempar `Error` dengan pesan `amount must be positive` untuk `n <= 0` dan `insufficient funds` ketika saldonya kurang, serta getter `balance`. Input: baris pertama pemiliknya, lalu perintah `d n` / `w n`. Cetak saldo setelah setiap perintah, atau `error: <pesan>`.

```typescript starter
class Account {
  // tulis kodemu di sini
  constructor(readonly owner: string) {}
  deposit(n: number): void {}
  withdraw(n: number): void {}
  get balance(): number {
    return 0;
  }
}

const acc = new Account(prompt() ?? "");
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, n] = line.split(" ");
  try {
    if (cmd === "d") acc.deposit(Number(n));
    else acc.withdraw(Number(n));
    console.log(`${acc.owner}: ${acc.balance}`);
  } catch (e) {
    console.log(`error: ${(e as Error).message}`);
  }
}
```

```typescript solution
class Account {
  #balance = 0;
  constructor(readonly owner: string) {}
  deposit(n: number): void {
    if (n <= 0) throw new Error("amount must be positive");
    this.#balance += n;
  }
  withdraw(n: number): void {
    if (n <= 0) throw new Error("amount must be positive");
    if (n > this.#balance) throw new Error("insufficient funds");
    this.#balance -= n;
  }
  get balance(): number {
    return this.#balance;
  }
}

const acc = new Account(prompt() ?? "");
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, n] = line.split(" ");
  try {
    if (cmd === "d") acc.deposit(Number(n));
    else acc.withdraw(Number(n));
    console.log(`${acc.owner}: ${acc.balance}`);
  } catch (e) {
    console.log(`error: ${(e as Error).message}`);
  }
}
```

```tests
in:
Nina
d 100
w 30
out:
Nina: 100
Nina: 70
---
in:
Budi
w 5
d -1
d 5
w 5
out:
error: insufficient funds
error: amount must be positive
Budi: 5
Budi: 0
---
in:
X
d 0
out:
error: amount must be positive
```

<!-- explain -->
**Teori.** Class menjaga invariannya (saldo tidak pernah negatif) di satu tempat: setiap perubahan lewat method yang memvalidasi lebih dulu. Getter memperlihatkan nilainya tanpa mengizinkan penugasan.

**Praktik.** Field privat (`#balance` atau `private balance`) mencegah kode luar melewati pemeriksaan. Validasi nominal sebelum saldo, agar pesan error sesuai urutan aturannya.
<!-- /task -->

<!-- task -->
## Karyawan dan gaji

Buat abstract class `Employee` dengan `name` dan `pay(): number` yang abstrak, serta subclass `Salaried(name, monthly)` dan `Hourly(name, rate, hours)` dengan jam di atas 160 dibayar 1,5×. Setiap baris berisi `s nama bulanan` atau `h nama tarif jam`. Cetak `nama: gaji` untuk masing-masing, lalu `total: <jumlah>`.

```typescript starter
abstract class Employee {
  constructor(readonly name: string) {}
  abstract pay(): number;
}
// tulis kodemu di sini

const staff: Employee[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [kind, name, a, b] = line.split(" ");
}
```

```typescript solution
abstract class Employee {
  constructor(readonly name: string) {}
  abstract pay(): number;
}
class Salaried extends Employee {
  constructor(name: string, private monthly: number) {
    super(name);
  }
  pay(): number {
    return this.monthly;
  }
}
class Hourly extends Employee {
  constructor(name: string, private rate: number, private hours: number) {
    super(name);
  }
  pay(): number {
    const extra = Math.max(0, this.hours - 160);
    return this.rate * (this.hours - extra) + this.rate * 1.5 * extra;
  }
}

const staff: Employee[] = [];
let line: string | null;
while ((line = prompt()) !== null) {
  const [kind, name, a, b] = line.split(" ");
  staff.push(kind === "s" ? new Salaried(name, Number(a)) : new Hourly(name, Number(a), Number(b)));
}
for (const e of staff) console.log(`${e.name}: ${e.pay()}`);
console.log(`total: ${staff.reduce((sum, e) => sum + e.pay(), 0)}`);
```

```tests
in:
s Ana 8000000
h Budi 50000 100
out:
Ana: 8000000
Budi: 5000000
total: 13000000
---
in:
h Cici 40000 170
out:
Cici: 7000000
total: 7000000
---
in:
s A 1
s B 2
h C 10 160
out:
A: 1
B: 2
C: 1600
total: 1603
```

<!-- explain -->
**Teori.** Abstract class menetapkan bentuk yang wajib dimiliki setiap karyawan; setiap subclass menyediakan `pay`-nya sendiri. Kode yang bekerja dengan `Employee[]` memanggil `pay()` tanpa tahu class konkretnya (polimorfisme).

**Praktik.** Parameter property (`private monthly: number`) mendeklarasikan dan mengisi field langsung di signature constructor; `super(name)` harus dipanggil sebelum `this` dipakai. Lembur adalah jam di atas 160, tidak pernah negatif.
<!-- /task -->
