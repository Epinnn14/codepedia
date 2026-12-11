---
title: Ujian: Idiom dan gaya
---

<!-- quiz -->
1. Mana yang lebih idiomatis untuk "nilai atau bawaan"?
   - [ ] `match opt { Some(v) => v, None => 0 }`
   - [x] `opt.unwrap_or(0)`
   - [ ] `opt.unwrap()`
   > Arti sama, satu pemanggilan.
2. Apa yang dilakukan `let Some(x) = opt else { return; };`?
   - [x] Mengikat x atau keluar dari fungsi
   - [ ] Panic pada None
   - [ ] Mengulang
   > Blok else harus keluar (diverge).
3. Mengapa lebih memilih `&str` daripada `String` di parameter yang hanya membaca teks?
   - [x] Ia menerima String dan literal tanpa mengambil kepemilikan
   - [ ] Bisa diubah
   - [ ] Tidak ada alasan
   > Pinjam ketika tidak perlu memiliki.
<!-- /quiz -->

<!-- task -->
## Refaktor ke idiom

Starter-nya berjalan tetapi ditulis seperti C. Tulis ulang `fn summary(lines: &[&str]) -> String` secara idiomatis (iterator, `filter_map`, kombinator `Option`, tanpa loop indeks). Fungsi itu mem-parse setiap baris sebagai bilangan bulat, mengabaikan yang gagal, dan mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika tidak ada angka. Cetak ringkasan dari baris-baris masukan.

```rust starter
use std::io;

fn summary(lines: &[&str]) -> String {
    let mut count = 0;
    let mut sum = 0;
    let mut max = i64::MIN;
    let mut evens = 0;
    let mut i = 0;
    while i < lines.len() {
        let r = lines[i].trim().parse::<i64>();
        if r.is_ok() {
            let n = r.unwrap();
            count = count + 1;
            sum = sum + n;
            if n > max {
                max = n;
            }
            if n % 2 == 0 {
                evens = evens + 1;
            }
        }
        i = i + 1;
    }
    // tulis kodemu di sini
    let max_text = if count == 0 {
        "-".to_string()
    } else {
        max.to_string()
    };
    format!(
        "count={} sum={} max={} evens={}",
        count, sum, max_text, evens
    )
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    println!("{}", summary(&lines));
}
```

```rust solution
use std::io;

fn summary(lines: &[&str]) -> String {
    let nums: Vec<i64> = lines.iter().filter_map(|l| l.trim().parse().ok()).collect();
    let sum: i64 = nums.iter().sum();
    let max = nums.iter().max().map_or("-".to_string(), |m| m.to_string());
    let evens = nums.iter().filter(|&&n| n % 2 == 0).count();
    format!("count={} sum={sum} max={max} evens={evens}", nums.len())
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let lines: Vec<&str> = input.lines().collect();
    println!("{}", summary(&lines));
}
```

```tests
in:
4
x
-7
10
out:
count=3 sum=7 max=10 evens=2
---
in:
a
b
out:
count=0 sum=0 max=- evens=0
---
in:
-2
 -4 
3.5
out:
count=2 sum=-6 max=-2 evens=2
```

<!-- explain -->
**Teori.** `filter_map(|l| l.trim().parse().ok())` mem-parse dan membuang yang gagal dalam satu langkah: `ok()` mengubah `Result` menjadi `Option`, dan `filter_map` hanya mempertahankan nilai `Some`. `max()` mengembalikan `Option`, jadi `map_or` menangani kasus kosong tanpa nilai penanda seperti `i64::MIN`. `-4 % 2` bernilai `0` di Rust, jadi bilangan genap negatif ikut terhitung.

**Praktik.** Setiap statistik menjadi satu baris yang mudah dibaca; tidak ada indeks yang bisa salah.
<!-- /task -->

<!-- task -->
## Builder dengan Default

Definisikan `struct Order { item: String, qty: u32, express: bool, note: Option<String> }` dengan `Default` (item `unknown`, qty 1, express false, note None). Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`); kunci yang tidak ada memakai nilai bawaan, kunci yang tidak dikenal diabaikan. Mulai setiap pesanan dari `Order::default()` lalu cetak `<qty>x <item>`, diikuti ` (express)` jika express, lalu ` - <note>` jika note ada.

```rust starter
use std::io;

struct Order {
    item: String,
    qty: u32,
    express: bool,
    note: Option<String>,
}

// tulis kodemu di sini

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        println!("{line}");
    }
}
```

```rust solution
use std::io;

struct Order {
    item: String,
    qty: u32,
    express: bool,
    note: Option<String>,
}

impl Default for Order {
    fn default() -> Self {
        Order {
            item: "unknown".into(),
            qty: 1,
            express: false,
            note: None,
        }
    }
}

impl Order {
    fn describe(&self) -> String {
        let mut s = format!("{}x {}", self.qty, self.item);
        if self.express {
            s += " (express)";
        }
        if let Some(note) = &self.note {
            s += &format!(" - {note}");
        }
        s
    }
}

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    for line in input.lines() {
        let mut order = Order::default();
        for pair in line.split_whitespace() {
            let Some((key, value)) = pair.split_once('=') else {
                continue;
            };
            match key {
                "item" => order.item = value.to_string(),
                "qty" => order.qty = value.parse().unwrap_or(order.qty),
                "express" => order.express = value == "true",
                "note" => order.note = Some(value.to_string()),
                _ => {}
            }
        }
        println!("{}", order.describe());
    }
}
```

```tests
in:
item=tea qty=2
out:
2x tea
---
in:
item=cake express=true note=birthday
qty=3
out:
1x cake (express) - birthday
3x unknown
---
in:
color=red qty=x item=rice
express=false
out:
1x rice
1x unknown
```

<!-- explain -->
**Teori.** `Default` mengumpulkan nilai awal yang masuk akal di satu tempat, sehingga setiap pesanan dimulai lengkap dan parsing hanya menimpa yang disebut barisnya. `let … else { continue }` melewati pasangan yang rusak tanpa bersarang, dan `Option<String>` membuat "tanpa catatan" menjadi eksplisit alih-alih memakai string kosong. Dengan nilai tetap yang sudah diketahui, `Order { qty: 3, ..Default::default() }` akan mengatur satu field dan memakai bawaan untuk sisanya.

**Praktik.** `unwrap_or(order.qty)` mempertahankan nilai bawaan ketika `qty` bukan angka.
<!-- /task -->
