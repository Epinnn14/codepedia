import sys; sys.path.insert(0, 'tools/content')
from gen import *
from rsutil import RS
L = 'rust'

exam(L, 'errors', [
  Q(('Which function signature allows `?` on a `ParseIntError` inside it?', 'Signature fungsi mana yang mengizinkan `?` pada `ParseIntError` di dalamnya?'),
    [('`fn f() -> i32`', '`fn f() -> i32`'), ('`fn f() -> Result<i32, ParseIntError>`', '`fn f() -> Result<i32, ParseIntError>`'), ('`fn f()`', '`fn f()`')], 1,
    ('The function must return a compatible Result.', 'Fungsinya harus mengembalikan Result yang cocok.')),
  Q(('What is `unwrap_or(0)` on `Err(e)`?', 'Apa hasil `unwrap_or(0)` pada `Err(e)`?'),
    [('A panic', 'Panic'), ('`0`', '`0`'), ('`e`', '`e`')], 1,
    ('It supplies a fallback.', 'Ia memberi nilai cadangan.')),
  Q(('What does `map_err` change?', 'Apa yang diubah `map_err`?'),
    [('The Ok value', 'Nilai Ok'), ('The Err value', 'Nilai Err'), ('Both', 'Keduanya')], 1,
    ('Use it to turn a library error into your own message or type.', 'Pakai untuk mengubah error pustaka menjadi pesan atau tipe milikmu.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Parse it with `fn parse_line(line: &str) -> Result<(String, u16), ConfigError>` where `ConfigError` is an enum with `MissingEquals`, `EmptyKey` and `BadNumber(String)`, implementing `Display` as `missing '='`, `empty key` and `bad number '<value>'`. Values must fit in `u16`. Print `<key> = <value>` or `line <n>: <error>`, numbering lines from 1.
    ''', '''
    Setiap baris berisi `kunci=nilai`. Parse dengan `fn parse_line(line: &str) -> Result<(String, u16), ConfigError>` dengan `ConfigError` sebuah enum berisi `MissingEquals`, `EmptyKey`, dan `BadNumber(String)`, yang mengimplementasikan `Display` sebagai `missing '='`, `empty key`, dan `bad number '<nilai>'`. Nilainya harus muat di `u16`. Cetak `<kunci> = <nilai>` atau `line <n>: <error>`, dengan nomor baris dimulai dari 1.
    '''),
    RS('''
    use std::fmt;
    use std::io;

    enum ConfigError {
        MissingEquals,
        EmptyKey,
        BadNumber(String),
    }

    impl fmt::Display for ConfigError {
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            @TODO@
            write!(f, "error")
        }
    }

    fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
        Err(ConfigError::MissingEquals)
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for (i, line) in input.lines().enumerate() {
            if let Err(e) = parse_line(line) {
                println!("line {}: {e}", i + 1);
            }
        }
    }
    '''),
    RS('''
    use std::fmt;
    use std::io;

    enum ConfigError {
        MissingEquals,
        EmptyKey,
        BadNumber(String),
    }

    impl fmt::Display for ConfigError {
        fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
            match self {
                ConfigError::MissingEquals => write!(f, "missing '='"),
                ConfigError::EmptyKey => write!(f, "empty key"),
                ConfigError::BadNumber(v) => write!(f, "bad number '{v}'"),
            }
        }
    }

    fn parse_line(line: &str) -> Result<(String, u16), ConfigError> {
        let (key, value) = line.split_once('=').ok_or(ConfigError::MissingEquals)?;
        let key = key.trim();
        if key.is_empty() {
            return Err(ConfigError::EmptyKey);
        }
        let value = value.trim();
        let n = value.parse::<u16>().map_err(|_| ConfigError::BadNumber(value.to_string()))?;
        Ok((key.to_string(), n))
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for (i, line) in input.lines().enumerate() {
            match parse_line(line) {
                Ok((key, value)) => println!("{key} = {value}"),
                Err(e) => println!("line {}: {e}", i + 1),
            }
        }
    }
    '''),
    [('port=8080\nretries = 3\n', 'port = 8080\nretries = 3\n'), ('timeout\n=5\nport=70000\n', "line 1: missing '='\nline 2: empty key\nline 3: bad number '70000'\n"), ('a=1\nb=x\nc=-1\n', "a = 1\nline 2: bad number 'x'\nline 3: bad number '-1'\n")],
    ('''
    **Theory.** An error enum names every way the function can fail, and `Display` turns each into a message. `ok_or` converts the `Option` from `split_once` into a `Result`, and `map_err` replaces the library's `ParseIntError` with our variant, so `?` works on both. 70000 does not fit in `u16` (max 65535), so parsing fails.

    **Practice.** Keep `parse_line` free of printing; `main` decides how to report.
    ''', '''
    **Teori.** Enum error menamai setiap cara fungsi bisa gagal, dan `Display` mengubah masing-masing menjadi pesan. `ok_or` mengonversi `Option` dari `split_once` menjadi `Result`, dan `map_err` mengganti `ParseIntError` milik pustaka dengan varian kita, sehingga `?` bekerja pada keduanya. 70000 tidak muat di `u16` (maks 65535), jadi parse-nya gagal.

    **Praktik.** Jaga `parse_line` bebas dari pencetakan; `main` yang memutuskan cara melapor.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors, all integers. Divide the start by each divisor in turn with integer division. Use `checked_div` and `?` inside `fn chain(nums: &[i64]) -> Option<i64>`; print the result or `undefined` if any divisor is zero. A line with a word that is not a number prints `invalid`.
    ''', '''
    Setiap baris berisi angka awal diikuti pembagi, semuanya bilangan bulat. Bagi angka awal dengan setiap pembagi secara bergiliran memakai pembagian bilangan bulat. Pakai `checked_div` dan `?` di dalam `fn chain(nums: &[i64]) -> Option<i64>`; cetak hasilnya atau `undefined` jika ada pembagi nol. Baris berisi kata yang bukan angka mencetak `invalid`.
    '''),
    RS('''
    use std::io;

    fn chain(nums: &[i64]) -> Option<i64> {
        @TODO@
        nums.first().copied()
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let nums: Vec<i64> = line.split_whitespace().map(|w| w.parse().unwrap()).collect();
            println!("{:?}", chain(&nums));
        }
    }
    '''),
    RS('''
    use std::io;

    fn chain(nums: &[i64]) -> Option<i64> {
        let (first, rest) = nums.split_first()?;
        let mut acc = *first;
        for d in rest {
            acc = acc.checked_div(*d)?;
        }
        Some(acc)
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let parsed: Result<Vec<i64>, _> = line.split_whitespace().map(|w| w.parse::<i64>()).collect();
            match parsed {
                Err(_) => println!("invalid"),
                Ok(nums) => match chain(&nums) {
                    Some(v) => println!("{v}"),
                    None => println!("undefined"),
                },
            }
        }
    }
    '''),
    [('100 2 5\n', '10\n'), ('7 0 3\n-9 2\n', 'undefined\n-4\n'), ('8 two\n42\n', 'invalid\n42\n')],
    ('''
    **Theory.** `checked_div` returns `None` instead of panicking when the divisor is zero; `?` on an `Option` stops the chain right there. Collecting `Result`s into `Result<Vec<_>, _>` rejects the whole line at the first bad word. Integer division truncates toward zero, so -9 / 2 is -4.

    **Practice.** `split_first` separates the start number from the divisors and returns `None` for an empty slice.
    ''', '''
    **Teori.** `checked_div` mengembalikan `None` alih-alih panic ketika pembaginya nol; `?` pada `Option` menghentikan rantainya di situ juga. Meng-collect `Result` ke `Result<Vec<_>, _>` menolak seluruh baris pada kata pertama yang salah. Pembagian bilangan bulat memotong ke arah nol, jadi -9 / 2 adalah -4.

    **Praktik.** `split_first` memisahkan angka awal dari pembaginya dan mengembalikan `None` untuk slice kosong.
    ''')),
])

exam(L, 'modules', [
  Q(('Can code outside `mod shop` read a field declared without `pub`?', 'Bisakah kode di luar `mod shop` membaca field yang dideklarasikan tanpa `pub`?'),
    [('Yes', 'Ya'), ('No', 'Tidak'), ('Only in tests', 'Hanya di tes')], 1,
    ('Fields are private by default even when the struct is pub.', 'Field privat secara bawaan meskipun struct-nya pub.')),
  Q(('What does `use std::collections::BTreeMap;` do?', 'Apa yang dilakukan `use std::collections::BTreeMap;`?'),
    [('Copies the code', 'Menyalin kodenya'), ('Lets you write `BTreeMap` instead of the full path', 'Membuatmu bisa menulis `BTreeMap` alih-alih path lengkapnya'), ('Downloads a crate', 'Mengunduh crate')], 1,
    ('It is only a name shortcut.', 'Itu hanya jalan pintas nama.')),
  Q(('Which file declares a package’s dependencies?', 'File mana yang mendeklarasikan dependensi sebuah package?'),
    [('main.rs', 'main.rs'), ('Cargo.toml', 'Cargo.toml'), ('lib.rs', 'lib.rs')], 1,
    ('`cargo add` edits it for you.', '`cargo add` mengeditnya untukmu.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    Create `mod convert` with public functions `c_to_f`, `f_to_c` and `c_to_k` (all `f64 -> f64`), and a private helper `round1` used by all three to round to one decimal. Each input line is a number and a unit (`C`, `F` or `K` target conversion written as `20 C>F`, `68 F>C`, `0 C>K`); print the converted value with one decimal, or `unsupported`.
    ''', '''
    Buat `mod convert` dengan fungsi publik `c_to_f`, `f_to_c`, dan `c_to_k` (semuanya `f64 -> f64`), serta fungsi bantu privat `round1` yang dipakai ketiganya untuk membulatkan ke satu desimal. Setiap baris masukan berisi angka dan konversi yang dituju, ditulis seperti `20 C>F`, `68 F>C`, `0 C>K`; cetak nilai hasil konversi dengan satu desimal, atau `unsupported`.
    '''),
    RS('''
    use std::io;

    mod convert {
        @TODO@
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let (value, unit) = line.split_once(' ').unwrap();
            let value: f64 = value.parse().unwrap();
            println!("{value} {unit}");
        }
    }
    '''),
    RS('''
    use std::io;

    mod convert {
        fn round1(x: f64) -> f64 {
            (x * 10.0).round() / 10.0
        }

        pub fn c_to_f(c: f64) -> f64 {
            round1(c * 9.0 / 5.0 + 32.0)
        }

        pub fn f_to_c(f: f64) -> f64 {
            round1((f - 32.0) * 5.0 / 9.0)
        }

        pub fn c_to_k(c: f64) -> f64 {
            round1(c + 273.15)
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let (value, unit) = line.split_once(' ').unwrap();
            let value: f64 = value.parse().unwrap();
            let result = match unit.trim() {
                "C>F" => Some(convert::c_to_f(value)),
                "F>C" => Some(convert::f_to_c(value)),
                "C>K" => Some(convert::c_to_k(value)),
                _ => None,
            };
            match result {
                Some(v) => println!("{v:.1}"),
                None => println!("unsupported"),
            }
        }
    }
    '''),
    [('20 C>F\n68 F>C\n', '68.0\n20.0\n'), ('0 C>K\n-40 C>F\n', '273.2\n-40.0\n'), ('100 K>C\n98.6 F>C\n', 'unsupported\n37.0\n')],
    ('''
    **Theory.** Items in a module are private unless marked `pub`, so `main` can call `convert::c_to_f` but not `convert::round1`; the helper can change later without breaking callers. Paths name items from the current module: `convert::c_to_f`.

    **Practice.** `round1` multiplies by 10, rounds and divides back; 273.15 rounds to 273.2.
    ''', '''
    **Teori.** Item di dalam modul bersifat privat kecuali ditandai `pub`, jadi `main` bisa memanggil `convert::c_to_f` tetapi tidak `convert::round1`; fungsi bantu itu bisa berubah nanti tanpa merusak pemanggilnya. Path menamai item dari modul saat ini: `convert::c_to_f`.

    **Praktik.** `round1` mengalikan dengan 10, membulatkan, lalu membagi kembali; 273,15 dibulatkan menjadi 273,2.
    ''')),
  T(('Inventory with private fields', 'Inventaris dengan field privat'),
    ('''
    In `mod store`, define `pub struct Inventory` with a **private** `BTreeMap<String, u32>` and public methods `new`, `add(&mut self, item, qty)`, `take(&mut self, item, qty) -> bool` (false and no change if not enough) and `report(&self) -> String` (`item:qty` pairs joined by spaces, sorted, items with zero removed). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report (or `empty`).
    ''', '''
    Di `mod store`, definisikan `pub struct Inventory` dengan `BTreeMap<String, u32>` yang **privat** dan method publik `new`, `add(&mut self, item, qty)`, `take(&mut self, item, qty) -> bool` (false dan tanpa perubahan jika tidak cukup), serta `report(&self) -> String` (pasangan `item:qty` digabung dengan spasi, terurut, item yang nol dihapus). Baris masukan berupa `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya (atau `empty`).
    '''),
    RS('''
    use std::io;

    mod store {
        use std::collections::BTreeMap;

        pub struct Inventory {
            items: BTreeMap<String, u32>,
        }

        impl Inventory {
            pub fn new() -> Self {
                Inventory { items: BTreeMap::new() }
            }
            @TODO@
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let inv = store::Inventory::new();
        println!("{}", input.lines().count());
    }
    '''),
    RS('''
    use std::io;

    mod store {
        use std::collections::BTreeMap;

        pub struct Inventory {
            items: BTreeMap<String, u32>,
        }

        impl Inventory {
            pub fn new() -> Self {
                Inventory { items: BTreeMap::new() }
            }

            pub fn add(&mut self, item: &str, qty: u32) {
                *self.items.entry(item.to_string()).or_insert(0) += qty;
            }

            pub fn take(&mut self, item: &str, qty: u32) -> bool {
                match self.items.get_mut(item) {
                    Some(have) if *have >= qty => {
                        *have -= qty;
                        if *have == 0 {
                            self.items.remove(item);
                        }
                        true
                    }
                    _ => false,
                }
            }

            pub fn report(&self) -> String {
                let parts: Vec<String> = self.items.iter().map(|(k, v)| format!("{k}:{v}")).collect();
                if parts.is_empty() { "empty".to_string() } else { parts.join(" ") }
            }
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut inv = store::Inventory::new();
        for line in input.lines() {
            let p: Vec<&str> = line.split_whitespace().collect();
            let qty: u32 = p[2].parse().unwrap();
            if p[0] == "add" {
                inv.add(p[1], qty);
            } else if !inv.take(p[1], qty) {
                println!("no");
            }
        }
        println!("{}", inv.report());
    }
    '''),
    [('add rice 5\nadd tea 2\ntake rice 3\n', 'rice:2 tea:2\n'), ('add salt 1\ntake salt 2\ntake sugar 1\ntake salt 1\n', 'no\nno\nempty\n'), ('add b 1\nadd a 4\nadd b 2\ntake a 4\n', 'b:3\n')],
    ('''
    **Theory.** Keeping the map private means the only way to change stock is through `add` and `take`, so the rules (never below zero, remove empty items) cannot be bypassed. A match guard `Some(have) if *have >= qty` combines "exists" and "enough" in one arm.

    **Practice.** The `BTreeMap` keeps the report sorted without an extra step.
    ''', '''
    **Teori.** Menjaga map tetap privat berarti satu-satunya cara mengubah stok adalah lewat `add` dan `take`, sehingga aturannya (tidak pernah di bawah nol, hapus item yang kosong) tidak bisa dilewati. Match guard `Some(have) if *have >= qty` menggabungkan "ada" dan "cukup" dalam satu cabang.

    **Praktik.** `BTreeMap` menjaga laporan tetap terurut tanpa langkah tambahan.
    ''')),
])

