---
title: Proyek mini: buku kas dengan undo
---

Program lengkap yang memakai isi bab-bab Mahir: fungsi sebagai nilai, referensi dan salinan, serta menjaga data tetap benar saat ada yang gagal. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku kas dengan undo

Kelola rekening sebuah toko kecil dan jawab perintah, satu per baris (baris kosong diabaikan). Setiap rekening adalah list perubahan bertanda; saldonya adalah jumlah semua perubahan itu.

**Perintah.**

- `open <nama> <jumlah>` membuka rekening dengan perubahan pertama `+jumlah`.
- `deposit <nama> <jumlah>` menambahkan `+jumlah`; `withdraw <nama> <jumlah>` menambahkan `-jumlah`.
- `transfer <dari> <ke> <jumlah>` menambahkan `-jumlah` ke rekening pertama dan `+jumlah` ke rekening kedua.
- `undo` membatalkan perintah terakhir yang mengubah sesuatu dan mencetak `undone <perintah itu>`, kata-katanya digabung dengan satu spasi. Beberapa `undo` berturut-turut mundur lebih jauh.
- `history <nama>` mencetak `<nama>: ` lalu perubahan beserta tandanya, digabung dengan `, `, misalnya `sari: +100, -30, +20`.
- `report` mencetak `<nama> <saldo>` untuk setiap rekening, saldo tertinggi lebih dulu dan saldo yang sama diurutkan menurut abjad, lalu `total <jumlah semua saldo>`. Jika belum ada rekening, cetak `(no accounts)`.

Perintah yang mengubah data (open, deposit, withdraw, transfer) tidak mencetak apa pun. Setelah perintah terakhir, cetak `accounts <banyak rekening>`.

**Error** mencetak satu baris, tidak mengubah apa pun, dan tidak bisa di-undo. Periksa dengan urutan ini:

1. `error: unknown command <kata>`,
2. `error: usage: <perintah dan kata-katanya>` jika banyaknya kata salah, misalnya `usage: transfer <from> <to> <amount>` atau `usage: undo`,
3. `error: bad amount <x>` jika jumlahnya bukan bilangan bulat 1 sampai 999999 yang hanya ditulis dengan angka,
4. `error: account exists <nama>` (open), `error: no account <nama>` (perintah lainnya, nama pertama lebih dulu),
5. `error: same account` jika transfer menyebut rekening yang sama dua kali,
6. `error: insufficient funds <nama>` jika withdraw atau transfer membuat saldo menjadi negatif,
7. `error: nothing to undo`.

Bangun `undo` dari snapshot: sebelum sebuah perintah mengubah apa pun, simpan salinan semua rekening bersama perintahnya, lalu `undo` mengembalikan salinan terakhir. Salinannya harus dalam (salin list-nya juga, bukan hanya map-nya), kalau tidak perubahan berikutnya ikut masuk ke salinan. Pakai alat fungsional bahasamu (map, filter, sum, sort dengan key) untuk `history` dan `report`.

```typescript starter
class LedgerError extends Error {}

type Command = 'open' | 'deposit' | 'withdraw' | 'transfer' | 'undo' | 'history' | 'report';
const USAGE: Record<Command, string> = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE: Record<Command, number> = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };
const isCommand = (w: string): w is Command => Object.hasOwn(USAGE, w);

/** A whole number from 1 to 999999, written with digits only. */
function amount(text: string): number {
  // tulis kodemu di sini
  return 0;
}

type Accounts = Map<string, number[]>; // name -> signed changes

class Ledger {
  accounts: Accounts = new Map();
  undoStack: [string, Accounts][] = []; // command line, accounts before it

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot(): Accounts {
    // tulis kodemu di sini
    return this.accounts;
  }

  balance(name: string): number {
    // tulis kodemu di sini
    return 0;
  }

  ranking(): string[] {
    // tulis kodemu di sini
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger: Ledger, words: string[]): string[] {
  // tulis kodemu di sini
  return [];
}

const ledger = new Ledger();
let raw: string | null;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
```

