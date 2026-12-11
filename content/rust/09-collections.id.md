---
title: List, array, dan tuple
level: intermediate
minutes: 25
summary: Array tetap, Vec dan method-nya, slice, mengurutkan dengan sort_by_key dan sort_by, tuple, dan mengindeks dengan aman memakai get.
---

## Array, Vec, dan slice

- **Array** `[i32; 3]` punya panjang tetap yang diketahui saat kompilasi dan disimpan langsung (sering di stack).
- **Vec** `Vec<i32>` adalah list yang bisa bertambah di heap: `vec![…]`, `push`, `pop`, `insert`, `remove`, `len`.
- **Slice** `&[i32]` meminjam sederet elemen dari keduanya; fungsi menerima slice agar bisa menerima keduanya.

Mengindeks dengan `v[i]` panic ketika `i` di luar jangkauan; `v.get(i)` mengembalikan `Option` sebagai gantinya.

<!-- diagram: list-index -->

```rust run
fn main() {
    let week = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"];
    println!("{} {} {:?}", week.len(), week[0], &week[5..]);

    let mut queue = vec!["Ana", "Budi", "Cici"];
    queue.push("Dedi");
    queue.insert(0, "Eka");
    let removed = queue.remove(2);
    let last = queue.pop();
    println!("{queue:?} {removed} {last:?}");
    println!(
        "{:?} {:?} {}",
        queue.get(1),
        queue.get(10),
        queue.contains(&"Ana")
    );
    let first_two = &queue[..2];
    println!("{first_two:?}");
}
```
```output
7 Mon ["Sat", "Sun"]
["Eka", "Ana", "Cici"] Budi Some("Dedi")
Some("Ana") None true
["Eka", "Ana"]
```

`{:?}` mencetak vector, array, dan slice dalam bentuk Debug. `contains` menerima referensi ke nilai yang dicarinya.

## Mengurutkan dan mencari

`sort()` mengurutkan di tempat (elemennya harus bisa diurutkan); float tidak terurut secara total, jadi memakai `sort_by(|a, b| a.total_cmp(b))`. `sort_by_key(|x| kunci)` mengurutkan menurut kunci turunan, dan `sort_by` menerima pembanding yang mengembalikan `Ordering`; rangkai pemutus seri dengan `then_with`. `iter().position`, `iter().max()`, `binary_search`, dan `dedup` mencakup sebagian besar pencarian.

```rust run
fn main() {
    let mut nums = vec![10, 9, 1, 25, 9];
    nums.sort();
    println!(
        "{nums:?} {:?} {:?}",
        nums.binary_search(&25),
        nums.iter().max()
    );
    nums.dedup();
    nums.reverse();
    println!("{nums:?}");

    let mut products = vec![
        ("tea", 5000),
        ("cake", 18000),
        ("rice", 12000),
        ("milk", 12000),
    ];
    products.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(b.0)));
    println!("{products:?}");
    products.sort_by_key(|p| p.0.len());
    println!("{:?}", products.iter().map(|p| p.0).collect::<Vec<_>>());
    let mut prices: Vec<f64> = vec![2.5, 1.25, 3.0];
    prices.sort_by(|a, b| a.total_cmp(b));
    println!("{prices:?}");
}
```
```output
[1, 9, 9, 10, 25] Ok(4) Some(25)
[25, 10, 9, 1]
[("cake", 18000), ("milk", 12000), ("rice", 12000), ("tea", 5000)]
["tea", "cake", "milk", "rice"]
[1.25, 2.5, 3.0]
```

`sort_by_key` bersifat **stabil**: item dengan kunci sama mempertahankan urutan sebelumnya, itulah sebabnya hasil pengurutan sebelumnya masih terlihat di antara nama dengan panjang yang sama.

## Tuple

Tuple mengelompokkan sejumlah nilai yang tetap dengan tipe yang boleh berbeda: `(String, u32)`. Akses field-nya dengan `.0`, `.1`, atau destructure dengan `let (nama, umur) = orang;`. Untuk apa pun yang berumur panjang, struct dengan field bernama (pelajaran 11) lebih jelas.

```rust run
fn min_max(values: &[i32]) -> Option<(i32, i32)> {
    let first = *values.first()?;
    Some(
        values
            .iter()
            .fold((first, first), |(lo, hi), &v| (lo.min(v), hi.max(v))),
    )
}

fn main() {
    let person = ("Sari", 24);
    let (name, age) = person;
    println!("{name} {age} {}", person.0);
    println!("{:?} {:?}", min_max(&[7, 3, 9, 4]), min_max(&[]));

    let rows = 3;
    let cols = 4;
    let mut grid = vec![vec![0; cols]; rows];
    grid[1][2] = 7;
    for row in &grid {
        println!("{row:?}");
    }
}
```
```output
Sari 24 Sari
Some((3, 9)) None
[0, 0, 0, 0]
[0, 0, 7, 0]
[0, 0, 0, 0]
```

`vec![vec![0; cols]; rows]` meng-clone vector bagian dalam untuk setiap baris, sehingga setiap baris mandiri. `?` di `min_max` mengembalikan `None` lebih awal ketika slice-nya kosong (pelajaran 13 membahas `?`).

<!-- quiz -->
1. Apa yang dikembalikan `v.get(10)` pada vector berisi 3 elemen?
   - [ ] Panic
   - [x] `None`
   - [ ] `0`
   > `v[10]` akan panic.
2. Tipe parameter mana yang menerima array, vector, dan bagian-bagiannya?
   - [ ] `Vec<T>`
   - [x] `&[T]`
   - [ ] `[T; 3]`
   > Slice meminjam sederet elemen.
3. Mengapa float butuh `sort_by(|a, b| a.total_cmp(b))`?
   - [ ] Float lambat
   - [x] NaN membuat urutan float parsial, jadi `sort()` tidak tersedia
   - [ ] Itu aturan gaya
   > total_cmp mendefinisikan urutan total.
4. Apakah `sort_by_key` stabil?
   - [x] Ya
   - [ ] Tidak
   - [ ] Hanya untuk angka
   > Kunci yang sama mempertahankan urutannya; sort_unstable lebih cepat tetapi tidak stabil.
<!-- /quiz -->
