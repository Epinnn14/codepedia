import sys; sys.path.insert(0, 'tools/content')
from gen import *
from rsutil import RS
L = 'rust'

READ = 'let input = io::read_to_string(io::stdin()).unwrap();'

exam(L, 'intro', [
  Q(('Where does a Rust program start running?', 'Di mana program Rust mulai berjalan?'),
    [('At `fn main()`', 'Di `fn main()`'), ('At the first line of the file', 'Di baris pertama file'), ('At `mod main`', 'Di `mod main`')], 0,
    ('Every binary crate has a main function.', 'Setiap crate biner punya fungsi main.')),
  Q(('Why does `println!` end with `!`?', 'Mengapa `println!` diakhiri `!`?'),
    [('It is a macro', 'Itu macro'), ('It may fail', 'Ia bisa gagal'), ('It is unsafe', 'Itu unsafe')], 0,
    ('Macros check the format string at compile time.', 'Macro memeriksa string format saat kompilasi.')),
  Q(('What happens when code indexes past the end of a vector?', 'Apa yang terjadi ketika kode mengindeks melewati akhir vector?'),
    [('It reads garbage memory', 'Membaca memori sampah'), ('It panics with an index-out-of-bounds message', 'Panic dengan pesan index out of bounds'), ('It returns 0', 'Mengembalikan 0')], 1,
    ('Output printed before the panic stays.', 'Output yang sudah dicetak sebelum panic tetap ada.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Rust.` and `<name> has <n> letters.` where `n` counts characters, not bytes.
    ''', '''
    Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Rust.`, dan `<nama> has <n> letters.` dengan `n` menghitung karakter, bukan byte.
    '''),
    RS('''
    use std::io;

    fn main() {
        let mut name = String::new();
        io::stdin().read_line(&mut name).unwrap();
        let name = name.trim();
        @TODO@
        println!("{name}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let mut name = String::new();
        io::stdin().read_line(&mut name).unwrap();
        let name = name.trim();
        println!("Hello, {name}!");
        println!("Welcome to Rust.");
        println!("{name} has {} letters.", name.chars().count());
    }
    '''),
    [('Sari\n', 'Hello, Sari!\nWelcome to Rust.\nSari has 4 letters.\n'), ('Budi Santoso\n', 'Hello, Budi Santoso!\nWelcome to Rust.\nBudi Santoso has 12 letters.\n'), ('Zoë\n', 'Hello, Zoë!\nWelcome to Rust.\nZoë has 3 letters.\n')],
    ('''
    **Theory.** `read_line` appends the line including its newline to a `String`; `trim()` removes it and returns a `&str`. `len()` counts UTF-8 bytes, so `ë` would count twice; `chars().count()` counts characters.

    **Practice.** Named arguments like `{name}` read a variable in scope; expressions such as `name.chars().count()` need a positional `{}`.
    ''', '''
    **Teori.** `read_line` menambahkan baris beserta newline-nya ke sebuah `String`; `trim()` membuangnya dan mengembalikan `&str`. `len()` menghitung byte UTF-8, sehingga `ë` terhitung dua kali; `chars().count()` menghitung karakter.

    **Praktik.** Argumen bernama seperti `{name}` membaca variabel yang ada dalam cakupan; ekspresi seperti `name.chars().count()` butuh `{}` posisional.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (characters + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (jumlah karakter + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    RS('''
    use std::io;

    fn main() {
        let mut name = String::new();
        io::stdin().read_line(&mut name).unwrap();
        let name = name.trim();
        @TODO@
        println!("| {name} |");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let mut name = String::new();
        io::stdin().read_line(&mut name).unwrap();
        let name = name.trim();
        let edge = format!("+{}+", "-".repeat(name.chars().count() + 2));
        println!("{edge}");
        println!("| {name} |");
        println!("{edge}");
    }
    '''),
    [('Ana\n', '+-----+\n| Ana |\n+-----+\n'), ('Rust\n', '+------+\n| Rust |\n+------+\n'), ('Dwi Lestari\n', '+-------------+\n| Dwi Lestari |\n+-------------+\n')],
    ('''
    **Theory.** `"-".repeat(n)` builds a new `String` with the piece repeated `n` times. Counting characters keeps the box straight for names with accents.

    **Practice.** Build the edge once with `format!` and print it twice instead of repeating the expression.
    ''', '''
    **Teori.** `"-".repeat(n)` membuat `String` baru berisi potongan itu yang diulang `n` kali. Menghitung karakter membuat kotaknya tetap lurus untuk nama beraksen.

    **Praktik.** Bangun garis tepinya sekali dengan `format!` lalu cetak dua kali, alih-alih mengulang ekspresinya.
    ''')),
])

exam(L, 'variables', [
  Q(('What does `let x = 5; x = 6;` do?', 'Apa yang dilakukan `let x = 5; x = 6;`?'),
    [('Changes x to 6', 'Mengubah x menjadi 6'), ('Fails to compile: x is immutable', 'Gagal dikompilasi: x tidak bisa diubah'), ('Creates a second x', 'Membuat x kedua')], 1,
    ('Use `let mut x` to allow changes.', 'Pakai `let mut x` agar bisa diubah.')),
  Q(('What is shadowing?', 'Apa itu shadowing?'),
    [('Declaring a new variable with the same name using `let`', 'Mendeklarasikan variabel baru dengan nama sama memakai `let`'), ('Hiding a function', 'Menyembunyikan fungsi'), ('A memory leak', 'Kebocoran memori')], 0,
    ('The new one can even have a different type.', 'Variabel barunya bahkan boleh bertipe lain.')),
  Q(('What does `"42".parse::<u8>()` return?', 'Apa yang dikembalikan `"42".parse::<u8>()`?'),
    [('`42`', '`42`'), ('`Ok(42)`', '`Ok(42)`'), ('`Some(42)`', '`Some(42)`')], 1,
    ('Parsing can fail, so it returns a Result.', 'Parsing bisa gagal, jadi mengembalikan Result.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah) dan `total <s + t>`.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let price: u64 = lines.next().unwrap().trim().parse().unwrap();
        @TODO@
        println!("{price}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let price: u64 = lines.next().unwrap().trim().parse().unwrap();
        let qty: u64 = lines.next().unwrap().trim().parse().unwrap();
        let subtotal = price * qty;
        let tax = subtotal * 11 / 100;
        println!("subtotal {subtotal}");
        println!("tax {tax}");
        println!("total {}", subtotal + tax);
    }
    '''),
    [('12500\n3\n', 'subtotal 37500\ntax 4125\ntotal 41625\n'), ('999\n1\n', 'subtotal 999\ntax 109\ntotal 1108\n'), ('3000000000\n4\n', 'subtotal 12000000000\ntax 1320000000\ntotal 13320000000\n')],
    ('''
    **Theory.** Integer division truncates, so `* 11 / 100` rounds down; multiplying first keeps the precision. The third test exceeds `u32::MAX` (about 4.29 billion), so `u32` would overflow and panic; `u64` holds it.

    **Practice.** Annotate the type on `let price: u64` so `parse` knows what to produce.
    ''', '''
    **Teori.** Pembagian bilangan bulat memotong, jadi `* 11 / 100` membulatkan ke bawah; mengalikan dulu menjaga ketelitian. Tes ketiga melebihi `u32::MAX` (sekitar 4,29 miliar), sehingga `u32` akan overflow dan panic; `u64` sanggup menampungnya.

    **Praktik.** Tulis tipenya di `let price: u64` agar `parse` tahu apa yang harus dihasilkan.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (one per line, may be negative). Swap them and print `a=<a> b=<b>`, then on a second line print `sum=<a+b> product=<a*b>` using the swapped values.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (satu per baris, bisa negatif). Tukar keduanya lalu cetak `a=<a> b=<b>`, kemudian di baris kedua cetak `sum=<a+b> product=<a*b>` memakai nilai yang sudah ditukar.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
        let (a, b) = (nums[0], nums[1]);
        @TODO@
        println!("a={a} b={b}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let nums: Vec<i64> = input.lines().map(|l| l.trim().parse().unwrap()).collect();
        let (a, b) = (nums[0], nums[1]);
        let (a, b) = (b, a);
        println!("a={a} b={b}");
        println!("sum={} product={}", a + b, a * b);
    }
    '''),
    [('3\n8\n', 'a=8 b=3\nsum=11 product=24\n'), ('-4\n10\n', 'a=10 b=-4\nsum=6 product=-40\n'), ('0\n0\n', 'a=0 b=0\nsum=0 product=0\n')],
    ('''
    **Theory.** `let (a, b) = (b, a);` destructures a tuple and **shadows** the old names, so no temporary variable and no `mut` is needed. With `mut` you could also call `std::mem::swap(&mut a, &mut b)`.

    **Practice.** `i64` accepts negative numbers; `u64` would fail to parse `-4`.
    ''', '''
    **Teori.** `let (a, b) = (b, a);` men-destructure tuple dan **membayangi** nama lamanya, jadi tidak perlu variabel sementara maupun `mut`. Dengan `mut` kamu juga bisa memanggil `std::mem::swap(&mut a, &mut b)`.

    **Praktik.** `i64` menerima bilangan negatif; `u64` akan gagal mem-parse `-4`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `-7 / 2` in Rust with i32?', 'Berapa `-7 / 2` di Rust dengan i32?'),
    [('`-4`', '`-4`'), ('`-3`', '`-3`'), ('`-3.5`', '`-3.5`')], 1,
    ('Integer division truncates toward zero.', 'Pembagian bilangan bulat memotong ke arah nol.')),
  Q(('What does `250u8 + 10` do at run time in a debug build?', 'Apa yang terjadi pada `250u8 + 10` saat berjalan di build debug?'),
    [('Wraps to 4', 'Berputar menjadi 4'), ('Panics with overflow', 'Panic karena overflow'), ('Becomes 260', 'Menjadi 260')], 1,
    ('Use wrapping_add or checked_add to choose.', 'Pakai wrapping_add atau checked_add untuk memilih.')),
  Q(('Can you add an `i32` and an `f64` directly?', 'Bisakah menjumlahkan `i32` dan `f64` secara langsung?'),
    [('Yes', 'Ya'), ('No, convert with `as f64` first', 'Tidak, konversi dulu dengan `as f64`'), ('Only in release builds', 'Hanya di build rilis')], 1,
    ('Rust has no implicit numeric conversion.', 'Rust tidak punya konversi angka implisit.')),
], [
  T(('Time split', 'Pecah waktu'),
    ('''
    Read a number of seconds (0 or more). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih). Cetak sebagai `H:MM:SS`, jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let total: u64 = input.trim().parse().unwrap();
        @TODO@
        println!("{total}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let total: u64 = input.trim().parse().unwrap();
        let h = total / 3600;
        let m = total % 3600 / 60;
        let s = total % 60;
        println!("{h}:{m:02}:{s:02}");
    }
    '''),
    [('3725\n', '1:02:05\n'), ('59\n', '0:00:59\n'), ('90000\n', '25:00:00\n')],
    ('''
    **Theory.** `/` and `%` on integers give quotient and remainder. `total % 3600 / 60` takes the seconds left after full hours and turns them into minutes; `%` and `/` have the same precedence and run left to right.

    **Practice.** `{m:02}` pads with zeros to width 2.
    ''', '''
    **Teori.** `/` dan `%` pada bilangan bulat memberi hasil bagi dan sisa. `total % 3600 / 60` mengambil detik yang tersisa setelah jam penuh lalu mengubahnya menjadi menit; `%` dan `/` punya prioritas sama dan dijalankan dari kiri ke kanan.

    **Praktik.** `{m:02}` mengisi nol sampai lebar 2.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum>` if the sum fits in a `u8`, otherwise `a+b=overflow`. Also print `even` or `odd` after the sum when it fits.
    ''', '''
    Setiap baris berisi dua angka `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah>` jika jumlahnya muat di `u8`, selain itu `a+b=overflow`. Cetak juga `even` atau `odd` setelah jumlahnya ketika muat.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let mut parts = line.split_whitespace();
            let a: u8 = parts.next().unwrap().parse().unwrap();
            let b: u8 = parts.next().unwrap().parse().unwrap();
            @TODO@
            println!("{a} {b}");
        }
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let mut parts = line.split_whitespace();
            let a: u8 = parts.next().unwrap().parse().unwrap();
            let b: u8 = parts.next().unwrap().parse().unwrap();
            match a.checked_add(b) {
                Some(sum) => {
                    let kind = if sum % 2 == 0 { "even" } else { "odd" };
                    println!("{a}+{b}={sum} {kind}");
                }
                None => println!("{a}+{b}=overflow"),
            }
        }
    }
    '''),
    [('1 2\n200 55\n', '1+2=3 odd\n200+55=255 odd\n'), ('250 10\n', '250+10=overflow\n'), ('0 0\n128 128\n100 28\n', '0+0=0 even\n128+128=overflow\n100+28=128 even\n')],
    ('''
    **Theory.** Plain `a + b` on `u8` panics on overflow in debug builds and wraps in release builds. `checked_add` makes the choice explicit by returning `Option<u8>`: `None` when the result does not fit.

    **Practice.** `match` on the `Option` handles both cases; `if` is an expression, so it can pick the word directly.
    ''', '''
    **Teori.** `a + b` biasa pada `u8` panic saat overflow di build debug dan berputar di build rilis. `checked_add` membuat pilihannya eksplisit dengan mengembalikan `Option<u8>`: `None` ketika hasilnya tidak muat.

    **Praktik.** `match` pada `Option` menangani kedua kasus; `if` adalah ekspresi, jadi bisa langsung memilih katanya.
    ''')),
])

exam(L, 'strings', [
  Q(('What is the difference between `String` and `&str`?', 'Apa beda `String` dan `&str`?'),
    [('`String` owns growable text; `&str` borrows text', '`String` memiliki teks yang bisa bertambah; `&str` meminjam teks'), ('None', 'Tidak ada'), ('`&str` is mutable', '`&str` bisa diubah')], 0,
    ('Functions usually take `&str`.', 'Fungsi biasanya menerima `&str`.')),
  Q(('Why is `s[0]` not allowed on a String?', 'Mengapa `s[0]` tidak diizinkan pada String?'),
    [('Strings are UTF-8, so a byte index may split a character', 'String adalah UTF-8, jadi indeks byte bisa memotong karakter'), ('Strings are immutable', 'String tidak bisa diubah'), ('It is allowed', 'Itu diizinkan')], 0,
    ('Use `chars().nth(0)` instead.', 'Pakai `chars().nth(0)` sebagai gantinya.')),
  Q(('What does `"a,b,,c".split(\',\').count()` return?', 'Apa yang dikembalikan `"a,b,,c".split(\',\').count()`?'),
    [('3', '3'), ('4', '4'), ('5', '5')], 1,
    ('Empty pieces between separators are kept.', 'Potongan kosong di antara pemisah tetap dihitung.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (kata dipisahkan satu spasi atau lebih). Cetak nama dalam title case (huruf pertama setiap kata kapital, sisanya kecil) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let words: Vec<&str> = input.split_whitespace().collect();
        @TODO@
        println!("{}", words.len());
    }
    '''),
    RS('''
    use std::io;

    fn title(word: &str) -> String {
        let mut chars = word.chars();
        match chars.next() {
            Some(first) => first.to_uppercase().collect::<String>() + &chars.as_str().to_lowercase(),
            None => String::new(),
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let words: Vec<&str> = input.split_whitespace().collect();
        let titled: Vec<String> = words.iter().map(|w| title(w)).collect();
        println!("{}", titled.join(" "));
        let initials: String = titled.iter().map(|w| format!("{}.", w.chars().next().unwrap())).collect();
        println!("{initials}");
    }
    '''),
    [('budi santoso\n', 'Budi Santoso\nB.S.\n'), ('  siti   NURHALIZA  binti  ahmad\n', 'Siti Nurhaliza Binti Ahmad\nS.N.B.A.\n'), ('élise\n', 'Élise\nÉ.\n')],
    ('''
    **Theory.** `split_whitespace` ignores runs of spaces and the trailing newline. `char::to_uppercase` returns an iterator because some characters become several (`ß` becomes `SS`), so it is collected into a `String`. `chars.as_str()` gives the rest of the word after the first character.

    **Practice.** Collecting an iterator of `String`s into a `String` concatenates them.
    ''', '''
    **Teori.** `split_whitespace` mengabaikan deretan spasi dan newline di akhir. `char::to_uppercase` mengembalikan iterator karena sebagian karakter menjadi beberapa karakter (`ß` menjadi `SS`), jadi di-collect ke `String`. `chars.as_str()` memberi sisa kata setelah karakter pertama.

    **Praktik.** Meng-collect iterator berisi `String` ke dalam `String` akan menyambungnya.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase. Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa. Abaikan semua kecuali huruf dan angka, dan abaikan besar kecil huruf. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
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
            let clean: Vec<char> = line.chars().filter(|c| c.is_alphanumeric()).flat_map(|c| c.to_lowercase()).collect();
            let same = clean.iter().eq(clean.iter().rev());
            println!("{}", if same { "yes" } else { "no" });
        }
    }
    '''),
    [('Kasur ini rusak\nhello\n', 'yes\nno\n'), ('A man, a plan, a canal: Panama!\n', 'yes\n'), ('12321\n123\nNo lemon, no melon\n', 'yes\nno\nyes\n')],
    ('''
    **Theory.** Comparing characters, not bytes, keeps non-ASCII letters intact. `is_alphanumeric` keeps letters and digits from any script. `iter().eq(iter().rev())` compares two iterators element by element without building a reversed copy.

    **Practice.** `flat_map(|c| c.to_lowercase())` flattens the iterator each character produces.
    ''', '''
    **Teori.** Membandingkan karakter, bukan byte, menjaga huruf non-ASCII tetap utuh. `is_alphanumeric` mempertahankan huruf dan angka dari aksara apa pun. `iter().eq(iter().rev())` membandingkan dua iterator elemen demi elemen tanpa membuat salinan terbalik.

    **Praktik.** `flat_map(|c| c.to_lowercase())` meratakan iterator yang dihasilkan setiap karakter.
    ''')),
])