```typescript solution
class LedgerError extends Error {}

type Command = 'open' | 'deposit' | 'withdraw' | 'transfer' | 'undo' | 'history' | 'report';
const USAGE: Record<Command, string> = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE: Record<Command, number> = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };
const isCommand = (w: string): w is Command => Object.hasOwn(USAGE, w);

/** A whole number from 1 to 999999, written with digits only. */
function amount(text: string): number {
  if (!/^\d{1,6}$/.test(text) || Number(text) < 1) throw new LedgerError(`bad amount ${text}`);
  return Number(text);
}

type Accounts = Map<string, number[]>; // name -> signed changes

class Ledger {
  accounts: Accounts = new Map();
  undoStack: [string, Accounts][] = []; // command line, accounts before it

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot(): Accounts {
    return new Map([...this.accounts].map(([name, changes]) => [name, [...changes]]));
  }

  balance(name: string): number {
    return this.changes(name).reduce((a, b) => a + b, 0);
  }

  changes(name: string): number[] {
    const c = this.accounts.get(name);
    if (!c) throw new LedgerError(`no account ${name}`);
    return c;
  }

  ranking(): string[] {
    return [...this.accounts.keys()].sort((x, y) => this.balance(y) - this.balance(x) || (x < y ? -1 : x > y ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger: Ledger, words: string[]): string[] {
  const [command, ...args] = words;
  if (!isCommand(command)) throw new LedgerError(`unknown command ${command}`);
  if (args.length !== SIZE[command]) throw new LedgerError(`usage: ${USAGE[command]}`);
  const acc = ledger.accounts;
  if (command === 'undo') {
    const last = ledger.undoStack.pop();
    if (!last) throw new LedgerError('nothing to undo');
    ledger.accounts = last[1];
    return [`undone ${last[0]}`];
  }
  if (command === 'history') {
    return [`${args[0]}: ` + ledger.changes(args[0]).map((c) => (c > 0 ? `+${c}` : `${c}`)).join(', ')];
  }
  if (command === 'report') {
    if (!acc.size) return ['(no accounts)'];
    const lines = ledger.ranking().map((n) => `${n} ${ledger.balance(n)}`);
    return [...lines, `total ${[...acc.keys()].reduce((t, n) => t + ledger.balance(n), 0)}`];
  }
  const a = amount(args[args.length - 1]);
  const before = ledger.snapshot();
  if (command === 'open') {
    if (acc.has(args[0])) throw new LedgerError(`account exists ${args[0]}`);
    acc.set(args[0], [a]);
  } else if (command === 'deposit') {
    ledger.changes(args[0]).push(a);
  } else if (command === 'withdraw') {
    const c = ledger.changes(args[0]);
    if (ledger.balance(args[0]) < a) throw new LedgerError(`insufficient funds ${args[0]}`);
    c.push(-a);
  } else {
    const [src, dst] = args;
    const from = ledger.changes(src);
    const to = ledger.changes(dst);
    if (src === dst) throw new LedgerError('same account');
    if (ledger.balance(src) < a) throw new LedgerError(`insufficient funds ${src}`);
    from.push(-a);
    to.push(a);
  }
  ledger.undoStack.push([words.join(' '), before]);
  return [];
}

const ledger = new Ledger();
let raw: string | null;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Teori.** `undo` bisa bekerja karena setiap perubahan didahului snapshot seluruh buku kas, dan snapshot hanya aman jika tidak berbagi apa pun dengan data yang sedang dipakai. Map menyimpan referensi ke list-listnya: menyalin map saja menghasilkan map baru yang menunjuk ke list yang sama, sehingga deposit berikutnya ikut mengubah salinan "lama", dan `undo` mengembalikan keadaan yang sudah berisi perubahan itu. Salinan dalam (deep copy) juga menyalin setiap list. (Di C array berada di dalam struct, jadi menyalin struct sudah merupakan salinan dalam; di PHP array disalin saat di-assign; di Rust `clone` menyalin semua yang dimilikinya.) Ide kedua adalah memeriksa semuanya sebelum mengubah apa pun: transfer yang gagal di tengah jalan akan membuat uang hilang, jadi semua pemeriksaan dijalankan dulu dan kedua perubahan terjadi bersamaan di akhir.

**Praktik.** Ikuti urutan pemeriksaan persis seperti di daftar; tes bergantung padanya, dan itu urutan yang diharapkan pembaca (apakah ini perintah, apakah lengkap, apakah jumlahnya masuk akal, apakah rekeningnya ada, apakah uangnya cukup). Ambil snapshot sebelum perubahan pertama, tetapi simpan ke tumpukan undo hanya setelah perintahnya berhasil, supaya perintah yang gagal tidak pernah bisa di-undo. Saldo adalah `sum` dari perubahan, `history` adalah `map` dari setiap perubahan ke teks bertanda yang digabung dengan `, `, dan peringkat adalah satu pengurutan dengan dua kunci: saldo yang dinegatifkan, lalu nama.
<!-- /task -->
