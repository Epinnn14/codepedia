---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Apa yang dihasilkan `for i in 1..5`?
   - [ ] 1 sampai 5
   - [x] 1 sampai 4
   - [ ] 0 sampai 5
   > Pakai `1..=5` untuk menyertakan 5.
2. Apa yang bisa dilakukan `break nilai` di dalam `loop`?
   - [x] Mengembalikan nilai dari ekspresi loop
   - [ ] Tidak ada, itu error
   - [ ] Melewati satu iterasi
   > `let x = loop { … break 5; };`
3. Bagaimana keluar dari loop luar dari dalam loop dalam?
   - [x] `break outer;` dengan label `'outer:`
   - [ ] Tidak mungkin
   - [ ] Hanya `return`
   > Label diawali tanda petik tunggal.
<!-- /quiz -->

<!-- task -->
## Tabel perkalian

Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let n: u32 = input.trim().parse().unwrap();
    // tulis kodemu di sini
    println!("{n}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let n: u32 = input.trim().parse().unwrap();
    for row in 1..=n {
        let mut line = String::new();
        for col in 1..=n {
            line += &format!("{:>4}", row * col);
        }
        println!("{line}");
    }
}
```

```tests
in:
3
out:
   1   2   3
   2   4   6
   3   6   9
---
in:
1
out:
   1
---
in:
4
out:
   1   2   3   4
   2   4   6   8
   3   6   9  12
   4   8  12  16
```

<!-- explain -->
**Teori.** Loop bersarang menjalankan loop dalam sampai habis untuk setiap putaran loop luar. `1..=n` adalah rentang inklusif, jadi tabelnya menyertakan `n` itu sendiri.

**Praktik.** Bangun setiap baris dalam `String` lalu cetak sekali, atau pakai `print!` di dalam dan `println!()` setelah loop dalam.
<!-- /task -->

<!-- task -->
## Langkah Collatz

Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let start: u64 = line.trim().parse().unwrap();
        // tulis kodemu di sini
        println!("{start}");
    }
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let start: u64 = line.trim().parse().unwrap();
        let (mut n, mut steps, mut peak) = (start, 0, start);
        while n != 1 {
            n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
            steps += 1;
            peak = peak.max(n);
        }
        println!("{start}: {steps} steps, peak {peak}");
    }
}
```

```tests
in:
6
out:
6: 8 steps, peak 16
---
in:
1
7
out:
1: 0 steps, peak 1
7: 16 steps, peak 52
---
in:
27
out:
27: 111 steps, peak 9232
```

<!-- explain -->
**Teori.** `while` cocok ketika jumlah putaran tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi `1` butuh nol langkah. Melacak maksimum berjalan butuh variabel yang diawali dengan nilai awal.

**Praktik.** `if … else` sebagai ekspresi menghitung nilai berikutnya dalam satu baris; `u64` memberi ruang untuk puncaknya.
<!-- /task -->
