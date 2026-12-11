---
title: Pemrograman fungsional
level: advanced
minutes: 30
summary: Closure dan apa yang ditangkapnya, trait Fn, FnMut, dan FnOnce, adaptor iterator seperti map, filter, dan fold, sifat malas, collect, dan mengembalikan closure.
---

## Closure

Closure `|x| x * 2` adalah fungsi anonim yang bisa **menangkap** variabel dari tempat ia ditulis. Rust memilih cara tangkap paling lemah yang cukup: pinjam, pinjam untuk diubah, atau pindahkan. Setiap closure mengimplementasikan salah satu dari tiga trait:

- `Fn`: hanya membaca yang ditangkapnya, bisa dipanggil berkali-kali.
- `FnMut`: mengubah state yang ditangkap, sehingga pemanggil harus memegangnya secara mutable.
- `FnOnce`: menghabiskan yang ditangkapnya, hanya bisa dipanggil sekali.

`move |…|` memaksa closure mengambil kepemilikan, yang dibutuhkan ketika closure hidup lebih lama dari fungsi saat ini.

```rust run
fn apply_twice(f: impl Fn(i32) -> i32, x: i32) -> i32 {
    f(f(x))
}

fn make_adder(n: i32) -> impl Fn(i32) -> i32 {
    move |x| x + n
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
    println!("{}", with_tax(10_000));
    println!("{}", apply_twice(|x| x * 3, 2));
    let add5 = make_adder(5);
    println!("{}", apply_twice(&add5, 1));

    let mut next = make_counter();
    println!("{} {} {}", next(), next(), next());

    let name = String::from("Rina");
    let greet = move || format!("hi {name}");
    println!("{}", greet());
}
```
```output
11100
18
11
1 2 3
hi Rina
```

## Pipeline iterator

`iter()` meminjam setiap elemen, `into_iter()` mengambil kepemilikan, `iter_mut()` meminjamkan setiap elemen agar bisa diubah. Adaptor seperti `map`, `filter`, `enumerate`, `zip`, `take`, `skip`, `chain` membangun pipeline; **tidak ada yang berjalan** sampai konsumen seperti `collect`, `sum`, `count`, `fold`, `for`, atau `any` menarik item melewatinya. Compiler mengubah pipeline itu menjadi loop yang secepat loop yang ditulis tangan.

<!-- diagram: pipeline -->

```rust run
fn main() {
    let prices = [12_000, 5_000, 18_000, 7_500, 30_000];
    let cheap: Vec<i32> = prices.iter().copied().filter(|&p| p < 15_000).collect();
    let total: i32 = prices.iter().sum();
    let doubled: Vec<i32> = prices.iter().map(|p| p * 2).take(2).collect();
    println!("{cheap:?} {total} {doubled:?}");

    let max_pos = prices
        .iter()
        .enumerate()
        .max_by_key(|(_, p)| **p)
        .map(|(i, _)| i);
    println!(
        "{max_pos:?} {} {}",
        prices.iter().any(|&p| p > 25_000),
        prices.iter().all(|&p| p > 0)
    );

    let names = ["Ana", "Budi", "Cici"];
    let ages = [21, 34, 28];
    let joined: Vec<String> = names
        .iter()
        .zip(ages)
        .map(|(n, a)| format!("{n}:{a}"))
        .collect();
    println!("{}", joined.join(", "));

    let product = (1..=5).fold(1u64, |acc, n| acc * n);
    let evens: Vec<u32> = (1..).filter(|n| n % 2 == 0).take(4).collect();
    println!("{product} {evens:?}");
}
```
```output
[12000, 5000, 7500] 72500 [24000, 10000]
Some(4) true true
Ana:21, Budi:34, Cici:28
120 [2, 4, 6, 8]
```

`(1..)` tidak berujung, dan itu tidak masalah karena `take(4)` berhenti menarik setelah empat item. `max_by_key` mengembalikan maksimum **terakhir** ketika ada nilai sama; `min_by_key` mengembalikan minimum pertama.

