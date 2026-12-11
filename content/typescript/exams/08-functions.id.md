---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Signature mana yang punya parameter kedua opsional?
   - [ ] `f(a: number, b: number)`
   - [x] `f(a: number, b?: number)`
   - [ ] `f(a?: number, b: number)`
   > Parameter opsional harus setelah parameter wajib.
2. Apa itu tipe `(n: number) => string`?
   - [ ] Pemanggilan arrow function
   - [x] Tipe fungsi dari number ke string
   - [ ] Sebuah generic
   > Tipe fungsi memakai notasi panah.
3. Apa yang membuat `count` tetap hidup setelah `makeCounter()` selesai?
   - [ ] Variabel global
   - [x] Closure dari fungsi yang dikembalikan
   - [ ] `static`
   > Fungsi dalam menyimpan variabel di sekitarnya.
<!-- /quiz -->

<!-- task -->
## Memformat dengan fungsi

Baris pertama menyebut format (`rupiah`, `percent`, atau `plain`), baris-baris berikutnya berisi angka. Tulis tiga fungsi bertipe `Formatter = (n: number) => string` dan `formatAll(values, f)`. Rupiah: `Rp` + angka dengan titik ribuan (`id-ID`), percent: angka × 100 tanpa desimal ditambah `%`, plain: angka apa adanya. Cetak satu nilai terformat per baris.

```typescript starter
type Formatter = (n: number) => string;

const formats: Record<string, Formatter> = {
  // tulis kodemu di sini
};

function formatAll(values: number[], f: Formatter): string[] {
  return [];
}

const name = prompt() ?? "plain";
const values: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) values.push(Number(line));
for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
```

```typescript solution
type Formatter = (n: number) => string;

const formats: Record<string, Formatter> = {
  rupiah: (n) => "Rp" + n.toLocaleString("id-ID"),
  percent: (n) => `${(n * 100).toFixed(0)}%`,
  plain: (n) => String(n),
};

function formatAll(values: number[], f: Formatter): string[] {
  return values.map((v) => f(v));
}

const name = prompt() ?? "plain";
const values: number[] = [];
let line: string | null;
while ((line = prompt()) !== null) values.push(Number(line));
for (const s of formatAll(values, formats[name] ?? String)) console.log(s);
```

```tests
in:
rupiah
15000
1250000
out:
Rp15.000
Rp1.250.000
---
in:
percent
0.25
1
out:
25%
100%
---
in:
plain
3.5
out:
3.5
```

<!-- explain -->
**Teori.** Tipe fungsi menamai sebuah "bentuk" fungsi; fungsi apa pun dengan bentuk itu cocok. Di dalam objek, arrow mendapat tipe parameternya dari `Formatter`, jadi `n` tidak butuh anotasi.

**Praktik.** `formatAll` menerima formatter sebagai parameter, sehingga tetap bisa dipakai ulang. Tulis `values.map((v) => f(v))` daripada `values.map(f)`, karena `map` juga mengoper indeks dan array-nya.
<!-- /task -->

<!-- task -->
## Total berjalan

Tulis `makeAccount(start = 0)` yang mengembalikan objek dengan `deposit(n)`, `withdraw(n)`, dan `balance()`. `withdraw` mengembalikan `false` (dan tidak mengubah apa pun) ketika saldonya kurang. Baris input pertama adalah saldo awal; setiap baris berikutnya `d <n>` atau `w <n>`. Setelah setiap perintah cetak saldonya, atau `refused` untuk penarikan yang ditolak.

```typescript starter
type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

function makeAccount(start = 0): Account {
  // tulis kodemu di sini
  return { deposit: () => {}, withdraw: () => false, balance: () => 0 };
}

const account = makeAccount(Number(prompt()));
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, amount] = line.split(" ");
  if (cmd === "d") {
    account.deposit(Number(amount));
    console.log(account.balance());
  } else if (!account.withdraw(Number(amount))) console.log("refused");
  else console.log(account.balance());
}
```

```typescript solution
type Account = { deposit(n: number): void; withdraw(n: number): boolean; balance(): number };

function makeAccount(start = 0): Account {
  let balance = start;
  return {
    deposit(n) { balance += n; },
    withdraw(n) {
      if (n > balance) return false;
      balance -= n;
      return true;
    },
    balance: () => balance,
  };
}

const account = makeAccount(Number(prompt()));
let line: string | null;
while ((line = prompt()) !== null) {
  const [cmd, amount] = line.split(" ");
  if (cmd === "d") {
    account.deposit(Number(amount));
    console.log(account.balance());
  } else if (!account.withdraw(Number(amount))) console.log("refused");
  else console.log(account.balance());
}
```

```tests
in:
100
d 50
w 30
out:
150
120
---
in:
0
w 1
d 5
w 5
out:
refused
5
0
---
in:
10
w 10
w 1
out:
0
refused
```

<!-- explain -->
**Teori.** `balance` hidup di dalam closure dari method-method yang dikembalikan: tidak ada yang di luar bisa mengubahnya kecuali lewat `deposit` dan `withdraw`, yang merupakan enkapsulasi sungguhan tanpa class.

**Praktik.** Periksa sebelum mengubah keadaan, agar penarikan yang ditolak tidak mengubah saldo. Tipe `Account` mendokumentasikan bentuk objeknya dan memeriksa setiap method yang kamu kembalikan.
<!-- /task -->
