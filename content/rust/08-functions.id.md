---
title: Fungsi
level: beginner
minutes: 25
summary: fn dengan parameter dan nilai kembali bertipe, ekspresi sebagai hasil, referensi sebagai parameter, tuple untuk beberapa hasil, closure, dan rekursi.
---

## Mendefinisikan fungsi

`fn nama(param: Tipe) -> TipeKembali { … }`. Tipe parameter selalu ditulis; tipe kembali mengikuti `->`. Ekspresi terakhir di isi fungsi (tanpa titik koma) adalah hasilnya, jadi sebagian besar fungsi tidak butuh `return`; pakai `return` untuk keluar lebih awal.

<!-- diagram: call-stack -->

```rust run
fn bmi(weight_kg: f64, height_m: f64) -> f64 {
    weight_kg / (height_m * height_m)
}

fn divmod(a: i32, b: i32) -> (i32, i32) {
    (a / b, a % b)
}

fn main() {
    println!("{:.1}", bmi(60.0, 1.65));
    let (q, r) = divmod(17, 5);
    println!("{q} {r}");
}
```
```output
22.0
3 2
```

Mengembalikan **tuple** adalah cara biasa untuk memberikan beberapa nilai; pemanggil men-destructure-nya. Rust tidak punya nilai bawaan untuk parameter dan tidak punya overloading: pakai nama berbeda (`new`, `with_capacity`) atau parameter `Option`.

## Meminjam parameter

Parameter bertipe `String` atau `Vec<T>` mengambil **kepemilikan**: pemanggil tidak bisa memakai nilainya lagi sesudahnya (pelajaran 17). Biasanya fungsi hanya perlu melihat, jadi ia menerima **referensi** `&str` atau `&[T]`; untuk mengubah data milik pemanggil ia menerima `&mut`.

```rust run
fn total(prices: &[u32]) -> u32 {
    prices.iter().sum()
}

fn add_rice(cart: &mut Vec<String>) {
    cart.push("rice".to_string());
}

fn main() {
    let prices = vec![5000, 12500, 2500];
    println!("{} {}", total(&prices), total(&prices[..2]));
    let mut cart = vec!["tea".to_string()];
    add_rice(&mut cart);
    println!("{cart:?}");
}
```
```output
20000 17500
["tea", "rice"]
```

`&prices[..2]` adalah **slice** berisi dua elemen pertama; parameter `&[u32]` menerima seluruh vector, array, atau bagian mana pun darinya.

## Closure

**Closure** `|x| x * 2` adalah fungsi tanpa nama yang bisa menangkap variabel dari sekitarnya. Closure terus-menerus dioper ke method iterator (pelajaran 16). Fungsi menerimanya lewat parameter generic dengan trait `Fn`: `impl Fn(i32) -> i32`.

```rust run
fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
    f(f(x))
}

fn make_counter() -> impl FnMut() -> u32 {
    let mut count = 0;
    move || {
        count += 1;
        count
    }
}

fn main() {
    let tax = 11;
    let with_tax = |price: i32| price + price * tax / 100;
    println!("{} {}", with_tax(10_000), apply_twice(|n| n * 3, 2));

    let mut next = make_counter();
    let mut other = make_counter();
    println!("{} {} {} {}", next(), next(), other(), next());
}
```
```output
11100 18
1 2 1 3
```

`move` membuat closure mengambil kepemilikan `count`, sehingga ia hidup di dalam closure setelah `make_counter` selesai. `FnMut` berarti memanggilnya boleh mengubah state yang ditangkapnya.

## Rekursi

Fungsi boleh memanggil dirinya sendiri; setiap pemanggilan punya parameternya sendiri di stack dan base case mengakhiri rekursinya. Rekursi yang dalam bisa membuat stack meluap, jadi loop lebih disukai untuk barisan yang panjang.

```rust run
fn factorial(n: u64) -> u64 {
    if n <= 1 {
        1
    } else {
        n * factorial(n - 1)
    }
}

fn digit_sum(n: u64) -> u64 {
    if n < 10 {
        n
    } else {
        n % 10 + digit_sum(n / 10)
    }
}

fn main() {
    println!("{} {} {}", factorial(5), factorial(20), digit_sum(98765));
}
```
```output
120 2432902008176640000 35
```

<!-- quiz -->
1. Bagaimana fungsi Rust biasanya mengembalikan hasilnya?
   - [ ] Selalu dengan `return`
   - [x] Sebagai ekspresi terakhir, tanpa titik koma
   - [ ] Lewat variabel global
   > `return` untuk keluar lebih awal.
2. Tipe parameter mana yang membuat fungsi bisa membaca vector tanpa mengambilnya?
   - [ ] `Vec<u32>`
   - [x] `&[u32]`
   - [ ] `Box<u32>`
   > Referensi slice meminjam.
3. Bagaimana mengembalikan dua nilai?
   - [x] Tuple `(a, b)`
   - [ ] Dua pernyataan return
   - [ ] Tidak mungkin
   > Destructure dengan `let (a, b) = f();`.
4. Apa yang dilakukan `move` sebelum sebuah closure?
   - [ ] Memindahkan closure ke thread lain
   - [x] Membuatnya mengambil kepemilikan variabel yang ditangkap
   - [ ] Tidak ada
   > Dibutuhkan ketika closure hidup lebih lama dari cakupannya.
<!-- /quiz -->
