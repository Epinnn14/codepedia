---
title: Perulangan
level: beginner
minutes: 20
summary: loop dengan nilai break, while dan while let, for atas rentang dan iterator, enumerate dan rev, label, serta mengiterasi koleksi lewat referensi.
---

## loop, while, for

- `loop { … }` mengulang sampai `break`; `break nilai` membuat loop menghasilkan nilai.
- `while kondisi { … }` mengulang selama kondisinya terpenuhi.
- `for x in iterable { … }` mengunjungi setiap item; rentang ditulis `0..5` (5 tidak termasuk) atau `1..=5` (5 termasuk).

```rust run
fn main() {
    for i in 1..=3 {
        println!("{i} x 7 = {}", i * 7);
    }
    let evens: Vec<i32> = (0..10).step_by(2).collect();
    println!("{evens:?}");
    for i in (1..=3).rev() {
        print!("{i} ");
    }
    println!();

    let mut n: u64 = 27;
    let mut steps = 0;
    while n != 1 {
        n = if n % 2 == 0 { n / 2 } else { 3 * n + 1 };
        steps += 1;
    }
    println!("Collatz steps for 27: {steps}");

    let mut tries = 0;
    let square = loop {
        tries += 1;
        if tries * tries > 50 {
            break tries * tries;
        }
    };
    println!("first square over 50: {square}");
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
[0, 2, 4, 6, 8]
3 2 1 
Collatz steps for 27: 111
first square over 50: 64
```

## Mengiterasi koleksi

`for x in &v` meminjam setiap elemen (vector-nya tetap bisa dipakai sesudahnya), `for x in &mut v` membuatmu bisa mengubahnya lewat `*x`, dan `for x in v` **memindahkan** elemen keluar, menghabiskan vector-nya. `.iter().enumerate()` menambahkan indeks.

```rust run
fn main() {
    let fruits = vec!["mango", "salak", "durian"];
    for (i, f) in fruits.iter().enumerate() {
        println!("{} {f}", i + 1);
    }
    let mut scores = vec![70, 80];
    for s in &mut scores {
        *s += 10;
    }
    println!("{scores:?} {}", fruits.len());
    for c in "Hai!".chars() {
        print!("{c}.");
    }
    println!();
}
```
```output
1 mango
2 salak
3 durian
[80, 90] 3
H.a.i.!.
```

## break, continue, dan label

`break` dan `continue` bekerja pada loop terdalam. Beri loop luar sebuah **label** (`'search:`) untuk keluar dari keduanya sekaligus; `break 'search nilai` bahkan bisa mengembalikan nilai dari `loop` berlabel itu.

```rust run
fn main() {
    let grid = [[3, 8, 1], [9, -2, 7], [4, 6, 5]];
    let mut found = None;
    'search: for (r, row) in grid.iter().enumerate() {
        for (c, &v) in row.iter().enumerate() {
            if v < 0 {
                found = Some((r, c));
                break 'search;
            }
        }
    }
    println!("first negative at {found:?}");

    for i in 1..=10 {
        if i % 3 != 0 {
            continue;
        }
        print!("{i} ");
    }
    println!();
}
```
```output
first negative at Some((1, 1))
3 6 9 
```

## while let

`while let Some(x) = stack.pop() { … }` mengulang selama polanya cocok: cara rapi untuk menghabiskan stack atau antrean.

```rust run
fn main() {
    let mut stack = vec![1, 2, 3];
    while let Some(top) = stack.pop() {
        print!("{top} ");
    }
    println!("empty: {}", stack.is_empty());
}
```
```output
3 2 1 empty: true
```

<!-- quiz -->
1. Apakah `0..5` termasuk 5?
   - [ ] Ya
   - [x] Tidak; `0..=5` yang termasuk
   - [ ] Hanya di loop
   > `..` tidak termasuk ujungnya, `..=` termasuk.
2. Apa yang dilakukan `for x in v` terhadap vector `v`?
   - [ ] Meminjamnya
   - [x] Memindahkannya, sehingga tidak bisa dipakai sesudahnya
   - [ ] Menyalinnya
   > Pakai `&v` untuk meminjam.
3. Bagaimana sebuah `loop` mengembalikan nilai?
   - [ ] `return value`
   - [x] `break value`
   - [ ] Tidak bisa
   > `let x = loop { … break 5; };`
4. Apa yang dilakukan `while let Some(x) = stack.pop()`?
   - [x] Mengambil sampai stack kosong
   - [ ] Mengambil sekali
   - [ ] Mengulang selamanya
   > pop mengembalikan None ketika kosong.
<!-- /quiz -->
