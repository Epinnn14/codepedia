---
title: Input dan output
level: beginner
minutes: 20
summary: Memformat dengan println! dan format specifier, membaca baris dari stdin, mengurai dengan aman, membaca sampai input habis, dan menulis ke stderr.
---

## Output

`println!` dan `print!` menulis ke standard output, `eprintln!` ke standard error. Format specifier ditulis di dalam kurung kurawal: `{:>10}` rata kanan dalam 10 karakter, `{:<10}` rata kiri, `{:.2}` menampilkan dua desimal, `{:?}` memakai bentuk Debug, `{:#?}` mencetaknya dengan rapi.

```rust run
fn main() {
    let items = [("Coffee", 18000), ("Croissant", 22500), ("Water", 5000)];
    let mut total = 0;
    for (name, price) in items {
        println!("{name:<10}{price:>8}");
        total += price;
    }
    println!("{:<10}{:>8}", "Total", total);
    println!("{:?}", items[0]);
    println!("{:.1}%", 11.0);
}
```
```output
Coffee       18000
Croissant    22500
Water         5000
Total        45500
("Coffee", 18000)
11.0%
```

## Membaca satu baris

`std::io::stdin().read_line(&mut buffer)` menambahkan baris berikutnya (termasuk karakter baris barunya) ke sebuah `String` dan mengembalikan berapa byte yang dibaca: `0` berarti input sudah habis. Pemanggilannya mengembalikan `Result`, jadi diikuti `.unwrap()` atau `?` (pelajaran 13). Pangkas karakter baris barunya sebelum mengurai.

```rust run stdin="Sari\n24\n"
use std::io;

fn main() {
    let mut name = String::new();
    io::stdin().read_line(&mut name).unwrap();
    let name = name.trim();

    let mut age = String::new();
    io::stdin().read_line(&mut age).unwrap();
    match age.trim().parse::<u32>() {
        Ok(age) => println!("Hi {name}, next year you will be {}", age + 1),
        Err(_) => println!("Hi {name}, '{}' is not an age", age.trim()),
    }
}
```
```output
Hi Sari, next year you will be 25
```

`match` pada `Result` menangani kedua hasil: angka yang sah, atau error untuk lainnya. Shadowing (`let name = name.trim();`) menyimpan satu nama yang rapi untuk teks yang sudah dipangkas.

## Membaca sampai input habis

`io::stdin().lines()` adalah iterator atas semua baris, masing-masing berupa `Result<String>`. Loop berakhir ketika inputnya habis. Untuk kecepatan dengan input besar, `io::stdin().lock()` menghindari penguncian ulang di setiap baris, dan `read_to_string` membaca semuanya sekaligus.

```rust run stdin="4 8 15\n16 23\nforty-two 42\n"
use std::io;

fn main() {
    let mut sum = 0;
    let mut count = 0;
    for line in io::stdin().lines() {
        let line = line.unwrap();
        for word in line.split_whitespace() {
            if let Ok(n) = word.parse::<i64>() {
                sum += n;
                count += 1;
            }
        }
    }
    let average = if count > 0 {
        sum as f64 / count as f64
    } else {
        0.0
    };
    println!("{count} numbers, sum {sum}, average {average:.2}");
}
```
```output
6 numbers, sum 108, average 18.00
```

`if let Ok(n) = …` menjalankan bloknya hanya ketika penguraian berhasil, cara ringkas untuk melewati kata yang salah.

## Melaporkan masalah

`eprintln!` menulis ke standard error, yang tetap terlihat ketika output normal dialihkan ke file. Di halaman ini ia muncul setelah output normal.

```rust run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
use std::io::{self, Read};

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    for line in input.lines() {
        let mut parts = line.split_whitespace();
        let Some(name) = parts.next() else { continue };
        let scores: Result<Vec<u32>, _> = parts.map(|p| p.parse::<u32>()).collect();
        match scores {
            Ok(s) if !s.is_empty() => {
                let avg = s.iter().sum::<u32>() as f64 / s.len() as f64;
                println!("{name}: {avg:.1}");
            }
            _ => eprintln!("skipping {name}: not all scores are numbers"),
        }
    }
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: not all scores are numbers
```

Mengumpulkan iterator berisi `Result` menjadi `Result<Vec<_>, _>` berhenti di error pertama, sehingga satu skor yang salah menolak seluruh baris. `let … else` (Rust 1.65) mengikat sebuah nilai atau meninggalkan putaran loop itu.

<!-- quiz -->
1. Apa yang dikembalikan `read_line` di akhir input?
   - [ ] Error
   - [x] Ok(0)
   - [ ] Ok("")
   > Nol byte terbaca berarti input habis.
2. Mengapa memangkas sebelum mengurai sebuah baris?
   - [x] read_line menyimpan karakter baris baru
   - [ ] Agar cepat
   - [ ] parse butuh huruf besar
   > "42\n" tidak bisa diurai sebagai angka.
3. Macro mana yang menulis ke standard error?
   - [ ] `println!`
   - [x] `eprintln!`
   - [ ] `panic!`
   > Pakai untuk pesan diagnostik.
4. Apa yang dilakukan `{:>10}`?
   - [x] Rata kanan dalam 10 karakter
   - [ ] Menampilkan 10 desimal
   - [ ] Mencetak 10 kali
   > `<` kiri, `^` tengah.
<!-- /quiz -->