exam(L, 'files', [
  Q(('What does `fs::write("a.txt", s)` do when a.txt exists?', 'Apa yang dilakukan `fs::write("a.txt", s)` ketika a.txt sudah ada?'),
    [('Appends', 'Menambahkan di akhir'), ('Replaces the contents', 'Mengganti isinya'), ('Returns an error', 'Mengembalikan error')], 1,
    ('Use OpenOptions with append(true) to add.', 'Pakai OpenOptions dengan append(true) untuk menambahkan.')),
  Q(('What does `BufReader::lines()` yield?', 'Apa yang dihasilkan `BufReader::lines()`?'),
    [('`String` with the newline', '`String` beserta newline'), ('`io::Result<String>` without the newline', '`io::Result<String>` tanpa newline'), ('Bytes', 'Byte')], 1,
    ('Each read can fail, so each line is a Result.', 'Setiap pembacaan bisa gagal, jadi setiap baris adalah Result.')),
  Q(('Which value tells a missing file apart from other IO errors?', 'Nilai mana yang membedakan file yang tidak ada dari error IO lain?'),
    [('`e.kind() == ErrorKind::NotFound`', '`e.kind() == ErrorKind::NotFound`'), ('The message text', 'Teks pesannya'), ('The line number', 'Nomor barisnya')], 0,
    ('Kinds are stable across systems.', 'Kind stabil di semua sistem.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line, trimmed, to `notes.txt`, one per line, numbering them as `<n>. <text>`. Then append a final line `(<count> notes)` using `OpenOptions`. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris masukan yang tidak kosong, setelah di-trim, ke `notes.txt`, satu per baris, dengan nomor `<n>. <teks>`. Lalu tambahkan baris terakhir `(<jumlah> notes)` memakai `OpenOptions`. Terakhir baca file itu kembali lalu cetak apa adanya.
    '''),
    RS('''
    use std::fs;
    use std::io;

    fn main() -> io::Result<()> {
        let input = io::read_to_string(io::stdin())?;
        @TODO@
        print!("{}", fs::read_to_string("notes.txt").unwrap_or_default());
        Ok(())
    }
    '''),
    RS('''
    use std::fs::{self, OpenOptions};
    use std::io::{self, Write};

    fn main() -> io::Result<()> {
        let input = io::read_to_string(io::stdin())?;
        let notes: Vec<&str> = input.lines().map(str::trim).filter(|l| !l.is_empty()).collect();
        let mut text = String::new();
        for (i, note) in notes.iter().enumerate() {
            text += &format!("{}. {}\\n", i + 1, note);
        }
        fs::write("notes.txt", text)?;
        let mut file = OpenOptions::new().append(true).open("notes.txt")?;
        writeln!(file, "({} notes)", notes.len())?;
        print!("{}", fs::read_to_string("notes.txt")?);
        Ok(())
    }
    '''),
    [('buy rice\n\n  call Budi  \n', '1. buy rice\n2. call Budi\n(2 notes)\n'), ('one\n', '1. one\n(1 notes)\n'), ('\n\nx\ny\nz\n', '1. x\n2. y\n3. z\n(3 notes)\n')],
    ('''
    **Theory.** `fs::write` creates or replaces the file, so running the program twice gives the same result. `OpenOptions::new().append(true)` opens the existing file for adding at the end, and `writeln!` works on any `Write`. Returning `io::Result<()>` from `main` lets `?` handle every IO step.

    **Practice.** Filtering empty lines before numbering keeps the numbers consecutive.
    ''', '''
    **Teori.** `fs::write` membuat atau mengganti file, jadi menjalankan program dua kali memberi hasil yang sama. `OpenOptions::new().append(true)` membuka file yang sudah ada untuk menambahkan di akhir, dan `writeln!` bisa dipakai pada `Write` apa pun. Mengembalikan `io::Result<()>` dari `main` membuat `?` menangani setiap langkah IO.

    **Praktik.** Menyaring baris kosong sebelum memberi nomor menjaga nomornya tetap berurutan.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back line by line with `BufReader`, skipping the header. Lines that do not have two fields or a numeric temperature are counted as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Masukannya adalah teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali baris demi baris dengan `BufReader`, lewati header-nya. Baris yang tidak punya dua field atau suhunya bukan angka dihitung sebagai buruk. Cetak `<kota> avg <a>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    RS('''
    use std::fs::{self, File};
    use std::io::{self, BufRead, BufReader};

    fn main() -> io::Result<()> {
        let input = io::read_to_string(io::stdin())?;
        fs::write("temps.csv", input)?;
        let reader = BufReader::new(File::open("temps.csv")?);
        for line in reader.lines().skip(1) {
            let line = line?;
            @TODO@
            println!("{line}");
        }
        Ok(())
    }
    '''),
    RS('''
    use std::collections::BTreeMap;
    use std::fs::{self, File};
    use std::io::{self, BufRead, BufReader};

    fn main() -> io::Result<()> {
        let input = io::read_to_string(io::stdin())?;
        fs::write("temps.csv", input)?;
        let reader = BufReader::new(File::open("temps.csv")?);
        let mut sums: BTreeMap<String, (f64, u32)> = BTreeMap::new();
        let mut bad = 0;
        for line in reader.lines().skip(1) {
            let line = line?;
            let fields: Vec<&str> = line.split(',').map(str::trim).collect();
            match fields[..] {
                [city, temp] => match temp.parse::<f64>() {
                    Ok(t) => {
                        let e = sums.entry(city.to_string()).or_insert((0.0, 0));
                        e.0 += t;
                        e.1 += 1;
                    }
                    Err(_) => bad += 1,
                },
                _ => bad += 1,
            }
        }
        for (city, (sum, n)) in &sums {
            println!("{city} avg {:.1}", sum / *n as f64);
        }
        println!("bad lines: {bad}");
        Ok(())
    }
    '''),
    [('city,temp\nJakarta,31\nBandung,24\nJakarta,33.5\n', 'Bandung avg 24.0\nJakarta avg 32.2\nbad lines: 0\n'), ('city,temp\nMedan,x\nSurabaya,32,1\nMedan,30\n', 'Medan avg 30.0\nbad lines: 2\n'), ('city,temp\n', 'bad lines: 0\n')],
    ('''
    **Theory.** `BufReader::lines()` reads the file in blocks and yields one `io::Result<String>` per line, so `?` handles read errors. `skip(1)` drops the header. Matching the field slice against `[city, temp]` accepts exactly two fields; anything else is a bad line. A `BTreeMap` of (sum, count) builds the averages and keeps cities sorted.

    **Practice.** 32.25 prints as `32.2`: Rust rounds the binary value, and 32.25 sits exactly halfway, where it rounds to even.
    ''', '''
    **Teori.** `BufReader::lines()` membaca file per blok dan menghasilkan satu `io::Result<String>` per baris, sehingga `?` menangani error pembacaan. `skip(1)` membuang header. Mencocokkan slice field dengan `[city, temp]` menerima tepat dua field; selain itu baris buruk. `BTreeMap` berisi (jumlah, banyaknya) membangun rata-rata dan menjaga kota tetap terurut.

    **Praktik.** 32,25 tercetak sebagai `32.2`: Rust membulatkan nilai binernya, dan 32,25 tepat berada di tengah, yang dibulatkan ke genap.
    ''')),
])

exam(L, 'functional', [
  Q(('What does `(1..=4).map(|x| x * x).sum::<u32>()` return?', 'Apa yang dikembalikan `(1..=4).map(|x| x * x).sum::<u32>()`?'),
    [('10', '10'), ('30', '30'), ('16', '16')], 1,
    ('1 + 4 + 9 + 16.', '1 + 4 + 9 + 16.')),
  Q(('What does `filter` receive for an iterator over `&i32`?', 'Apa yang diterima `filter` untuk iterator berisi `&i32`?'),
    [('`i32`', '`i32`'), ('`&&i32`', '`&&i32`'), ('`&mut i32`', '`&mut i32`')], 1,
    ('filter borrows each item, so patterns like `|&&x|` appear.', 'filter meminjam setiap item, jadi pola seperti `|&&x|` muncul.')),
  Q(('Which closure trait lets a closure be called many times while changing captured state?', 'Trait closure mana yang membuat closure bisa dipanggil berkali-kali sambil mengubah state yang ditangkap?'),
    [('`Fn`', '`Fn`'), ('`FnMut`', '`FnMut`'), ('`FnOnce`', '`FnOnce`')], 1,
    ('FnOnce can be called only once.', 'FnOnce hanya bisa dipanggil sekali.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using iterator methods (no explicit `for` loop over the orders), print: the total of `paid` orders, the number of `cancelled` orders, the largest single paid order as `<customer> <amount>` (first one on ties), and the customers with paid orders, unique and sorted, joined by commas (`none` if there are none). Print each answer on its own line with the labels `paid total`, `cancelled`, `largest` (or `largest none`) and `customers`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan method iterator (tanpa loop `for` eksplisit atas pesanan), cetak: total pesanan berstatus `paid`, jumlah pesanan `cancelled`, pesanan lunas tunggal terbesar sebagai `<pelanggan> <jumlah>` (yang pertama bila seri), dan pelanggan yang punya pesanan lunas, unik dan terurut, digabung dengan koma (`none` jika tidak ada). Cetak setiap jawaban di barisnya sendiri dengan label `paid total`, `cancelled`, `largest` (atau `largest none`), dan `customers`.
    '''),
    RS('''
    use std::io;

    struct Order<'a> {
        customer: &'a str,
        amount: u64,
        status: &'a str,
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let orders: Vec<Order> = input
            .lines()
            .map(|l| {
                let p: Vec<&str> = l.split_whitespace().collect();
                Order { customer: p[0], amount: p[1].parse().unwrap(), status: p[2] }
            })
            .collect();
        @TODO@
        println!("{}", orders.len());
    }
    '''),
    RS('''
    use std::collections::BTreeSet;
    use std::io;

    struct Order<'a> {
        customer: &'a str,
        amount: u64,
        status: &'a str,
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let orders: Vec<Order> = input
            .lines()
            .map(|l| {
                let p: Vec<&str> = l.split_whitespace().collect();
                Order { customer: p[0], amount: p[1].parse().unwrap(), status: p[2] }
            })
            .collect();
        let paid: Vec<&Order> = orders.iter().filter(|o| o.status == "paid").collect();
        println!("paid total {}", paid.iter().map(|o| o.amount).sum::<u64>());
        println!("cancelled {}", orders.iter().filter(|o| o.status == "cancelled").count());
        let biggest = paid.iter().rev().max_by_key(|o| o.amount);
        match biggest {
            Some(o) => println!("largest {} {}", o.customer, o.amount),
            None => println!("largest none"),
        }
        let names: BTreeSet<&str> = paid.iter().map(|o| o.customer).collect();
        let list: Vec<&str> = names.into_iter().collect();
        println!("customers {}", if list.is_empty() { "none".to_string() } else { list.join(",") });
    }
    '''),
    [('ana 50000 paid\nbudi 20000 cancelled\nana 75000 paid\ncici 75000 paid\n', 'paid total 200000\ncancelled 1\nlargest ana 75000\ncustomers ana,cici\n'),
     ('dedi 10 pending\n', 'paid total 0\ncancelled 0\nlargest none\ncustomers none\n'),
     ('zed 5 paid\namy 9 paid\namy 1 cancelled\n', 'paid total 14\ncancelled 1\nlargest amy 9\ncustomers amy,zed\n')],
    ('''
    **Theory.** Each answer is one pipeline: `filter` then `sum`, `filter` then `count`, `map` then `collect` into a `BTreeSet` for unique sorted names. `max_by_key` returns the **last** maximum on ties, so iterating in reverse with `rev()` makes it return the first one.

    **Practice.** Collect the paid orders once as references (`Vec<&Order>`) and reuse them instead of filtering three times.
    ''', '''
    **Teori.** Setiap jawaban adalah satu pipeline: `filter` lalu `sum`, `filter` lalu `count`, `map` lalu `collect` ke `BTreeSet` untuk nama yang unik dan terurut. `max_by_key` mengembalikan maksimum **terakhir** bila seri, jadi beriterasi terbalik dengan `rev()` membuatnya mengembalikan yang pertama.

    **Praktik.** Kumpulkan pesanan lunas sekali sebagai referensi (`Vec<&Order>`) lalu pakai ulang, alih-alih menyaring tiga kali.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `Vec<Box<dyn Fn(i64) -> i64>>` from the steps, then fold `x` through them, printing `<step> -> <value>` after each. Unknown steps print `skip <step>` and are left out.
    ''', '''
    Baris pertama berisi angka `x`; baris kedua mendaftar langkah yang dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `Vec<Box<dyn Fn(i64) -> i64>>` dari langkah-langkah itu, lalu lipat `x` melewatinya, cetak `<langkah> -> <nilai>` setelah masing-masing. Langkah yang tidak dikenal mencetak `skip <langkah>` dan tidak disertakan.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let x: i64 = lines.next().unwrap().trim().parse().unwrap();
        let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
        @TODO@
        println!("{x} {}", steps.len());
    }
    '''),
    RS('''
    use std::io;

    fn make(step: &str) -> Option<Box<dyn Fn(i64) -> i64>> {
        let (name, arg) = step.split_once(':').unwrap_or((step, ""));
        let n: Option<i64> = arg.parse().ok();
        match (name, n) {
            ("add", Some(n)) => Some(Box::new(move |v| v + n)),
            ("mul", Some(n)) => Some(Box::new(move |v| v * n)),
            ("neg", None) => Some(Box::new(|v: i64| -v)),
            ("sq", None) => Some(Box::new(|v: i64| v * v)),
            _ => None,
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let x: i64 = lines.next().unwrap().trim().parse().unwrap();
        let steps: Vec<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        let mut fns: Vec<(&str, Box<dyn Fn(i64) -> i64>)> = Vec::new();
        for step in steps {
            match make(step) {
                Some(f) => fns.push((step, f)),
                None => println!("skip {step}"),
            }
        }
        let result = fns.iter().fold(x, |v, (name, f)| {
            let next = f(v);
            println!("{name} -> {next}");
            next
        });
        println!("result {result}");
    }
    '''),
    [('3\nadd:2 mul:4 neg\n', 'add:2 -> 5\nmul:4 -> 20\nneg -> -20\nresult -20\n'), ('5\nsq pow:2 add:x add:-1\n', 'skip pow:2\nskip add:x\nsq -> 25\nadd:-1 -> 24\nresult 24\n'), ('7\n', 'result 7\n')],
    ('''
    **Theory.** Every closure has its own type, so a list of different closures stores them boxed as `Box<dyn Fn(i64) -> i64>`. `move |v| v + n` copies `n` into the closure, which must outlive `make`. `fold` threads one value through all steps: it starts with `x` and replaces it with each step's result.

    **Practice.** Matching the tuple `(name, n)` rejects `add` without a valid number and `neg` with one in a single place.
    ''', '''
    **Teori.** Setiap closure punya tipenya sendiri, jadi list berisi closure berbeda menyimpannya dalam box sebagai `Box<dyn Fn(i64) -> i64>`. `move |v| v + n` menyalin `n` ke dalam closure, yang harus hidup lebih lama dari `make`. `fold` mengalirkan satu nilai melewati semua langkah: dimulai dengan `x` lalu menggantinya dengan hasil setiap langkah.

    **Praktik.** Mencocokkan tuple `(name, n)` menolak `add` tanpa angka yang sah dan `neg` yang berangka di satu tempat saja.
    ''')),
])
