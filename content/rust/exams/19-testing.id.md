---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Perintah mana yang menjalankan tes di proyek Cargo?
   - [ ] `cargo run`
   - [x] `cargo test`
   - [ ] Hanya `rustc --test`
   > Ia juga mengompilasi kode cfg(test).
2. Apa arti `#[should_panic]` pada sebuah tes?
   - [x] Tes lulus hanya jika kodenya panic
   - [ ] Panic diabaikan
   - [ ] Tesnya dilewati
   > Tambahkan `expected = "…"` untuk memeriksa pesannya.
3. Apa yang sebaiknya pertama diperiksa tes untuk fungsi yang membagi tagihan?
   - [ ] Hanya kasus biasa
   - [x] Kasus biasa ditambah kasus tepi seperti nol orang dan sisa bagi
   - [ ] Tidak ada, compiler sudah memeriksa
   > Bug bersembunyi di tepi.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`split_bill(total, people)` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak, sehingga jumlah bagian selalu sama dengan total; dengan 0 orang ia mengembalikan error. Starter berisi versi yang bermasalah dan runner tes kecil. Perbaiki fungsinya agar setiap tes di runner lulus; lalu, untuk setiap baris masukan `total orang`, cetak bagian-bagiannya digabung spasi atau `error: no people`. Laporan runner harus tetap menjadi baris output pertama.

```rust starter
use std::io;

fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
    // tulis kodemu di sini
    Ok(vec![total / people; people as usize])
}

fn run_tests() -> String {
    let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
        (100, 4, Ok(vec![25, 25, 25, 25])),
        (10, 3, Ok(vec![4, 3, 3])),
        (5, 0, Err("no people".to_string())),
    ];
    let mut passed = 0;
    for (total, people, expected) in &cases {
        if split_bill(*total, *people) == *expected {
            passed += 1;
        }
    }
    format!("tests {passed}/{}", cases.len())
}

fn main() {
    println!("{}", run_tests());
    let input = io::read_to_string(io::stdin()).unwrap();
    println!("{}", input.lines().count());
}
```

```rust solution
use std::io;

fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
    if people == 0 {
        return Err("no people".to_string());
    }
    let base = total / people;
    let extra = total % people;
    Ok((0..people).map(|i| base + u64::from(i < extra)).collect())
}

fn run_tests() -> String {
    let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
        (100, 4, Ok(vec![25, 25, 25, 25])),
        (10, 3, Ok(vec![4, 3, 3])),
        (5, 0, Err("no people".to_string())),
    ];
    let mut passed = 0;
    for (total, people, expected) in &cases {
        if split_bill(*total, *people) == *expected {
            passed += 1;
        }
    }
    format!("tests {passed}/{}", cases.len())
}

fn main() {
    println!("{}", run_tests());
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let (t, p) = line.split_once(' ').unwrap();
        match split_bill(t.parse().unwrap(), p.trim().parse().unwrap()) {
            Ok(shares) => println!(
                "{}",
                shares
                    .iter()
                    .map(|s| s.to_string())
                    .collect::<Vec<_>>()
                    .join(" ")
            ),
            Err(e) => println!("error: {e}"),
        }
    }
}
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia panic karena pembagian dengan nol, seperti yang terlihat saat starter dijalankan. Tes-tesnya mengodekan kedua aturan: jumlah bagian sama dengan total, dan nol orang adalah error. `u64::from(i < extra)` mengubah `true` menjadi 1, memberi sisa bagi kepada orang-orang pertama.

**Praktik.** Tulis kasus tepi sebagai tes sebelum memperbaiki: ketika laporannya berbunyi `tests 3/3`, fungsinya sudah sesuai spesifikasi.
<!-- /task -->

<!-- task -->
## Fungsi bantu assert

Tulis `fn check(name: &str, got: i64, want: i64) -> bool` yang mencetak `ok <nama>` ketika sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan mengembalikan apakah lulus. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat. Evaluasi ekspresinya, panggil `check`, dan akhiri dengan `<lulus> passed, <gagal> failed`.

```rust starter
use std::io;

fn check(name: &str, got: i64, want: i64) -> bool {
    // tulis kodemu di sini
    got == want
}

fn eval(expr: &str) -> i64 {
    0
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        check(p[0], eval(p[1]), p[2].parse().unwrap());
    }
}
```

```rust solution
use std::io;

fn check(name: &str, got: i64, want: i64) -> bool {
    if got == want {
        println!("ok {name}");
        true
    } else {
        println!("FAIL {name}: got {got}, want {want}");
        false
    }
}

fn eval(expr: &str) -> i64 {
    let pos = expr[1..].find(['+', '-', '*']).map(|i| i + 1).unwrap();
    let a: i64 = expr[..pos].parse().unwrap();
    let b: i64 = expr[pos + 1..].parse().unwrap();
    match &expr[pos..pos + 1] {
        "+" => a + b,
        "-" => a - b,
        _ => a * b,
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let (mut passed, mut failed) = (0, 0);
    for line in input.lines() {
        let p: Vec<&str> = line.split_whitespace().collect();
        if check(p[0], eval(p[1]), p[2].parse().unwrap()) {
            passed += 1;
        } else {
            failed += 1;
        }
    }
    println!("{passed} passed, {failed} failed");
}
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** Inilah yang dilakukan `assert_eq!`, minus panic-nya: membandingkan, melaporkan kedua nilai saat gagal, dan membiarkan pemanggil menghitung hasilnya. Menampilkan `got` dan `want` berdampingan membuat tes yang gagal cepat didiagnosis. Mencari operator mulai dari indeks 1 membuat angka pertama boleh negatif.

**Praktik.** `i64` menampung 100000 × 100000 = 10¹⁰, yang membuat `i32` overflow.
<!-- /task -->
