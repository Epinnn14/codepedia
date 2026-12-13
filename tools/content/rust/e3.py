import sys; sys.path.insert(0, 'tools/content')
from gen import *
from rsutil import RS
L = 'rust'

exam(L, 'collections', [
  Q(('What does `v.get(i)` return?', 'Apa yang dikembalikan `v.get(i)`?'),
    [('`Option<&T>`', '`Option<&T>`'), ('`T`', '`T`'), ('`Result<T, String>`', '`Result<T, String>`')], 0,
    ('None when i is out of range.', 'None ketika i di luar jangkauan.')),
  Q(('What does `v.dedup()` remove?', 'Apa yang dihapus `v.dedup()`?'),
    [('All duplicates anywhere', 'Semua duplikat di mana saja'), ('Consecutive duplicates only', 'Hanya duplikat yang berurutan'), ('The last item', 'Item terakhir')], 1,
    ('Sort first to remove all duplicates.', 'Urutkan dulu untuk menghapus semua duplikat.')),
  Q(('Which call sorts by a key, keeping equal items in their order?', 'Pemanggilan mana yang mengurutkan berdasarkan kunci dan mempertahankan urutan item yang sama?'),
    [('`sort_by_key`', '`sort_by_key`'), ('`sort_unstable_by_key`', '`sort_unstable_by_key`'), ('`reverse`', '`reverse`')], 0,
    ('Stable sorts keep ties in order.', 'Pengurutan stabil menjaga urutan nilai seri.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores keep alphabetical order by name. Each line is `<rank>. <name> <score>`; players with equal scores share the same rank, and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain terurut berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad nama. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat yang sama, dan peringkat berikutnya melompat (1, 2, 2, 4).
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut players: Vec<(String, u32)> = Vec::new();
        for line in input.lines() {
            let (name, score) = line.split_once(' ').unwrap();
            players.push((name.to_string(), score.trim().parse().unwrap()));
        }
        @TODO@
        println!("{players:?}");
    }
    '''),
    RS('''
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
    '''),
    [('ana 80\nbudi 95\ncici 80\ndedi 70\n', '1. budi 95\n2. ana 80\n2. cici 80\n4. dedi 70\n'), ('solo 10\n', '1. solo 10\n'), ('z 5\ny 5\nx 5\n', '1. x 5\n1. y 5\n1. z 5\n')],
    ('''
    **Theory.** `sort_by` takes a comparison returning `Ordering`; `b.1.cmp(&a.1)` reverses the order for high-to-low, and `then_with` breaks ties by name. Shared ranks ("competition ranking") only change the rank when the score differs from the previous player, and then jump to the position `i + 1`.

    **Practice.** `split_once(' ')` splits the line in two at the first space.
    ''', '''
    **Teori.** `sort_by` menerima pembanding yang mengembalikan `Ordering`; `b.1.cmp(&a.1)` membalik urutan untuk tinggi-ke-rendah, dan `then_with` memutus seri dengan nama. Peringkat bersama ("competition ranking") hanya berubah ketika skornya berbeda dari pemain sebelumnya, lalu melompat ke posisi `i + 1`.

    **Praktik.** `split_once(' ')` memecah baris menjadi dua di spasi pertama.
    ''')),
  T(('Rotate and window', 'Putar dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang diputar ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 angka berurutan di list **asli**, atau `too short` jika isinya kurang dari 3.
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let nums: Vec<i64> = lines.next().unwrap().split_whitespace().map(|w| w.parse().unwrap()).collect();
        let k: usize = lines.next().unwrap().trim().parse().unwrap();
        @TODO@
        println!("{nums:?} {k}");
    }
    '''),
    RS('''
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let nums: Vec<i64> = lines.next().unwrap().split_whitespace().map(|w| w.parse().unwrap()).collect();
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
    '''),
    [('1 2 3 4 5\n2\n', '[3, 4, 5, 1, 2]\n12\n'), ('4 -1\n5\n', '[-1, 4]\ntoo short\n'), ('-3 -2 -9 -1\n4\n', '[-3, -2, -9, -1]\n-12\n')],
    ('''
    **Theory.** `rotate_left(k % len)` shifts in place; the remainder handles `k` larger than the length, and an empty list is skipped because `% 0` would panic. `windows(3)` yields every run of three neighbours as a slice; on a list shorter than 3 it yields nothing, so `max()` returns `None`.

    **Practice.** Clone before rotating so the window sums still use the original order.
    ''', '''
    **Teori.** `rotate_left(k % len)` menggeser di tempat; sisa bagi menangani `k` yang lebih besar dari panjangnya, dan list kosong dilewati karena `% 0` akan panic. `windows(3)` menghasilkan setiap deret tiga tetangga sebagai slice; pada list yang kurang dari 3 ia tidak menghasilkan apa-apa, sehingga `max()` mengembalikan `None`.

    **Praktik.** Clone sebelum memutar agar jumlah jendela tetap memakai urutan asli.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('Why do examples use `BTreeMap` when printing?', 'Mengapa contoh memakai `BTreeMap` saat mencetak?'),
    [('It is faster', 'Lebih cepat'), ('Its keys come out sorted, so output is predictable', 'Kuncinya keluar terurut, sehingga output bisa ditebak'), ('HashMap cannot print', 'HashMap tidak bisa dicetak')], 1,
    ('HashMap order is unspecified.', 'Urutan HashMap tidak ditentukan.')),
  Q(('What does `map.entry(k).or_default()` give for a new key in `BTreeMap<String, Vec<u32>>`?', 'Apa yang diberikan `map.entry(k).or_default()` untuk kunci baru di `BTreeMap<String, Vec<u32>>`?'),
    [('A mutable reference to a new empty Vec', 'Referensi yang bisa diubah ke Vec kosong yang baru'), ('None', 'None'), ('A panic', 'Panic')], 0,
    ('Then push onto it.', 'Lalu push ke dalamnya.')),
  Q(('What does `a.intersection(&b)` contain?', 'Apa isi `a.intersection(&b)`?'),
    [('Items in either set', 'Item di salah satu set'), ('Items in both sets', 'Item di kedua set'), ('Items only in a', 'Item hanya di a')], 1,
    ('union is "either", difference is "only in a".', 'union berarti "salah satu", difference berarti "hanya di a".')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of letters (anything else separates words). Print the 3 most frequent as `<word> <count>`, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan besar kecil huruf, dengan kata berupa deretan huruf (selain huruf memisahkan kata). Cetak 3 yang paling sering sebagai `<kata> <jumlah>`, seri diputus menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.
    '''),
    RS('''
    use std::collections::HashMap;
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut counts: HashMap<String, usize> = HashMap::new();
        @TODO@
        println!("{}", counts.len());
    }
    '''),
    RS('''
    use std::collections::HashMap;
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut counts: HashMap<String, usize> = HashMap::new();
        for word in input.split(|c: char| !c.is_alphabetic()).filter(|w| !w.is_empty()) {
            *counts.entry(word.to_lowercase()).or_insert(0) += 1;
        }
        let mut top: Vec<(String, usize)> = counts.into_iter().collect();
        top.sort_by(|a, b| b.1.cmp(&a.1).then_with(|| a.0.cmp(&b.0)));
        for (word, n) in top.iter().take(3) {
            println!("{word} {n}");
        }
    }
    '''),
    [('the cat and the hat. The END\n', 'the 3\nand 1\ncat 1\n'), ('Go go GO!\nrust\n', 'go 3\nrust 1\n'), ("it's a dog-eat-dog world, a dog's world\n", 'dog 3\na 2\ns 2\n')],
    ('''
    **Theory.** `split` with a closure splits on every character the closure accepts; filtering empty pieces removes the gaps between consecutive separators. A `HashMap` has no order, so the result is moved into a `Vec` and sorted by count (descending) then word.

    **Practice.** `take(3)` prints at most three, and fewer when the list is shorter.
    ''', '''
    **Teori.** `split` dengan closure memecah di setiap karakter yang diterima closure itu; menyaring potongan kosong membuang celah di antara pemisah yang berurutan. `HashMap` tidak punya urutan, jadi hasilnya dipindahkan ke `Vec` lalu diurutkan berdasarkan jumlah (menurun) kemudian kata.

    **Praktik.** `take(3)` mencetak paling banyak tiga, dan lebih sedikit ketika list-nya lebih pendek.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty, names may repeat). Print three lines: `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by a comma and a space, or `-` when empty.
    ''', '''
    Baris pertama mendaftar siswa di kelas A, baris kedua di kelas B (nama dipisah spasi; sebuah baris boleh kosong, nama boleh berulang). Cetak tiga baris: `both: …`, `only A: …`, `only B: …`, masing-masing berisi nama terurut yang dipisah koma dan spasi, atau `-` ketika kosong.
    '''),
    RS('''
    use std::collections::BTreeSet;
    use std::io;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        @TODO@
        println!("{} {}", a.len(), b.len());
    }
    '''),
    RS('''
    use std::collections::BTreeSet;
    use std::io;

    fn show<'a>(items: impl Iterator<Item = &'a &'a str>) -> String {
        let list: Vec<&str> = items.copied().collect();
        if list.is_empty() { "-".to_string() } else { list.join(", ") }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let a: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        let b: BTreeSet<&str> = lines.next().unwrap_or("").split_whitespace().collect();
        println!("both: {}", show(a.intersection(&b)));
        println!("only A: {}", show(a.difference(&b)));
        println!("only B: {}", show(b.difference(&a)));
    }
    '''),
    [('ana budi cici\ncici dedi ana\n', 'both: ana, cici\nonly A: budi\nonly B: dedi\n'), ('x x y\ny\n', 'both: y\nonly A: x\nonly B: -\n'), ('\nzed amy\n', 'both: -\nonly A: -\nonly B: amy, zed\n')],
    ('''
    **Theory.** Collecting into a `BTreeSet` removes repeats and keeps names sorted, so the set operations come out in order with no extra sort. `intersection` and `difference` return iterators of references into the sets.

    **Practice.** `unwrap_or("")` treats a missing line as empty, and one helper formats all three answers, including the `-` case.
    ''', '''
    **Teori.** Meng-collect ke `BTreeSet` membuang pengulangan dan menjaga nama tetap terurut, jadi operasi himpunan keluar berurutan tanpa pengurutan tambahan. `intersection` dan `difference` mengembalikan iterator berisi referensi ke dalam set-nya.

    **Praktik.** `unwrap_or("")` memperlakukan baris yang tidak ada sebagai kosong, dan satu fungsi bantu memformat ketiga jawaban, termasuk kasus `-`.
    ''')),
])

