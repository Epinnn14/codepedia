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

```rust starter
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    // tulis kodemu di sini
    Ok(0)
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        // tulis kodemu di sini
        Accounts::new()
    }

    fn balance(&self, name: &str) -> i64 {
        // tulis kodemu di sini
        0
    }

    fn ranking(&self) -> Vec<String> {
        // tulis kodemu di sini
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    // tulis kodemu di sini
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    let digits = (1..=6).contains(&text.len()) && text.bytes().all(|b| b.is_ascii_digit());
    match text.parse::<i64>() {
        Ok(n) if digits && n >= 1 => Ok(n),
        _ => Err(format!("bad amount {text}")),
    }
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        self.accounts.clone()
    }

    fn balance(&self, name: &str) -> i64 {
        self.accounts[name].iter().sum()
    }

    fn need(&self, name: &str) -> Result<(), String> {
        if self.accounts.contains_key(name) { Ok(()) } else { Err(format!("no account {name}")) }
    }

    fn ranking(&self) -> Vec<String> {
        let mut names: Vec<String> = self.accounts.keys().cloned().collect();
        names.sort_by(|x, y| self.balance(y).cmp(&self.balance(x)).then_with(|| x.cmp(y)));
        names
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    let (command, args) = (words[0], &words[1..]);
    let (help, size) = usage(command).ok_or(format!("unknown command {command}"))?;
    if args.len() != size {
        return Err(format!("usage: {help}"));
    }
    match command {
        "undo" => {
            let (line, before) = ledger.undo.pop().ok_or("nothing to undo")?;
            ledger.accounts = before;
            return Ok(vec![format!("undone {line}")]);
        }
        "history" => {
            ledger.need(args[0])?;
            let parts: Vec<String> = ledger.accounts[args[0]].iter().map(|c| format!("{c:+}")).collect();
            return Ok(vec![format!("{}: {}", args[0], parts.join(", "))]);
        }
        "report" => {
            if ledger.accounts.is_empty() {
                return Ok(vec!["(no accounts)".to_string()]);
            }
            let mut lines: Vec<String> = ledger.ranking().iter().map(|n| format!("{n} {}", ledger.balance(n))).collect();
            let total: i64 = ledger.accounts.keys().map(|n| ledger.balance(n)).sum();
            lines.push(format!("total {total}"));
            return Ok(lines);
        }
        _ => {}
    }
    let a = amount(args[args.len() - 1])?;
    let before = ledger.snapshot();
    match command {
        "open" => {
            if ledger.accounts.contains_key(args[0]) {
                return Err(format!("account exists {}", args[0]));
            }
            ledger.accounts.insert(args[0].to_string(), vec![a]);
        }
        "deposit" => {
            ledger.need(args[0])?;
            ledger.accounts.get_mut(args[0]).unwrap().push(a);
        }
        "withdraw" => {
            ledger.need(args[0])?;
            if ledger.balance(args[0]) < a {
                return Err(format!("insufficient funds {}", args[0]));
            }
            ledger.accounts.get_mut(args[0]).unwrap().push(-a);
        }
        _ => {
            let (src, dst) = (args[0], args[1]);
            ledger.need(src)?;
            ledger.need(dst)?;
            if src == dst {
                return Err("same account".to_string());
            }
            if ledger.balance(src) < a {
                return Err(format!("insufficient funds {src}"));
            }
            ledger.accounts.get_mut(src).unwrap().push(-a);
            ledger.accounts.get_mut(dst).unwrap().push(a);
        }
    }
    ledger.undo.push((words.join(" "), before));
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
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
