---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Apa yang dilakukan `fs::write("a.txt", s)` ketika a.txt sudah ada?
   - [ ] Menambahkan di akhir
   - [x] Mengganti isinya
   - [ ] Mengembalikan error
   > Pakai OpenOptions dengan append(true) untuk menambahkan.
2. Apa yang dihasilkan `BufReader::lines()`?
   - [ ] `String` beserta newline
   - [x] `io::Result<String>` tanpa newline
   - [ ] Byte
   > Setiap pembacaan bisa gagal, jadi setiap baris adalah Result.
3. Nilai mana yang membedakan file yang tidak ada dari error IO lain?
   - [x] `e.kind() == ErrorKind::NotFound`
   - [ ] Teks pesannya
   - [ ] Nomor barisnya
   > Kind stabil di semua sistem.
<!-- /quiz -->

<!-- task -->
## Simpan dan muat ulang catatan

Tulis setiap baris masukan yang tidak kosong, setelah di-trim, ke `notes.txt`, satu per baris, dengan nomor `<n>. <teks>`. Lalu tambahkan baris terakhir `(<jumlah> notes)` memakai `OpenOptions`. Terakhir baca file itu kembali lalu cetak apa adanya.

```rust starter
use std::fs;
use std::io;

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    // tulis kodemu di sini
    print!("{}", fs::read_to_string("notes.txt").unwrap_or_default());
    Ok(())
}
```

```rust solution
use std::fs::{self, OpenOptions};
use std::io::{self, Write};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    let notes: Vec<&str> = input
        .lines()
        .map(str::trim)
        .filter(|l| !l.is_empty())
        .collect();
    let mut text = String::new();
    for (i, note) in notes.iter().enumerate() {
        text += &format!("{}. {}\n", i + 1, note);
    }
    fs::write("notes.txt", text)?;
    let mut file = OpenOptions::new().append(true).open("notes.txt")?;
    writeln!(file, "({} notes)", notes.len())?;
    print!("{}", fs::read_to_string("notes.txt")?);
    Ok(())
}
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Teori.** `fs::write` membuat atau mengganti file, jadi menjalankan program dua kali memberi hasil yang sama. `OpenOptions::new().append(true)` membuka file yang sudah ada untuk menambahkan di akhir, dan `writeln!` bisa dipakai pada `Write` apa pun. Mengembalikan `io::Result<()>` dari `main` membuat `?` menangani setiap langkah IO.

**Praktik.** Menyaring baris kosong sebelum memberi nomor menjaga nomornya tetap berurutan.
<!-- /task -->

<!-- task -->
## Ringkasan CSV

Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali baris demi baris dengan `BufReader`, lewati header-nya. Baris yang tidak punya dua field atau suhunya bukan angka dihitung sebagai buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.

```rust starter
use std::fs::{self, File};
use std::io::{self, BufRead, BufReader};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    fs::write("temps.csv", input)?;
    let reader = BufReader::new(File::open("temps.csv")?);
    for line in reader.lines().skip(1) {
        let line = line?;
        // tulis kodemu di sini
        println!("{line}");
    }
    Ok(())
}
```

```rust solution
use std::collections::BTreeMap;
use std::fs::{self, File};
use std::io::{self, BufRead, BufReader};

fn main() -> io::Result<()> {
    let input = io::read_to_string(io::stdin())?;
    fs::write("temps.csv", input)?;
    let reader = BufReader::new(File::open("temps.csv")?);
    let mut sums: BTreeMap<String, (f64, u32)> = BTreeMap::new();
    let mut bad = 0;
    for line in reader.lines().skip(1) {
        let line = line?;
        let fields: Vec<&str> = line.split(',').map(str::trim).collect();
        match fields[..] {
            [city, temp] => match temp.parse::<f64>() {
                Ok(t) => {
                    let e = sums.entry(city.to_string()).or_insert((0.0, 0));
                    e.0 += t;
                    e.1 += 1;
                }
                Err(_) => bad += 1,
            },
            _ => bad += 1,
        }
    }
    for (city, (sum, n)) in &sums {
        println!("{city} avg {:.1}", sum / *n as f64);
    }
    println!("bad lines: {bad}");
    Ok(())
}
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.5
out:
Bandung avg 24.0
Jakarta avg 32.2
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Teori.** `BufReader::lines()` membaca file per blok dan menghasilkan satu `io::Result<String>` per baris, sehingga `?` menangani error pembacaan. `skip(1)` membuang header. Mencocokkan slice field dengan `[city, temp]` menerima tepat dua field; selain itu baris buruk. `BTreeMap` berisi (jumlah, banyaknya) membangun rata-rata dan menjaga kota tetap terurut.

**Praktik.** 32,25 tercetak sebagai `32.2`: Rust membulatkan nilai binernya, dan 32,25 tepat berada di tengah, yang dibulatkan ke genap.
<!-- /task -->
