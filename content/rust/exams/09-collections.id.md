---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa yang dikembalikan `v.get(i)`?
   - [x] `Option<&T>`
   - [ ] `T`
   - [ ] `Result<T, String>`
   > None ketika i di luar jangkauan.
2. Apa yang dihapus `v.dedup()`?
   - [ ] Semua duplikat di mana saja
   - [x] Hanya duplikat yang berurutan
   - [ ] Item terakhir
   > Urutkan dulu untuk menghapus semua duplikat.
3. Pemanggilan mana yang mengurutkan berdasarkan kunci dan mempertahankan urutan item yang sama?
   - [x] `sort_by_key`
   - [ ] `sort_unstable_by_key`
   - [ ] `reverse`
   > Pengurutan stabil menjaga urutan nilai seri.
<!-- /quiz -->

<!-- task -->
## Papan peringkat

Setiap baris berisi `nama skor`. Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad nama. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat yang sama, dan peringkat berikutnya melompat (1, 2, 2, 4).

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut players: Vec<(String, u32)> = Vec::new();
    for line in input.lines() {
        let (name, score) = line.split_once(' ').unwrap();
        players.push((name.to_string(), score.trim().parse().unwrap()));
    }
    // tulis kodemu di sini
    println!("{players:?}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut players: Vec<(String, u32)> = Vec::new();
    for line in input.lines() {
        let (name, score) = line.split_once(' ').unwrap();
        players.push((name.to_string(), score.trim().parse().unwrap()));
    }
    players.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
    let mut rank = 0;
    for (i, (name, score)) in players.iter().enumerate() {
        if i == 0 || players[i - 1].1 != *score {
            rank = i + 1;
        }
        println!("{rank}. {name} {score}");
    }
}
```

```tests
in:
ana 80
budi 95
cici 80
dedi 70
out:
1. budi 95
2. ana 80
2. cici 80
4. dedi 70
---
in:
solo 10
out:
1. solo 10
---
in:
z 5
y 5
x 5
out:
1. x 5
1. y 5
1. z 5
```

<!-- explain -->
**Teori.** `sort_by` menerima pembanding yang mengembalikan `Ordering`; `b.1.cmp(&a.1)` membalik urutan untuk tinggi-ke-rendah, dan `then_with` memutus seri dengan nama. Peringkat bersama ("competition ranking") hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

**Praktik.** `split_once(' ')` memecah baris menjadi dua di spasi pertama.
<!-- /task -->

<!-- task -->
## Putar dan jendela

Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 angka berurutan di list **asli**, atau `too short` jika isinya kurang dari 3.

```rust starter
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let nums: Vec<i64> = lines
        .next()
        .unwrap()
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let k: usize = lines.next().unwrap().trim().parse().unwrap();
    // tulis kodemu di sini
    println!("{nums:?} {k}");
}
```

```rust solution
use std::io;

fn main() {
    let input = io::read_to_string(io::stdin()).unwrap();
    let mut lines = input.lines();
    let nums: Vec<i64> = lines
        .next()
        .unwrap()
        .split_whitespace()
        .map(|w| w.parse().unwrap())
        .collect();
    let k: usize = lines.next().unwrap().trim().parse().unwrap();
    let mut rotated = nums.clone();
    if !rotated.is_empty() {
        let len = rotated.len();
        rotated.rotate_left(k % len);
    }
    println!("{rotated:?}");
    match nums.windows(3).map(|w| w.iter().sum::<i64>()).max() {
        Some(best) => println!("{best}"),
        None => println!("too short"),
    }
}
```

```tests
in:
1 2 3 4 5
2
out:
[3, 4, 5, 1, 2]
12
---
in:
4 -1
5
out:
[-1, 4]
too short
---
in:
-3 -2 -9 -1
4
out:
[-3, -2, -9, -1]
-12
```

<!-- explain -->
**Teori.** `rotate_left(k % len)` menggeser di tempat; sisa bagi menangani `k` yang lebih besar dari panjangnya, dan list kosong dilewati karena `% 0` akan panic. `windows(3)` menghasilkan setiap deret tiga tetangga sebagai slice; pada list yang kurang dari 3 ia tidak menghasilkan apa-apa, sehingga `max()` mengembalikan `None`.

**Praktik.** Clone sebelum memutar agar jumlah jendela tetap memakai urutan asli.
<!-- /task -->
