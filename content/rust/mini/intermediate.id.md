---
title: Proyek mini: buku nilai
---

Program lengkap yang memakai isi bab-bab Menengah: list, map, class atau struct, dan error. Tidak ada nilai di sini: tes menunjukkan apa yang masih salah, petunjuk tersedia saat kamu buntu, dan pembahasan beserta contoh jawaban muncul setelah selesai.

<!-- task -->
## Buku nilai

Simpan nilai-nilai sebuah kelas dan jawab perintah, satu per baris (baris kosong diabaikan).

**Perintah.**

- `add <nama> <nilai>` menambahkan nilai dari 0 sampai 100 untuk seorang siswa, dan membuat siswa itu jika baru pertama kali muncul. Tidak mencetak apa pun.
- `remove <nama>` menghapus siswa dan mencetak `removed <nama>`.
- `top <k>` mencetak `top: ` lalu nama k siswa teratas dalam peringkat, digabung dengan `, `.
- `report` mencetak satu baris per siswa, sesuai urutan peringkat: `<nama> avg <rata-rata> best <nilai tertinggi> n <banyak nilai>`.

Setelah perintah terakhir, cetak `students <banyak siswa>`.

**Peringkat.** Rata-rata tertinggi lebih dulu; rata-rata yang sama diurutkan menurut abjad nama.

**Rata-rata.** Satu angka desimal, setengah dibulatkan ke atas, hanya dengan bilangan bulat: hitung `a10 = (jumlah * 10 + n / 2) / n` dengan pembagian bilangan bulat, lalu cetak `a10 / 10`, titik, dan `a10 % 10`. Nilai 1, 2, dan 2 menghasilkan `1.7`.

**Error** mencetak satu baris, lalu program lanjut ke perintah berikutnya:

- `error: bad score <x>` jika nilainya bukan bilangan bulat dari 0 sampai 100,
- `error: no student <nama>` jika `remove` menyebut siswa yang tidak ada,
- `error: bad number <k>` jika k bukan bilangan bulat minimal 1,
- `error: usage: add <name> <score>` (atau `usage: remove <name>`, `usage: top <k>`) jika banyaknya kata dalam perintah salah,
- `error: unknown command <kata>` untuk perintah lainnya.

`top` dan `report` mencetak `(no students)` jika buku nilainya kosong.

Bangun dari tiga bagian: tipe siswa (nama, nilai, rata-rata, baris laporan), tipe buku nilai yang menyimpan siswa di dalam map, dan fungsi `run` yang menjalankan satu perintah lalu mengembalikan baris-baris untuk dicetak. Laporkan masalah sebagai error (exception, atau nilai error di Go, Rust, C, dan C++) dan cetak semuanya di satu tempat, yaitu loop utama.

```rust starter
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        // tulis kodemu di sini
        0
    }

    fn line(&self) -> String {
        // tulis kodemu di sini
        self.name.clone()
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        // tulis kodemu di sini
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        // tulis kodemu di sini
        Ok(())
    }

    fn ranking(&self) -> Vec<&Student> {
        // tulis kodemu di sini
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    // tulis kodemu di sini
    Ok(Vec::new())
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
```

```rust solution
use std::collections::HashMap;
use std::io::{self, BufRead};

struct Student {
    name: String,
    scores: Vec<u32>,
}

impl Student {
    /// Ten times the average, rounded half up: 85.5 is 855.
    fn average10(&self) -> u32 {
        let n = self.scores.len() as u32;
        (self.scores.iter().sum::<u32>() * 10 + n / 2) / n
    }

    fn line(&self) -> String {
        let a = self.average10();
        let best = self.scores.iter().max().unwrap();
        format!("{} avg {}.{} best {} n {}", self.name, a / 10, a % 10, best, self.scores.len())
    }
}

#[derive(Default)]
struct Gradebook {
    students: HashMap<String, Student>,
}

fn whole(text: &str) -> Option<u32> {
    if text.is_empty() || !text.chars().all(|c| c.is_ascii_digit()) {
        return None;
    }
    text.parse().ok()
}

impl Gradebook {
    fn add(&mut self, name: &str, text: &str) -> Result<(), String> {
        let score = whole(text).filter(|s| *s <= 100).ok_or(format!("bad score {text}"))?;
        self.students
            .entry(name.to_string())
            .or_insert_with(|| Student { name: name.to_string(), scores: Vec::new() })
            .scores
            .push(score);
        Ok(())
    }

    fn remove(&mut self, name: &str) -> Result<(), String> {
        self.students.remove(name).map(|_| ()).ok_or(format!("no student {name}"))
    }

    fn ranking(&self) -> Vec<&Student> {
        let mut all: Vec<&Student> = self.students.values().collect();
        all.sort_by(|a, b| b.average10().cmp(&a.average10()).then_with(|| a.name.cmp(&b.name)));
        all
    }
}

/// Carries out one command and returns the lines to print, or the error message.
fn run(book: &mut Gradebook, words: &[&str]) -> Result<Vec<String>, String> {
    match (words[0], &words[1..]) {
        ("add", [name, score]) => book.add(name, score).map(|_| Vec::new()),
        ("add", _) => Err("usage: add <name> <score>".to_string()),
        ("remove", [name]) => book.remove(name).map(|_| vec![format!("removed {name}")]),
        ("remove", _) => Err("usage: remove <name>".to_string()),
        ("top", [k]) => {
            let k = whole(k).filter(|k| *k >= 1).ok_or(format!("bad number {k}"))?;
            let names: Vec<&str> = book.ranking().iter().take(k as usize).map(|s| s.name.as_str()).collect();
            Ok(if names.is_empty() { vec!["(no students)".to_string()] } else { vec![format!("top: {}", names.join(", "))] })
        }
        ("top", _) => Err("usage: top <k>".to_string()),
        ("report", _) => {
            let lines: Vec<String> = book.ranking().iter().map(|s| s.line()).collect();
            Ok(if lines.is_empty() { vec!["(no students)".to_string()] } else { lines })
        }
        (command, _) => Err(format!("unknown command {command}")),
    }
}

fn main() {
    let mut book = Gradebook::default();
    for raw in io::stdin().lock().lines() {
        let raw = raw.unwrap();
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut book, &words) {
            Ok(lines) => lines.iter().for_each(|l| println!("{l}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("students {}", book.students.len());
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Teori.** Setiap bagian punya satu tugas. Siswa tahu nilai-nilainya sendiri dan cara mendeskripsikan dirinya, jadi aturan pembulatan rata-rata hanya ada di satu method. Buku nilai memiliki map dari nama ke siswa: menambah berarti mencari atau membuat siswanya, menghapus berarti memeriksa namanya ada, dan peringkat adalah pengurutan dengan dua kunci (rata-rata menurun, lalu nama menaik). `run` adalah satu-satunya bagian yang tahu kata-kata perintah, dan ia tidak pernah mencetak error sendiri: ia melaporkannya, lalu loop utama mengubah setiap error menjadi baris `error:`. Karena itu satu perintah yang salah tidak pernah menghentikan program.

**Praktik.** Periksa banyaknya kata sebelum memakainya, dan pastikan nilai hanya berisi angka sebelum diubah menjadi bilangan, supaya `abc` atau `-5` menjadi error yang rapi, bukan crash. Simpan rata-rata sebagai bilangan bulat `a10` sampai saat dicetak; membagi dengan desimal lalu memformatnya membulatkan secara berbeda di tiap bahasa. Untuk peringkat, urutkan berdasarkan rata-rata yang dinegatifkan (atau bandingkan rata-ratanya dengan urutan terbalik), lalu berdasarkan nama.
<!-- /task -->