exam(L, 'oop', [
  Q(('Where do methods for a struct go?', 'Di mana method untuk sebuah struct ditaruh?'),
    [('Inside the struct definition', 'Di dalam definisi struct'), ('In an `impl` block', 'Di blok `impl`'), ('In a class', 'Di sebuah class')], 1,
    ('Data and behaviour are written separately.', 'Data dan perilaku ditulis terpisah.')),
  Q(('What does `Self` mean inside `impl Account`?', 'Apa arti `Self` di dalam `impl Account`?'),
    [('The current instance', 'Instance saat ini'), ('The type `Account`', 'Tipe `Account`'), ('The parent class', 'Class induk')], 1,
    ('`self` (lower case) is the instance.', '`self` (huruf kecil) adalah instance-nya.')),
  Q(('Why use an enum with data instead of several structs?', 'Mengapa memakai enum berisi data alih-alih beberapa struct?'),
    [('One type covers every case and match checks all are handled', 'Satu tipe mencakup setiap kasus dan match memeriksa semuanya tertangani'), ('Enums are faster to type', 'Enum lebih cepat diketik'), ('Structs cannot hold data', 'Struct tidak bisa menyimpan data')], 0,
    ('Adding a variant makes the compiler point at every match to update.', 'Menambah varian membuat compiler menunjuk setiap match yang perlu diperbarui.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Implement `struct Account { owner: String, balance: u64 }` with `new`, `deposit(&mut self, n)` and `withdraw(&mut self, n) -> Result<(), String>`. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Implementasikan `struct Account { owner: String, balance: u64 }` dengan `new`, `deposit(&mut self, n)`, dan `withdraw(&mut self, n) -> Result<(), String>`. Baris pertama masukan adalah pemiliknya; setiap baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    RS('''
    use std::io;

    struct Account {
        owner: String,
        balance: u64,
    }

    impl Account {
        fn new(owner: &str) -> Self {
            Account { owner: owner.to_string(), balance: 0 }
        }
        @TODO@
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let acc = Account::new(lines.next().unwrap().trim());
        println!("{}: {}", acc.owner, acc.balance);
    }
    '''),
    RS('''
    use std::io;

    struct Account {
        owner: String,
        balance: u64,
    }

    impl Account {
        fn new(owner: &str) -> Self {
            Account { owner: owner.to_string(), balance: 0 }
        }

        fn deposit(&mut self, n: u64) {
            self.balance += n;
        }

        fn withdraw(&mut self, n: u64) -> Result<(), String> {
            if n > self.balance {
                return Err(format!("insufficient funds ({})", self.balance));
            }
            self.balance -= n;
            Ok(())
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut lines = input.lines();
        let mut acc = Account::new(lines.next().unwrap().trim());
        for line in lines {
            let (cmd, n) = line.split_once(' ').unwrap();
            let n: u64 = n.trim().parse().unwrap();
            let result = match cmd {
                "deposit" => {
                    acc.deposit(n);
                    Ok(())
                }
                _ => acc.withdraw(n),
            };
            match result {
                Ok(()) => println!("ok {}", acc.balance),
                Err(e) => println!("error: {e}"),
            }
        }
        println!("{}: {}", acc.owner, acc.balance);
    }
    '''),
    [('Nina\ndeposit 100\nwithdraw 30\nwithdraw 100\n', 'ok 100\nok 70\nerror: insufficient funds (70)\nNina: 70\n'), ('Budi\n', 'Budi: 0\n'), ('Sari\nwithdraw 1\ndeposit 5\nwithdraw 5\n', 'error: insufficient funds (0)\nok 5\nok 0\nSari: 0\n')],
    ('''
    **Theory.** Methods that change the account take `&mut self`, so the caller's variable must be `let mut`. Returning `Result` from `withdraw` makes the failure part of the type: the caller cannot ignore it silently, and the balance stays unchanged on error. Using `u64` means a negative balance cannot even be represented.

    **Practice.** Both arms of the first `match` produce a `Result`, so one second `match` prints every outcome.
    ''', '''
    **Teori.** Method yang mengubah rekening menerima `&mut self`, jadi variabel pemanggilnya harus `let mut`. Mengembalikan `Result` dari `withdraw` menjadikan kegagalan bagian dari tipe: pemanggil tidak bisa mengabaikannya diam-diam, dan saldo tidak berubah saat error. Memakai `u64` berarti saldo negatif bahkan tidak bisa direpresentasikan.

    **Praktik.** Kedua cabang `match` pertama menghasilkan `Result`, jadi satu `match` kedua mencetak setiap hasil.
    ''')),
  T(('Shapes with an enum', 'Bangun datar dengan enum'),
    ('''
    Define `enum Shape { Circle(f64), Rect(f64, f64), Triangle(f64, f64, f64) }` with methods `area` and `perimeter`. Each line is `circle r`, `rect w h` or `triangle a b c`; print `<kind> area=<a> perimeter=<p>` with two decimals. Triangle area uses Heron's formula.
    ''', '''
    Definisikan `enum Shape { Circle(f64), Rect(f64, f64), Triangle(f64, f64, f64) }` dengan method `area` dan `perimeter`. Setiap baris berisi `circle r`, `rect w h`, atau `triangle a b c`; cetak `<jenis> area=<a> perimeter=<p>` dengan dua desimal. Luas segitiga memakai rumus Heron.
    '''),
    RS('''
    use std::io;

    enum Shape {
        Circle(f64),
        Rect(f64, f64),
        Triangle(f64, f64, f64),
    }

    @TODO@

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
            println!("{} {:?}", parts[0], n);
        }
    }
    '''),
    RS('''
    use std::f64::consts::PI;
    use std::io;

    enum Shape {
        Circle(f64),
        Rect(f64, f64),
        Triangle(f64, f64, f64),
    }

    impl Shape {
        fn area(&self) -> f64 {
            match *self {
                Shape::Circle(r) => PI * r * r,
                Shape::Rect(w, h) => w * h,
                Shape::Triangle(a, b, c) => {
                    let s = (a + b + c) / 2.0;
                    (s * (s - a) * (s - b) * (s - c)).sqrt()
                }
            }
        }

        fn perimeter(&self) -> f64 {
            match *self {
                Shape::Circle(r) => 2.0 * PI * r,
                Shape::Rect(w, h) => 2.0 * (w + h),
                Shape::Triangle(a, b, c) => a + b + c,
            }
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let parts: Vec<&str> = line.split_whitespace().collect();
            let n: Vec<f64> = parts[1..].iter().map(|p| p.parse().unwrap()).collect();
            let shape = match parts[0] {
                "circle" => Shape::Circle(n[0]),
                "rect" => Shape::Rect(n[0], n[1]),
                _ => Shape::Triangle(n[0], n[1], n[2]),
            };
            println!("{} area={:.2} perimeter={:.2}", parts[0], shape.area(), shape.perimeter());
        }
    }
    '''),
    [('circle 1\n', 'circle area=3.14 perimeter=6.28\n'), ('rect 2 3.5\ntriangle 3 4 5\n', 'rect area=7.00 perimeter=11.00\ntriangle area=6.00 perimeter=12.00\n'), ('circle 2.5\ntriangle 2 2 2\n', 'circle area=19.63 perimeter=15.71\ntriangle area=1.73 perimeter=6.00\n')],
    ('''
    **Theory.** Each enum variant carries exactly the data it needs. `match *self` copies the `f64` fields out (they are `Copy`), and because `match` is exhaustive, adding a fourth shape would make the compiler flag both methods until they handle it. Heron's formula: with `s` the half perimeter, area = √(s(s−a)(s−b)(s−c)).

    **Practice.** Parse the line into the enum once, then call methods on it.
    ''', '''
    **Teori.** Setiap varian enum membawa tepat data yang dibutuhkannya. `match *self` menyalin field `f64` keluar (karena `Copy`), dan karena `match` bersifat menyeluruh, menambahkan bentuk keempat akan membuat compiler menandai kedua method sampai keduanya menanganinya. Rumus Heron: dengan `s` setengah keliling, luas = √(s(s−a)(s−b)(s−c)).

    **Praktik.** Parse baris menjadi enum sekali, lalu panggil method-nya.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What is a trait?', 'Apa itu trait?'),
    [('A set of methods that types can implement', 'Sekumpulan method yang bisa diimplementasikan tipe'), ('A kind of struct', 'Sejenis struct'), ('A module', 'Sebuah modul')], 0,
    ('Like an interface, plus default methods.', 'Mirip interface, ditambah default method.')),
  Q(('What does `fn total(items: &[impl Priced])` require?', 'Apa yang disyaratkan `fn total(items: &[impl Priced])`?'),
    [('All items are the same type that implements Priced', 'Semua item bertipe sama yang mengimplementasikan Priced'), ('Items may be different types', 'Item boleh bertipe berbeda'), ('Nothing', 'Tidak ada')], 0,
    ('Mixed types need `&[Box<dyn Priced>]`.', 'Tipe campuran butuh `&[Box<dyn Priced>]`.')),
  Q(('What happens if a type implements a trait but not one of its default methods?', 'Apa yang terjadi jika tipe mengimplementasikan trait tetapi tidak salah satu default method-nya?'),
    [('Compile error', 'Error kompilasi'), ('The default body is used', 'Badan bawaannya dipakai'), ('The method panics', 'Method-nya panic')], 1,
    ('Override only what differs.', 'Override hanya yang berbeda.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Define `trait Priced { fn price(&self) -> u64; fn label(&self) -> String; fn line(&self) -> String { … } }` where the default `line` returns `<label>: <price>`. Implement it for `Food { name, price }` (label is the name) and `Ticket { event, seats, each }` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Print each item's line, then `total <sum>`.
    ''', '''
    Definisikan `trait Priced { fn price(&self) -> u64; fn label(&self) -> String; fn line(&self) -> String { … } }` dengan default `line` mengembalikan `<label>: <harga>`. Implementasikan untuk `Food { name, price }` (label adalah namanya) dan `Ticket { event, seats, each }` (label `<acara> x<kursi>`, harga kursi × each). Baris masukan berupa `food NAMA HARGA` atau `ticket ACARA KURSI EACH`. Cetak baris setiap item, lalu `total <jumlah>`.
    '''),
    RS('''
    use std::io;

    trait Priced {
        fn price(&self) -> u64;
        fn label(&self) -> String;
        fn line(&self) -> String {
            @TODO@
            self.label()
        }
    }

    struct Food {
        name: String,
        price: u64,
    }

    struct Ticket {
        event: String,
        seats: u64,
        each: u64,
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let items: Vec<Box<dyn Priced>> = Vec::new();
        println!("{} {}", input.lines().count(), items.len());
    }
    '''),
    RS('''
    use std::io;

    trait Priced {
        fn price(&self) -> u64;
        fn label(&self) -> String;
        fn line(&self) -> String {
            format!("{}: {}", self.label(), self.price())
        }
    }

    struct Food {
        name: String,
        price: u64,
    }

    struct Ticket {
        event: String,
        seats: u64,
        each: u64,
    }

    impl Priced for Food {
        fn price(&self) -> u64 {
            self.price
        }
        fn label(&self) -> String {
            self.name.clone()
        }
    }

    impl Priced for Ticket {
        fn price(&self) -> u64 {
            self.seats * self.each
        }
        fn label(&self) -> String {
            format!("{} x{}", self.event, self.seats)
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut items: Vec<Box<dyn Priced>> = Vec::new();
        for line in input.lines() {
            let p: Vec<&str> = line.split_whitespace().collect();
            if p[0] == "food" {
                items.push(Box::new(Food { name: p[1].to_string(), price: p[2].parse().unwrap() }));
            } else {
                items.push(Box::new(Ticket { event: p[1].to_string(), seats: p[2].parse().unwrap(), each: p[3].parse().unwrap() }));
            }
        }
        for item in &items {
            println!("{}", item.line());
        }
        println!("total {}", items.iter().map(|i| i.price()).sum::<u64>());
    }
    '''),
    [('food nasi 15000\nticket concert 2 250000\n', 'nasi: 15000\nconcert x2: 500000\ntotal 515000\n'), ('ticket film 3 40000\n', 'film x3: 120000\ntotal 120000\n'), ('food teh 5000\nfood kopi 12000\n', 'teh: 5000\nkopi: 12000\ntotal 17000\n')],
    ('''
    **Theory.** The default `line` is written once in the trait and works for every implementer because it only calls the required methods. `Vec<Box<dyn Priced>>` stores different types side by side; each call is dispatched at run time to the right implementation.

    **Practice.** `sum::<u64>()` needs the type because `sum` can produce several numeric types.
    ''', '''
    **Teori.** Default `line` ditulis sekali di trait dan bekerja untuk setiap pengimplementasi karena hanya memanggil method yang diwajibkan. `Vec<Box<dyn Priced>>` menyimpan tipe yang berbeda berdampingan; setiap pemanggilan diarahkan saat berjalan ke implementasi yang tepat.

    **Praktik.** `sum::<u64>()` butuh tipenya karena `sum` bisa menghasilkan beberapa tipe angka.
    ''')),
  T(('Generic largest', 'Terbesar generik'),
    ('''
    Write `fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T>`. The first input line is integers, the second decimals, the third words (any may be empty). For each print `largest: <value>` or `largest: none`.
    ''', '''
    Tulis `fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T>`. Baris pertama masukan berisi bilangan bulat, baris kedua desimal, baris ketiga kata (masing-masing boleh kosong). Untuk masing-masing cetak `largest: <nilai>` atau `largest: none`.
    '''),
    RS('''
    use std::io;

    fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
        @TODO@
        items.first().copied()
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let lines: Vec<&str> = input.lines().collect();
        let ints: Vec<i64> = lines[0].split_whitespace().map(|w| w.parse().unwrap()).collect();
        println!("{:?}", largest(&ints));
    }
    '''),
    RS('''
    use std::fmt::Display;
    use std::io;

    fn largest<T: PartialOrd + Copy>(items: &[T]) -> Option<T> {
        let mut best = *items.first()?;
        for &item in items {
            if item > best {
                best = item;
            }
        }
        Some(best)
    }

    fn report<T: Display>(value: Option<T>) {
        match value {
            Some(v) => println!("largest: {v}"),
            None => println!("largest: none"),
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let lines: Vec<&str> = input.lines().collect();
        let line = |i: usize| lines.get(i).copied().unwrap_or("");
        let ints: Vec<i64> = line(0).split_whitespace().map(|w| w.parse().unwrap()).collect();
        let floats: Vec<f64> = line(1).split_whitespace().map(|w| w.parse().unwrap()).collect();
        let words: Vec<&str> = line(2).split_whitespace().collect();
        report(largest(&ints));
        report(largest(&floats));
        report(largest(&words));
    }
    '''),
    [('3 9 -2\n1.5 0.25\npear apple zebra\n', 'largest: 9\nlargest: 1.5\nlargest: zebra\n'), ('-5\n\nbanana\n', 'largest: -5\nlargest: none\nlargest: banana\n'), ('\n2.75 2.5\nAda ada\n', 'largest: none\nlargest: 2.75\nlargest: ada\n')],
    ('''
    **Theory.** The bound `T: PartialOrd + Copy` asks for exactly what the body uses: `>` to compare and copying values out of the slice. `&str` satisfies both, so the same function finds the alphabetically last word (lower case letters sort after upper case). A second generic function with `T: Display` prints any of the results.

    **Practice.** `*items.first()?` returns `None` early for an empty slice.
    ''', '''
    **Teori.** Bound `T: PartialOrd + Copy` meminta tepat apa yang dipakai badannya: `>` untuk membandingkan dan menyalin nilai keluar dari slice. `&str` memenuhi keduanya, sehingga fungsi yang sama menemukan kata terakhir menurut abjad (huruf kecil berada setelah huruf kapital). Fungsi generik kedua dengan `T: Display` mencetak hasil mana pun.

    **Praktik.** `*items.first()?` mengembalikan `None` lebih awal untuk slice kosong.
    ''')),
])