## Collect ke apa saja

`collect()` membangun koleksi apa pun yang diminta anotasi tipenya: `Vec`, `String`, `HashMap`, `BTreeMap`, `HashSet`. Mengumpulkan iterator berisi `Result` ke dalam `Result<Vec<_>, _>` berhenti pada error pertama, cara yang rapi untuk mem-parse seluruh daftar.

```rust run
use std::collections::BTreeMap;

fn main() {
    let words = ["apple", "avocado", "banana", "blueberry", "cherry"];
    let by_letter: BTreeMap<char, usize> = words.iter().fold(BTreeMap::new(), |mut m, w| {
        *m.entry(w.chars().next().unwrap()).or_insert(0) += 1;
        m
    });
    println!("{by_letter:?}");

    let initials: String = words
        .iter()
        .map(|w| w.chars().next().unwrap().to_ascii_uppercase())
        .collect();
    println!("{initials}");

    let good: Result<Vec<i32>, _> = "3 1 4".split(' ').map(str::parse::<i32>).collect();
    let bad: Result<Vec<i32>, _> = "3 x 4".split(' ').map(str::parse::<i32>).collect();
    println!("{good:?} {}", bad.is_err());

    let mut scores = vec![70, 85, 90];
    scores.iter_mut().for_each(|s| *s += 5);
    let (pass, fail): (Vec<i32>, Vec<i32>) = scores.into_iter().partition(|&s| s >= 80);
    println!("{pass:?} {fail:?}");
}
```
```output
{'a': 2, 'b': 2, 'c': 1}
AABBC
Ok([3, 1, 4]) true
[90, 95] [75]
```

## Menyimpan closure

Setiap closure punya tipe tanpa nama miliknya sendiri, jadi koleksi berisi closure yang berbeda menyimpannya sebagai `Box<dyn Fn(…) -> …>`. Fungsi biasa juga bisa dikonversi ke tipe yang sama.

```rust run
fn shout(s: &str) -> String {
    s.to_uppercase()
}

fn main() {
    let suffix = String::from("!");
    let steps: Vec<(&str, Box<dyn Fn(&str) -> String>)> = vec![
        ("trim", Box::new(|s| s.trim().to_string())),
        ("shout", Box::new(shout)),
        ("excite", Box::new(move |s| format!("{s}{suffix}"))),
    ];
    let mut text = String::from("  hello rust ");
    for (name, step) in &steps {
        text = step(&text);
        println!("{name:<6} -> {text:?}");
    }
}
```
```output
trim   -> "hello rust"
shout  -> "HELLO RUST"
excite -> "HELLO RUST!"
```

<!-- quiz -->
1. Trait apa yang diimplementasikan closure yang mengubah counter yang ditangkapnya?
   - [ ] `Fn`
   - [x] `FnMut`
   - [ ] Tidak ada
   > Fn hanya membaca.
2. Kapan `prices.iter().map(f)` memanggil `f`?
   - [ ] Langsung untuk setiap item
   - [x] Hanya ketika konsumen seperti collect atau sum menarik item
   - [ ] Tidak pernah
   > Iterator bersifat malas.
3. Apa yang terjadi saat mengumpulkan `Iterator<Item = Result<i32, E>>` ke `Result<Vec<i32>, E>` dan ada error?
   - [ ] Melewatinya
   - [x] Berhenti dan mengembalikan Err itu
   - [ ] Panic
   > Parsing semua-atau-tidak-sama-sekali.
4. Mengapa `make_adder` memakai `move |x| x + n`?
   - [x] Closure hidup lebih lama dari fungsinya, jadi harus memiliki n
   - [ ] Demi kecepatan
   - [ ] Gaya
   > Meminjam variabel lokal yang sudah hilang tidak akan terkompilasi.
<!-- /quiz -->
