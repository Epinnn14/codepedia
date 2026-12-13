import sys; sys.path.insert(0, 'tools/content')
from gen import *
from rsutil import RS
L = 'rust'

exam(L, 'input-output', [
  Q(('What does `read_line` leave at the end of the string?', 'Apa yang ditinggalkan `read_line` di akhir string?'),
    [('Nothing', 'Tidak ada'), ('The newline character', 'Karakter baris baru'), ('A space', 'Sebuah spasi')], 1,
    ('Call trim() before parsing.', 'Panggil trim() sebelum parse.')),
  Q(('What does `{:>8.2}` do to 3.14159?', 'Apa yang dilakukan `{:>8.2}` pada 3.14159?'),
    [('Right-aligns `3.14` in 8 columns', 'Meratakan kanan `3.14` dalam 8 kolom'), ('Prints 8 decimals', 'Mencetak 8 desimal'), ('Left-aligns it', 'Meratakan kiri')], 0,
    ('Width, then precision after the dot.', 'Lebar, lalu presisi setelah titik.')),
  Q(('Where does `eprintln!` write?', 'Ke mana `eprintln!` menulis?'),
    [('stdout', 'stdout'), ('stderr', 'stderr'), ('A file', 'Sebuah file')], 1,
    ('Keep diagnostics out of the real output.', 'Jauhkan pesan diagnostik dari output utama.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris masukan berisi `nama jumlah harga`. Cetak satu baris per item: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 diikuti total keseluruhan rata kanan dalam 8.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut grand = 0;
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let qty: u64 = parts[1].parse().unwrap();
            let price: u64 = parts[2].parse().unwrap();
            grand += qty * price;
            @TODO@
        }
        println!("{grand}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut grand = 0;
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let qty: u64 = parts[1].parse().unwrap();
            let price: u64 = parts[2].parse().unwrap();
            grand += qty * price;
            println!("{:<8}{:>3} {:>8}", parts[0], qty, qty * price);
        }
        println!("{}", "-".repeat(20));
        println!("{:<12}{:>8}", "TOTAL", grand);
    }
    '''),
    [('tea 2 5000\ncake 1 18000\n', 'tea       2    10000\ncake      1    18000\n--------------------\nTOTAL          28000\n'),
     ('rice 10 12500\n', 'rice     10   125000\n--------------------\nTOTAL         125000\n'),
     ('a 1 1\nb 2 2\nc 3 3\n', 'a         1        1\nb         2        4\nc         3        9\n--------------------\nTOTAL             14\n')],
    ('''
    **Theory.** In a format spec `<` aligns left, `>` aligns right, and the number is the minimum width; longer values are never cut. Columns line up because every row uses the same widths: 8 + 3 + 1 + 8 = 20, matching the separator.

    **Practice.** `"-".repeat(20)` avoids typing the line by hand.
    ''', '''
    **Teori.** Di spesifikasi format, `<` meratakan kiri, `>` meratakan kanan, dan angkanya adalah lebar minimum; nilai yang lebih panjang tidak pernah dipotong. Kolom-kolomnya sejajar karena setiap baris memakai lebar yang sama: 8 + 3 + 1 + 8 = 20, sama dengan garis pemisahnya.

    **Praktik.** `"-".repeat(20)` menghindari mengetik garisnya secara manual.
    ''')),
  T(('Average of numbers', 'Rata-rata angka'),
    ('''
    The input holds numbers separated by spaces and newlines (possibly with blank lines). Print `count <n>`, `sum <s>` with two decimals, and `avg <a>` with two decimals. If there are no numbers, print `no data`.
    ''', '''
    Masukan berisi angka yang dipisahkan spasi dan baris baru (mungkin ada baris kosong). Cetak `count <n>`, `sum <s>` dengan dua desimal, dan `avg <a>` dengan dua desimal. Jika tidak ada angka, cetak `no data`.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let nums: Vec<f64> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
        @TODO@
        println!("{}", nums.len());
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let nums: Vec<f64> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
        if nums.is_empty() {
            println!("no data");
            return;
        }
        let sum: f64 = nums.iter().sum();
        println!("count {}", nums.len());
        println!("sum {sum:.2}");
        println!("avg {:.2}", sum / nums.len() as f64);
    }
    '''),
    [('1 2 3\n4\n', 'count 4\nsum 10.00\navg 2.50\n'), ('2.5\n\n7.25 -1\n', 'count 3\nsum 8.75\navg 2.92\n'), ('', 'no data\n')],
    ('''
    **Theory.** Reading all of stdin with `io::read_to_string` and splitting on whitespace handles any mix of spaces, newlines and blank lines. Dividing by `nums.len()` needs `as f64` because Rust never converts numbers implicitly.

    **Practice.** Check for empty input first: an average of nothing would be `NaN`.
    ''', '''
    **Teori.** Membaca seluruh stdin dengan `io::read_to_string` lalu memecah di whitespace menangani campuran spasi, baris baru, dan baris kosong. Membagi dengan `nums.len()` butuh `as f64` karena Rust tidak pernah mengonversi angka secara implisit.

    **Praktik.** Periksa masukan kosong lebih dulu: rata-rata dari ketiadaan akan menjadi `NaN`.
    ''')),
])

exam(L, 'conditionals', [
  Q(('Is `if` an expression in Rust?', 'Apakah `if` sebuah ekspresi di Rust?'),
    [('Yes, `let x = if c { 1 } else { 2 };` works', 'Ya, `let x = if c { 1 } else { 2 };` bisa dipakai'), ('No', 'Tidak'), ('Only with `match`', 'Hanya dengan `match`')], 0,
    ('Both branches must have the same type.', 'Kedua cabang harus bertipe sama.')),
  Q(('What must a `match` on an integer cover?', 'Apa yang harus dicakup `match` pada bilangan bulat?'),
    [('Only the values you care about', 'Hanya nilai yang kamu pedulikan'), ('Every possible value, usually with `_`', 'Setiap nilai yang mungkin, biasanya dengan `_`'), ('Exactly three arms', 'Tepat tiga cabang')], 1,
    ('match is exhaustive.', 'match bersifat menyeluruh.')),
  Q(('Does `if 1 { … }` compile?', 'Apakah `if 1 { … }` bisa dikompilasi?'),
    [('Yes', 'Ya'), ('No, the condition must be a bool', 'Tidak, kondisinya harus bool'), ('Only in unsafe code', 'Hanya di kode unsafe')], 1,
    ('Write `if n != 0`.', 'Tulis `if n != 0`.')),
], [
  T(('Grade letters', 'Nilai huruf'),
    ('''
    Each line has a score. Print `<score> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`.
    ''', '''
    Setiap baris berisi sebuah skor. Cetak `<skor> <huruf>` dengan 85 sampai 100 `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Skor di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let line = line.trim();
            @TODO@
            println!("{line}");
        }
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let line = line.trim();
            let letter = match line.parse::<i32>() {
                Ok(85..=100) => "A",
                Ok(70..=84) => "B",
                Ok(55..=69) => "C",
                Ok(0..=54) => "D",
                _ => "invalid",
            };
            println!("{line} {letter}");
        }
    }
    '''),
    [('90\n70\n69\n0\n', '90 A\n70 B\n69 C\n0 D\n'), ('101\n-5\nabc\n', '101 invalid\n-5 invalid\nabc invalid\n'), ('85\n84\n55\n54\n100\n', '85 A\n84 B\n55 C\n54 D\n100 A\n')],
    ('''
    **Theory.** `match` can test a `Result` and a range at once: `Ok(85..=100)` matches only a successful parse inside the inclusive range. The final `_` covers both parse errors and out-of-range numbers, so the match is exhaustive.

    **Practice.** Test the boundaries (84 and 85, 54 and 55): off-by-one mistakes live there.
    ''', '''
    **Teori.** `match` bisa menguji `Result` dan rentang sekaligus: `Ok(85..=100)` hanya cocok dengan parse yang berhasil di dalam rentang inklusif itu. `_` terakhir mencakup error parse dan angka di luar rentang, sehingga match-nya menyeluruh.

    **Praktik.** Uji batasnya (84 dan 85, 54 dan 55): kesalahan selisih satu bersembunyi di sana.
    ''')),
  T(('Shipping cost', 'Ongkos kirim'),
    ('''
    Each line is `weight_kg zone` where zone is `local`, `island` or `abroad`. Cost: local 10000 per kg, island 25000 per kg, abroad 90000 per kg, with weight rounded **up** to a whole kg and a minimum of 1 kg. Orders of 10 kg or more get 10% off (rounded down). Print the cost, or `unknown zone` for any other zone.
    ''', '''
    Setiap baris berisi `berat_kg zona` dengan zona `local`, `island`, atau `abroad`. Biaya: local 10000 per kg, island 25000 per kg, abroad 90000 per kg, dengan berat dibulatkan **ke atas** ke kg utuh dan minimal 1 kg. Kiriman 10 kg atau lebih mendapat potongan 10% (dibulatkan ke bawah). Cetak biayanya, atau `unknown zone` untuk zona lain.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let weight: f64 = parts[0].parse().unwrap();
            let zone = parts[1];
            @TODO@
            println!("{weight} {zone}");
        }
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let weight: f64 = parts[0].parse().unwrap();
            let zone = parts[1];
            let rate = match zone {
                "local" => 10_000,
                "island" => 25_000,
                "abroad" => 90_000,
                _ => {
                    println!("unknown zone");
                    continue;
                }
            };
            let kg = (weight.ceil() as u64).max(1);
            let mut cost = kg * rate;
            if kg >= 10 {
                cost -= cost / 10;
            }
            println!("{cost}");
        }
    }
    '''),
    [('2.3 local\n0.2 island\n', '30000\n25000\n'), ('9.5 abroad\n10 local\n', '810000\n90000\n'), ('1 moon\n12.01 island\n', 'unknown zone\n292500\n')],
    ('''
    **Theory.** `ceil()` rounds a float up; `as u64` then converts it. `max(1)` enforces the minimum without an `if`. A `match` arm may run a block that ends with `continue`, so the unknown zone skips the rest of the loop body.

    **Practice.** The discount uses the rounded weight: 9.5 kg is charged as 10 kg, so it gets 10% off (900000 - 90000 = 810000).
    ''', '''
    **Teori.** `ceil()` membulatkan float ke atas; `as u64` lalu mengonversinya. `max(1)` menegakkan batas minimum tanpa `if`. Sebuah cabang `match` boleh menjalankan blok yang diakhiri `continue`, sehingga zona tak dikenal melewati sisa badan loop.

    **Praktik.** Potongan harga memakai berat yang sudah dibulatkan: 9,5 kg dihitung 10 kg, jadi mendapat potongan 10% (900000 - 90000 = 810000).
    ''')),
])

exam(L, 'loops', [
  Q(('What does `for i in 1..5` produce?', 'Apa yang dihasilkan `for i in 1..5`?'),
    [('1 to 5', '1 sampai 5'), ('1 to 4', '1 sampai 4'), ('0 to 5', '0 sampai 5')], 1,
    ('Use `1..=5` to include 5.', 'Pakai `1..=5` untuk menyertakan 5.')),
  Q(('What can `break value` do inside `loop`?', 'Apa yang bisa dilakukan `break nilai` di dalam `loop`?'),
    [('Return a value from the loop expression', 'Mengembalikan nilai dari ekspresi loop'), ('Nothing, it is an error', 'Tidak ada, itu error'), ('Skip one iteration', 'Melewati satu iterasi')], 0,
    ('`let x = loop { … break 5; };`', '`let x = loop { … break 5; };`')),
  Q(('How do you break out of an outer loop from an inner one?', 'Bagaimana keluar dari loop luar dari dalam loop dalam?'),
    [('`break outer;` with a label `\'outer:`', '`break outer;` dengan label `\'outer:`'), ('It is impossible', 'Tidak mungkin'), ('`return` only', 'Hanya `return`')], 0,
    ('Labels start with an apostrophe.', 'Label diawali tanda petik tunggal.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap angka rata kanan dalam 4 kolom.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let n: u32 = input.trim().parse().unwrap();
        @TODO@
        println!("{n}");
    }
    '''),
    RS('''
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
    '''),
    [('3\n', '   1   2   3\n   2   4   6\n   3   6   9\n'), ('1\n', '   1\n'), ('4\n', '   1   2   3   4\n   2   4   6   8\n   3   6   9  12\n   4   8  12  16\n')],
    ('''
    **Theory.** Nested loops run the inner loop completely for each turn of the outer loop. `1..=n` is an inclusive range, so the table includes `n` itself.

    **Practice.** Build each row in a `String` and print it once, or use `print!` inside and `println!()` after the inner loop.
    ''', '''
    **Teori.** Loop bersarang menjalankan loop dalam sampai habis untuk setiap putaran loop luar. `1..=n` adalah rentang inklusif, jadi tabelnya menyertakan `n` itu sendiri.

    **Praktik.** Bangun setiap baris dalam `String` lalu cetak sekali, atau pakai `print!` di dalam dan `println!()` setelah loop dalam.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let start: u64 = line.trim().parse().unwrap();
            @TODO@
            println!("{start}");
        }
    }
    '''),
    RS('''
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
    '''),
    [('6\n', '6: 8 steps, peak 16\n'), ('1\n7\n', '1: 0 steps, peak 1\n7: 16 steps, peak 52\n'), ('27\n', '27: 111 steps, peak 9232\n')],
    ('''
    **Theory.** `while` fits when the number of turns is unknown in advance; the condition is checked before each turn, so `1` takes zero steps. Tracking a running maximum needs a variable initialised to the start value.

    **Practice.** `if … else` as an expression computes the next value in one line; `u64` leaves room for the peak.
    ''', '''
    **Teori.** `while` cocok ketika jumlah putaran tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi `1` butuh nol langkah. Melacak maksimum berjalan butuh variabel yang diawali dengan nilai awal.

    **Praktik.** `if … else` sebagai ekspresi menghitung nilai berikutnya dalam satu baris; `u64` memberi ruang untuk puncaknya.
    ''')),
])

exam(L, 'functions', [
  Q(('What does a function return when its last line is `a + b` without a semicolon?', 'Apa yang dikembalikan fungsi yang baris terakhirnya `a + b` tanpa titik koma?'),
    [('Nothing', 'Tidak ada'), ('The value of `a + b`', 'Nilai `a + b`'), ('A compile error always', 'Selalu error kompilasi')], 1,
    ('The final expression is the return value.', 'Ekspresi terakhir adalah nilai kembaliannya.')),
  Q(('Must parameter types be written?', 'Apakah tipe parameter wajib ditulis?'),
    [('Yes, always', 'Ya, selalu'), ('No, they are inferred', 'Tidak, disimpulkan otomatis'), ('Only for strings', 'Hanya untuk string')], 0,
    ('Signatures are the contract between functions.', 'Signature adalah kontrak antar fungsi.')),
  Q(('How does a function return two values?', 'Bagaimana fungsi mengembalikan dua nilai?'),
    [('It cannot', 'Tidak bisa'), ('Return a tuple like `(u32, u32)`', 'Kembalikan tuple seperti `(u32, u32)`'), ('Use two return statements', 'Pakai dua pernyataan return')], 1,
    ('Destructure it with `let (a, b) = f();`.', 'Destructure dengan `let (a, b) = f();`.')),
], [
  T(('Prime checker', 'Pengecek bilangan prima'),
    ('''
    Write `fn is_prime(n: u64) -> bool` and use it: for each input line `n` print `<n> prime` or `<n> not prime`. Then, after all lines, print `primes: <count>`.
    ''', '''
    Tulis `fn is_prime(n: u64) -> bool` lalu pakai: untuk setiap baris masukan `n` cetak `<n> prime` atau `<n> not prime`. Lalu, setelah semua baris, cetak `primes: <jumlah>`.
    '''),
    RS('''
    use std::io;

    fn is_prime(n: u64) -> bool {
        @TODO@
        n == 2
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let n: u64 = line.trim().parse().unwrap();
            println!("{n} {}", is_prime(n));
        }
    }
    '''),
    RS('''
    use std::io;

    fn is_prime(n: u64) -> bool {
        if n < 2 {
            return false;
        }
        let mut d = 2;
        while d * d <= n {
            if n % d == 0 {
                return false;
            }
            d += 1;
        }
        true
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut count = 0;
        for line in input.lines() {
            let n: u64 = line.trim().parse().unwrap();
            if is_prime(n) {
                count += 1;
                println!("{n} prime");
            } else {
                println!("{n} not prime");
            }
        }
        println!("primes: {count}");
    }
    '''),
    [('2\n9\n13\n', '2 prime\n9 not prime\n13 prime\nprimes: 2\n'), ('0\n1\n', '0 not prime\n1 not prime\nprimes: 0\n'), ('97\n1000000007\n1000000008\n', '97 prime\n1000000007 prime\n1000000008 not prime\nprimes: 2\n')],
    ('''
    **Theory.** A divisor larger than √n pairs with one smaller than √n, so testing `d * d <= n` is enough; for 1 000 000 007 that is about 31 623 tries instead of a billion. `return` leaves early; the final `true` is the tail expression.

    **Practice.** Handle 0 and 1 first: they are not prime, and the loop would wrongly accept them.
    ''', '''
    **Teori.** Pembagi yang lebih besar dari √n berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji `d * d <= n` sudah cukup; untuk 1 000 000 007 itu sekitar 31 623 percobaan, bukan satu miliar. `return` keluar lebih awal; `true` terakhir adalah ekspresi ekor.

    **Praktik.** Tangani 0 dan 1 lebih dulu: keduanya bukan prima, dan loop-nya akan salah menerimanya.
    ''')),
  T(('Min, max and mean', 'Min, maks, dan rata-rata'),
    ('''
    Write `fn stats(values: &[i64]) -> Option<(i64, i64, f64)>` returning the minimum, maximum and mean, or `None` for an empty slice. Each input line holds space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with the mean to one decimal, or `empty`.
    ''', '''
    Tulis `fn stats(values: &[i64]) -> Option<(i64, i64, f64)>` yang mengembalikan minimum, maksimum, dan rata-rata, atau `None` untuk slice kosong. Setiap baris masukan berisi bilangan bulat dipisah spasi (mungkin tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan rata-rata satu desimal, atau `empty`.
    '''),
    RS('''
    use std::io;

    fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
        @TODO@
        None
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let nums: Vec<i64> = line.split_whitespace().map(|w| w.parse().unwrap()).collect();
            println!("{:?}", stats(&nums));
        }
    }
    '''),
    RS('''
    use std::io;

    fn stats(values: &[i64]) -> Option<(i64, i64, f64)> {
        let min = *values.iter().min()?;
        let max = *values.iter().max()?;
        let mean = values.iter().sum::<i64>() as f64 / values.len() as f64;
        Some((min, max, mean))
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let nums: Vec<i64> = line.split_whitespace().map(|w| w.parse().unwrap()).collect();
            match stats(&nums) {
                Some((min, max, mean)) => println!("min={min} max={max} mean={mean:.1}"),
                None => println!("empty"),
            }
        }
    }
    '''),
    [('3 9 4\n', 'min=3 max=9 mean=5.3\n'), ('-5 5\n7\n', 'min=-5 max=5 mean=0.0\nmin=7 max=7 mean=7.0\n'), ('1\n\n2 2 3\n', 'min=1 max=1 mean=1.0\nempty\nmin=2 max=3 mean=2.3\n')],
    ('''
    **Theory.** Taking `&[i64]` lets the function accept a `Vec`, an array or part of one without copying. `iter().min()` returns `None` on an empty slice, and `?` turns that into the function's `None`, so there is no separate emptiness check. A tuple returns three values at once.

    **Practice.** `match` on the result keeps printing in `main` and the logic in `stats`.
    ''', '''
    **Teori.** Menerima `&[i64]` membuat fungsi bisa menerima `Vec`, array, atau sebagiannya tanpa menyalin. `iter().min()` mengembalikan `None` pada slice kosong, dan `?` mengubahnya menjadi `None` milik fungsi, jadi tidak perlu pemeriksaan kosong tersendiri. Tuple mengembalikan tiga nilai sekaligus.

    **Praktik.** `match` pada hasilnya menjaga pencetakan tetap di `main` dan logikanya di `stats`.
    ''')),
])
