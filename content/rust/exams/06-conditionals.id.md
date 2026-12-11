---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Apakah `if` sebuah ekspresi di Rust?
   - [x] Ya, `let x = if c { 1 } else { 2 };` bisa dipakai
   - [ ] Tidak
   - [ ] Hanya dengan `match`
   > Kedua cabang harus bertipe sama.
2. Apa yang harus dicakup `match` pada bilangan bulat?
   - [ ] Hanya nilai yang kamu pedulikan
   - [x] Setiap nilai yang mungkin, biasanya dengan `_`
   - [ ] Tepat tiga cabang
   > match bersifat menyeluruh.
3. Apakah `if 1 { … }` bisa dikompilasi?
   - [ ] Ya
   - [x] Tidak, kondisinya harus bool
   - [ ] Hanya di kode unsafe
   > Tulis `if n != 0`.
<!-- /quiz -->

<!-- task -->
## Nilai huruf

Setiap baris berisi sebuah skor. Cetak `<skor> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let line = line.trim();
        // tulis kodemu di sini
        println!("{line}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let line = line.trim();
        let letter = match line.parse::<i32>() {
            Ok(85..=100) => "A",
            Ok(70..=84) => "B",
            Ok(55..=69) => "C",
            Ok(0..=54) => "D",
            _ => "invalid",
        };
        println!("{line} {letter}");
    }
}
```

```tests
in:
90
70
69
0
out:
90 A
70 B
69 C
0 D
---
in:
101
-5
abc
out:
101 invalid
-5 invalid
abc invalid
---
in:
85
84
55
54
100
out:
85 A
84 B
55 C
54 D
100 A
```

<!-- explain -->
**Teori.** `match` bisa menguji `Result` dan rentang sekaligus: `Ok(85..=100)` hanya cocok dengan parse yang berhasil di dalam rentang inklusif itu. `_` terakhir mencakup error parse dan angka di luar rentang, sehingga match-nya menyeluruh.

**Praktik.** Uji batasnya (84 dan 85, 54 dan 55): kesalahan selisih satu bersembunyi di sana.
<!-- /task -->

<!-- task -->
## Ongkos kirim

Setiap baris berisi `berat_kg zona` dengan zona `local`, `island`, atau `abroad`. Biaya: local 10000 per kg, island 25000 per kg, abroad 90000 per kg, dengan berat dibulatkan **ke atas** ke kg utuh dan minimal 1 kg. Kiriman 10 kg atau lebih mendapat potongan 10% (dibulatkan ke bawah). Cetak biayanya, atau `unknown zone` untuk zona lain.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let weight: f64 = parts[0].parse().unwrap();
        let zone = parts[1];
        // tulis kodemu di sini
        println!("{weight} {zone}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let weight: f64 = parts[0].parse().unwrap();
        let zone = parts[1];
        let rate = match zone {
            "local" => 10_000,
            "island" => 25_000,
            "abroad" => 90_000,
            _ => {
                println!("unknown zone");
                continue;
            }
        };
        let kg = (weight.ceil() as u64).max(1);
        let mut cost = kg * rate;
        if kg >= 10 {
            cost -= cost / 10;
        }
        println!("{cost}");
    }
}
```

```tests
in:
2.3 local
0.2 island
out:
30000
25000
---
in:
9.5 abroad
10 local
out:
810000
90000
---
in:
1 moon
12.01 island
out:
unknown zone
292500
```

<!-- explain -->
**Teori.** `ceil()` membulatkan float ke atas; `as u64` lalu mengonversinya. `max(1)` menegakkan batas minimum tanpa `if`. Sebuah cabang `match` boleh menjalankan blok yang diakhiri `continue`, sehingga zona tak dikenal melewati sisa badan loop.

**Praktik.** Potongan harga memakai berat yang sudah dibulatkan: 9,5 kg dihitung 10 kg, jadi mendapat potongan 10% (900000 - 90000 = 810000).
<!-- /task -->
