---
title: Percabangan
level: beginner
minutes: 25
summary: if dan else sebagai ekspresi, match dengan literal, rentang, guard, dan binding, match yang menyeluruh, Option, serta if let dan let else.
---

## if dan else

Kondisi tidak butuh tanda kurung tetapi kurung kurawal wajib, dan kondisinya harus `bool`. `if` adalah ekspresi, jadi bisa langsung menghasilkan nilai.

```rust run
fn grade(score: u32) -> &'static str {
    if score >= 85 {
        "A"
    } else if score >= 70 {
        "B"
    } else if score >= 55 {
        "C"
    } else {
        "D"
    }
}

fn main() {
    for s in [92, 70, 54] {
        println!("{s} {}", grade(s));
    }
}
```
```output
92 A
70 B
54 D
```

## match

`match` membandingkan sebuah nilai dengan **pola** dari atas ke bawah dan menjalankan lengan pertama yang cocok. Pola bisa berupa literal, alternatif (`|`), rentang (`1..=9`), dan binding dengan guard (`n if n < 0`). Compiler mewajibkan match bersifat **menyeluruh**: setiap kemungkinan nilai harus tercakup, sering dengan lengan `_` di akhir.

```rust run
fn describe(n: i32) -> String {
    match n {
        0 => "zero".to_string(),
        1 | 2 | 3 => "a few".to_string(),
        4..=9 => "several".to_string(),
        x if x < 0 => format!("negative ({x})"),
        _ => "many".to_string(),
    }
}

fn main() {
    for n in [0, 2, 7, -4, 100] {
        println!("{n}: {}", describe(n));
    }
    let day = "Sunday";
    let kind = match day {
        "Saturday" | "Sunday" => "weekend",
        _ => "weekday",
    };
    println!("{day} is a {kind}");
}
```
```output
0: zero
2: a few
7: several
-4: negative (-4)
100: many
Sunday is a weekend
```

Hapus lengan `_` dari `describe` dan compiler melaporkan dengan tepat nilai mana yang tidak tercakup (`i32::MIN..=-1` dan `10..=i32::MAX`, disesuaikan dengan guard-nya). Sifat menyeluruh inilah yang membuat `match` aman untuk direfaktor.

## Option: sebuah nilai atau tidak ada

Rust tidak punya `null`. Nilai yang mungkin tidak ada bertipe `Option<T>`: entah `Some(nilai)` atau `None`. Kamu harus menangani `None` sebelum memakai nilainya, biasanya dengan `match`, `if let`, atau method seperti `unwrap_or`.

```rust run
fn find_price(item: &str) -> Option<u32> {
    match item {
        "tea" => Some(5000),
        "cake" => Some(18000),
        _ => None,
    }
}

fn main() {
    for item in ["tea", "soup"] {
        match find_price(item) {
            Some(p) => println!("{item} costs {p}"),
            None => println!("no {item} today"),
        }
    }
    if let Some(p) = find_price("cake") {
        println!("cake with tax: {}", p * 111 / 100);
    }
    println!("{}", find_price("soup").unwrap_or(0));
}
```
```output
tea costs 5000
no soup today
cake with tax: 19980
0
```

## let else dan kembali lebih awal

`let Some(x) = nilai else { return … };` mengikat nilainya atau meninggalkan fungsi. Ini menjaga jalur normal tanpa indentasi, seperti guard clause di bahasa lain.

```rust run
fn shipping(zone: &str, kg: f64) -> Result<u32, String> {
    let base = match zone {
        "local" => 10_000,
        "island" => 25_000,
        other => return Err(format!("unknown zone {other}")),
    };
    if kg <= 0.0 {
        return Err("weight must be positive".to_string());
    }
    Ok(if kg > 5.0 { base + 15_000 } else { base })
}

fn first_word_len(text: &str) -> usize {
    let Some(word) = text.split_whitespace().next() else {
        return 0;
    };
    word.chars().count()
}

fn main() {
    println!(
        "{:?} {:?} {:?}",
        shipping("local", 2.0),
        shipping("island", 8.0),
        shipping("moon", 1.0)
    );
    println!(
        "{} {}",
        first_word_len("hello world"),
        first_word_len("   ")
    );
}
```
```output
Ok(10000) Ok(40000) Err("unknown zone moon")
5 0
```

<!-- quiz -->
1. Apa yang harus dicakup sebuah `match`?
   - [ ] Minimal satu kasus
   - [x] Setiap kemungkinan nilai
   - [ ] Hanya kasus yang benar
   > `_` menangkap sisanya.
2. Apa pengganti null di Rust?
   - [x] `Option<T>`
   - [ ] `0`
   - [ ] `void`
   > Some(nilai) atau None.
3. Apa yang dilakukan `n if n < 0 =>` di sebuah match?
   - [x] Mengikat nilainya ke n dan hanya cocok untuk negatif
   - [ ] Membuat loop
   - [ ] Tidak sah
   > Ini adalah guard.
4. Apa yang dilakukan `let Some(w) = x else { return 0; };` ketika x bernilai None?
   - [ ] Panic
   - [x] Menjalankan blok else, yang harus keluar
   - [ ] Mengatur w menjadi 0
   > Blok else harus keluar (return, break, continue, panic).
<!-- /quiz -->
