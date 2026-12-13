import sys; sys.path.insert(0, 'tools/content')
from gen import *
from rsutil import RS
L = 'rust'

exam(L, 'memory', [
  Q(('What happens to a `String` passed by value to a function?', 'Apa yang terjadi pada `String` yang dikirim sebagai nilai ke sebuah fungsi?'),
    [('It is copied', 'Disalin'), ('Ownership moves into the function', 'Kepemilikannya pindah ke fungsi'), ('It is borrowed', 'Dipinjam')], 1,
    ('Pass `&s` to lend it instead.', 'Kirim `&s` untuk meminjamkannya.')),
  Q(('Which types are copied instead of moved?', 'Tipe mana yang disalin alih-alih dipindahkan?'),
    [('Types that implement `Copy`, like integers and bool', 'Tipe yang mengimplementasikan `Copy`, seperti bilangan bulat dan bool'), ('All types', 'Semua tipe'), ('Vec and String', 'Vec dan String')], 0,
    ('Heap-owning types are moved.', 'Tipe yang memiliki data heap dipindahkan.')),
  Q(('What does `RefCell::borrow_mut` do if another borrow is active?', 'Apa yang dilakukan `RefCell::borrow_mut` jika ada pinjaman lain yang aktif?'),
    [('Waits', 'Menunggu'), ('Panics at run time', 'Panic saat berjalan'), ('Returns a copy', 'Mengembalikan salinan')], 1,
    ('RefCell checks borrows at run time.', 'RefCell memeriksa pinjaman saat berjalan.')),
], [
  T(('Borrow, do not move', 'Pinjam, jangan pindahkan'),
    ('''
    Implement `fn longest<'a>(words: &'a [String]) -> Option<&'a str>` (first longest on ties) and `fn shout_all(words: &mut Vec<String>)` that upper-cases every word in place. Read words from the input, print the longest (or `none`), call `shout_all`, then print the words joined by spaces and finally the original count. The vector must not be cloned.
    ''', '''
    Implementasikan `fn longest<'a>(words: &'a [String]) -> Option<&'a str>` (yang terpanjang pertama bila seri) dan `fn shout_all(words: &mut Vec<String>)` yang mengubah setiap kata menjadi huruf kapital di tempat. Baca kata dari masukan, cetak yang terpanjang (atau `none`), panggil `shout_all`, lalu cetak kata-katanya digabung spasi dan terakhir jumlah kata. Vector-nya tidak boleh di-clone.
    '''),
    RS('''
    use std::io;

    fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
        @TODO@
        None
    }

    fn shout_all(words: &mut Vec<String>) {}

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
        println!("{:?}", longest(&words));
        shout_all(&mut words);
        println!("{}", words.len());
    }
    '''),
    RS('''
    use std::io;

    fn longest<'a>(words: &'a [String]) -> Option<&'a str> {
        let mut best: Option<&'a str> = None;
        for w in words {
            if best.map_or(true, |b| w.chars().count() > b.chars().count()) {
                best = Some(w);
            }
        }
        best
    }

    fn shout_all(words: &mut Vec<String>) {
        for w in words.iter_mut() {
            *w = w.to_uppercase();
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let mut words: Vec<String> = input.split_whitespace().map(String::from).collect();
        match longest(&words) {
            Some(w) => println!("{w}"),
            None => println!("none"),
        }
        shout_all(&mut words);
        println!("{}", words.join(" "));
        println!("{}", words.len());
    }
    '''),
    [('nasi goreng spesial\n', 'spesial\nNASI GORENG SPESIAL\n3\n'), ('ab cd\nef\n', 'ab\nAB CD EF\n3\n'), ('', 'none\n\n0\n')],
    ('''
    **Theory.** `longest` only reads, so it borrows `&[String]`; the lifetime `'a` says the returned `&str` points into that slice. The borrow ends after the `match` uses it, which is why `shout_all(&mut words)` is allowed afterwards: shared and mutable borrows never overlap. `iter_mut` gives `&mut String`, and `*w = …` replaces each value in place.

    **Practice.** Using `>` (not `>=`) keeps the first word on ties.
    ''', '''
    **Teori.** `longest` hanya membaca, jadi ia meminjam `&[String]`; lifetime `'a` menyatakan bahwa `&str` yang dikembalikan menunjuk ke dalam slice itu. Pinjamannya berakhir setelah `match` memakainya, itulah sebabnya `shout_all(&mut words)` diizinkan sesudahnya: pinjaman bersama dan pinjaman mutable tidak pernah tumpang tindih. `iter_mut` memberi `&mut String`, dan `*w = …` mengganti setiap nilai di tempat.

    **Praktik.** Memakai `>` (bukan `>=`) mempertahankan kata pertama bila seri.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one playlist through `Rc<RefCell<Vec<String>>>`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show`, where user is `a` or `b`; each user holds their own `Rc` clone. `remove` deletes the first match or prints `not found`. `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. At the end print `owners <n>` with the strong count.
    ''', '''
    Dua pengguna berbagi satu playlist melalui `Rc<RefCell<Vec<String>>>`. Setiap baris masukan berupa `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show`, dengan user `a` atau `b`; setiap pengguna memegang clone `Rc` miliknya sendiri. `remove` menghapus kecocokan pertama atau mencetak `not found`. `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Di akhir cetak `owners <n>` dengan strong count-nya.
    '''),
    RS('''
    use std::cell::RefCell;
    use std::io;
    use std::rc::Rc;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
        @TODO@
        println!("owners {}", Rc::strong_count(&playlist));
    }
    '''),
    RS('''
    use std::cell::RefCell;
    use std::io;
    use std::rc::Rc;

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let playlist = Rc::new(RefCell::new(Vec::<String>::new()));
        let a = Rc::clone(&playlist);
        let b = Rc::clone(&playlist);
        for line in input.lines() {
            let mut parts = line.splitn(3, ' ');
            let user = parts.next().unwrap();
            let cmd = parts.next().unwrap_or("");
            let song = parts.next().unwrap_or("").to_string();
            let list = if user == "a" { &a } else { &b };
            match cmd {
                "add" => list.borrow_mut().push(song),
                "remove" => {
                    let mut songs = list.borrow_mut();
                    match songs.iter().position(|s| *s == song) {
                        Some(i) => {
                            songs.remove(i);
                        }
                        None => println!("not found"),
                    }
                }
                _ => {
                    let songs = list.borrow();
                    if songs.is_empty() {
                        println!("{user}: empty");
                    } else {
                        println!("{user}: {}", songs.join(", "));
                    }
                }
            }
        }
        println!("owners {}", Rc::strong_count(&playlist));
    }
    '''),
    [('a add Bengawan Solo\nb add Rayuan Pulau Kelapa\na show\n', 'a: Bengawan Solo, Rayuan Pulau Kelapa\nowners 3\n'), ('b show\na remove X\n', 'b: empty\nnot found\nowners 3\n'), ('a add x\nb remove x\na show\nb add y\nb add y\na remove y\nb show\n', 'a: empty\nb: y\nowners 3\n')],
    ('''
    **Theory.** `Rc` gives several owners of the same vector, and `Rc::strong_count` counts them: the original plus two clones is 3. `Rc` alone only allows reading, so `RefCell` adds mutation with borrow checks at run time. Each `borrow_mut()` guard is dropped at the end of its arm, so the next command can borrow again.

    **Practice.** `splitn(3, ' ')` keeps spaces inside the song title.
    ''', '''
    **Teori.** `Rc` memberi beberapa pemilik untuk vector yang sama, dan `Rc::strong_count` menghitungnya: yang asli ditambah dua clone menjadi 3. `Rc` saja hanya mengizinkan membaca, jadi `RefCell` menambahkan kemampuan mengubah dengan pemeriksaan pinjaman saat berjalan. Setiap guard `borrow_mut()` di-drop di akhir cabangnya, sehingga perintah berikutnya bisa meminjam lagi.

    **Praktik.** `splitn(3, ' ')` mempertahankan spasi di dalam judul lagu.
    ''')),
])

exam(L, 'concurrency', [
  Q(('Why can’t an `Rc` be sent to another thread?', 'Mengapa `Rc` tidak bisa dikirim ke thread lain?'),
    [('Its reference count is not atomic, so it is not `Send`', 'Penghitung referensinya tidak atomik, jadi ia bukan `Send`'), ('It is too large', 'Terlalu besar'), ('It can, freely', 'Bisa, dengan bebas')], 0,
    ('Use Arc between threads.', 'Pakai Arc antar thread.')),
  Q(('What does `rx.recv()` return once every sender is dropped and the queue is empty?', 'Apa yang dikembalikan `rx.recv()` setelah semua sender di-drop dan antreannya kosong?'),
    [('It blocks forever', 'Menunggu selamanya'), ('`Err(RecvError)`', '`Err(RecvError)`'), ('`None`', '`None`')], 1,
    ('That is how a `for msg in rx` loop knows to stop.', 'Begitulah loop `for msg in rx` tahu kapan berhenti.')),
  Q(('What does `thread::scope` allow that `thread::spawn` does not?', 'Apa yang diizinkan `thread::scope` tetapi tidak oleh `thread::spawn`?'),
    [('Borrowing local variables without `move`', 'Meminjam variabel lokal tanpa `move`'), ('Running faster', 'Berjalan lebih cepat'), ('Skipping join', 'Melewatkan join')], 0,
    ('All scoped threads finish before the scope returns.', 'Semua scoped thread selesai sebelum scope kembali.')),
], [
  T(('Worker queue', 'Antrean pekerja'),
    ('''
    Simulate workers with a channel. Each input line is a job `<worker> <number>`. For each line, a producer function `fn submit(tx: &Sender<(String, u64)>, …)` sends the job. After all are sent, drop the sender and let the consumer receive every job, computing the number's digit sum. Print `<worker>: <number> -> <digit sum>` per job in arrival order, then `jobs <n>, total <sum of digit sums>`.
    ''', '''
    Simulasikan pekerja dengan channel. Setiap baris masukan adalah tugas `<pekerja> <angka>`. Untuk setiap baris, fungsi produsen `fn submit(tx: &Sender<(String, u64)>, …)` mengirim tugasnya. Setelah semuanya terkirim, drop sender-nya lalu biarkan konsumen menerima setiap tugas, sambil menghitung jumlah digit angkanya. Cetak `<pekerja>: <angka> -> <jumlah digit>` per tugas sesuai urutan kedatangan, lalu `jobs <n>, total <jumlah semua jumlah digit>`.
    '''),
    RS('''
    use std::io;
    use std::sync::mpsc::{self, Sender};

    fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
        @TODO@
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let (tx, rx) = mpsc::channel::<(String, u64)>();
        for line in input.lines() {
            let (w, n) = line.split_once(' ').unwrap();
            submit(&tx, w, n.trim().parse().unwrap());
        }
        drop(tx);
        println!("{}", rx.iter().count());
    }
    '''),
    RS('''
    use std::io;
    use std::sync::mpsc::{self, Sender};

    fn submit(tx: &Sender<(String, u64)>, worker: &str, n: u64) {
        tx.send((worker.to_string(), n)).unwrap();
    }

    fn digit_sum(mut n: u64) -> u64 {
        let mut s = 0;
        while n > 0 {
            s += n % 10;
            n /= 10;
        }
        s
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let (tx, rx) = mpsc::channel::<(String, u64)>();
        for line in input.lines() {
            let (w, n) = line.split_once(' ').unwrap();
            submit(&tx, w, n.trim().parse().unwrap());
        }
        drop(tx);
        let (mut jobs, mut total) = (0, 0);
        for (worker, n) in rx {
            let s = digit_sum(n);
            println!("{worker}: {n} -> {s}");
            jobs += 1;
            total += s;
        }
        println!("jobs {jobs}, total {total}");
    }
    '''),
    [('w1 123\nw2 99\n', 'w1: 123 -> 6\nw2: 99 -> 18\njobs 2, total 24\n'), ('solo 0\n', 'solo: 0 -> 0\njobs 1, total 0\n'), ('a 1000000007\nb 5\na 11\n', 'a: 1000000007 -> 8\nb: 5 -> 5\na: 11 -> 2\njobs 3, total 15\n')],
    ('''
    **Theory.** A channel is a queue: `send` moves the value in, and the receiver gets values in the order they were sent. `for (worker, n) in rx` keeps receiving until every `Sender` is gone, so `drop(tx)` is what lets the loop end; forgetting it would make a threaded program wait forever. With real threads each `submit` would run inside `thread::spawn(move || …)` with its own `tx.clone()`.

    **Practice.** `send` returns a `Result` because the receiver may already be gone.
    ''', '''
    **Teori.** Channel adalah antrean: `send` memindahkan nilai ke dalamnya, dan penerima mendapat nilai sesuai urutan pengirimannya. `for (worker, n) in rx` terus menerima sampai semua `Sender` hilang, jadi `drop(tx)` itulah yang membuat loop-nya berakhir; melupakannya akan membuat program ber-thread menunggu selamanya. Dengan thread sungguhan, setiap `submit` akan berjalan di dalam `thread::spawn(move || …)` dengan `tx.clone()` miliknya sendiri.

    **Praktik.** `send` mengembalikan `Result` karena penerimanya mungkin sudah tidak ada.
    ''')),
  T(('Shared counter with a lock', 'Penghitung bersama dengan lock'),
    ('''
    A web server counts visits in `Arc<Mutex<BTreeMap<String, u32>>>`. Each input line is a page path; give every line to a handler function `fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str)` holding its own `Arc` clone. Then print each page with its count (sorted), `distinct <n>` and `busiest <page>` (alphabetically first on ties), or `no visits` for empty input.
    ''', '''
    Sebuah web server menghitung kunjungan di `Arc<Mutex<BTreeMap<String, u32>>>`. Setiap baris masukan adalah path halaman; serahkan setiap baris ke fungsi penangan `fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str)` yang memegang clone `Arc` miliknya sendiri. Lalu cetak setiap halaman beserta jumlahnya (terurut), `distinct <n>`, dan `busiest <halaman>` (yang pertama menurut abjad bila seri), atau `no visits` untuk masukan kosong.
    '''),
    RS('''
    use std::collections::BTreeMap;
    use std::io;
    use std::sync::{Arc, Mutex};

    fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
        @TODO@
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let stats = Arc::new(Mutex::new(BTreeMap::new()));
        for line in input.lines() {
            visit(&Arc::clone(&stats), line.trim());
        }
        println!("{:?}", stats.lock().unwrap());
    }
    '''),
    RS('''
    use std::collections::BTreeMap;
    use std::io;
    use std::sync::{Arc, Mutex};

    fn visit(stats: &Arc<Mutex<BTreeMap<String, u32>>>, page: &str) {
        let mut map = stats.lock().unwrap();
        *map.entry(page.to_string()).or_insert(0) += 1;
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let stats = Arc::new(Mutex::new(BTreeMap::new()));
        for line in input.lines() {
            visit(&Arc::clone(&stats), line.trim());
        }
        let map = stats.lock().unwrap();
        if map.is_empty() {
            println!("no visits");
            return;
        }
        for (page, n) in map.iter() {
            println!("{page} {n}");
        }
        println!("distinct {}", map.len());
        let best = map.iter().rev().max_by_key(|(_, n)| **n).unwrap();
        println!("busiest {}", best.0);
    }
    '''),
    [('/home\n/shop\n/home\n', '/home 2\n/shop 1\ndistinct 2\nbusiest /home\n'), ('/b\n/a\n', '/a 1\n/b 1\ndistinct 2\nbusiest /a\n'), ('', 'no visits\n')],
    ('''
    **Theory.** `Mutex` lets only one holder change the map at a time, and `Arc` shares the mutex between handlers (threads, in a real server). `lock()` returns a guard; when it goes out of scope at the end of `visit`, the lock is released automatically, so there is no unlock to forget.

    **Practice.** The map is already sorted, so iterating it in reverse and taking `max_by_key` (which keeps the last maximum) picks the alphabetically first page among ties.
    ''', '''
    **Teori.** `Mutex` hanya mengizinkan satu pemegang mengubah map pada satu waktu, dan `Arc` membagikan mutex-nya ke para penangan (thread, di server sungguhan). `lock()` mengembalikan guard; ketika guard keluar dari cakupan di akhir `visit`, lock dilepas otomatis, jadi tidak ada unlock yang bisa terlupa.

    **Praktik.** Map-nya sudah terurut, jadi beriterasi terbalik lalu mengambil `max_by_key` (yang mempertahankan maksimum terakhir) memilih halaman yang pertama menurut abjad di antara yang seri.
    ''')),
])

exam(L, 'testing', [
  Q(('Which command runs the tests in a Cargo project?', 'Perintah mana yang menjalankan tes di proyek Cargo?'),
    [('`cargo run`', '`cargo run`'), ('`cargo test`', '`cargo test`'), ('`rustc --test` only', 'Hanya `rustc --test`')], 1,
    ('It compiles the cfg(test) code too.', 'Ia juga mengompilasi kode cfg(test).')),
  Q(('What does `#[should_panic]` mean on a test?', 'Apa arti `#[should_panic]` pada sebuah tes?'),
    [('The test passes only if the code panics', 'Tes lulus hanya jika kodenya panic'), ('Panics are ignored', 'Panic diabaikan'), ('The test is skipped', 'Tesnya dilewati')], 0,
    ('Add `expected = "…"` to check the message.', 'Tambahkan `expected = "…"` untuk memeriksa pesannya.')),
  Q(('What should a test check first for a function that splits a bill?', 'Apa yang sebaiknya pertama diperiksa tes untuk fungsi yang membagi tagihan?'),
    [('Only a typical case', 'Hanya kasus biasa'), ('Typical cases plus edge cases like zero people and remainders', 'Kasus biasa ditambah kasus tepi seperti nol orang dan sisa bagi'), ('Nothing, the compiler checks it', 'Tidak ada, compiler sudah memeriksa')], 1,
    ('Bugs hide at the edges.', 'Bug bersembunyi di tepi.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `split_bill(total, people)` should return each person's share, where the first `total % people` people pay one more, so the shares always add up to the total; with 0 people it returns an error. The starter has a buggy version and a small test runner. Fix the function so every test in the runner passes; then, for each input line `total people`, print the shares joined by spaces or `error: no people`. The runner's report must stay as the first output line.
    ''', '''
    `split_bill(total, people)` seharusnya mengembalikan bagian setiap orang, dengan `total % people` orang pertama membayar satu lebih banyak, sehingga jumlah bagian selalu sama dengan total; dengan 0 orang ia mengembalikan error. Starter berisi versi yang bermasalah dan runner tes kecil. Perbaiki fungsinya agar setiap tes di runner lulus; lalu, untuk setiap baris masukan `total orang`, cetak bagian-bagiannya digabung spasi atau `error: no people`. Laporan runner harus tetap menjadi baris output pertama.
    '''),
    RS('''
    use std::io;

    fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
        @TODO@
        Ok(vec![total / people; people as usize])
    }

    fn run_tests() -> String {
        let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
            (100, 4, Ok(vec![25, 25, 25, 25])),
            (10, 3, Ok(vec![4, 3, 3])),
            (5, 0, Err("no people".to_string())),
        ];
        let mut passed = 0;
        for (total, people, expected) in &cases {
            if split_bill(*total, *people) == *expected {
                passed += 1;
            }
        }
        format!("tests {passed}/{}", cases.len())
    }

    fn main() {
        println!("{}", run_tests());
        let input = io::read_to_string(io::stdin()).unwrap();
        println!("{}", input.lines().count());
    }
    '''),
    RS('''
    use std::io;

    fn split_bill(total: u64, people: u64) -> Result<Vec<u64>, String> {
        if people == 0 {
            return Err("no people".to_string());
        }
        let base = total / people;
        let extra = total % people;
        Ok((0..people).map(|i| base + u64::from(i < extra)).collect())
    }

    fn run_tests() -> String {
        let cases: [(u64, u64, Result<Vec<u64>, String>); 3] = [
            (100, 4, Ok(vec![25, 25, 25, 25])),
            (10, 3, Ok(vec![4, 3, 3])),
            (5, 0, Err("no people".to_string())),
        ];
        let mut passed = 0;
        for (total, people, expected) in &cases {
            if split_bill(*total, *people) == *expected {
                passed += 1;
            }
        }
        format!("tests {passed}/{}", cases.len())
    }

    fn main() {
        println!("{}", run_tests());
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let (t, p) = line.split_once(' ').unwrap();
            match split_bill(t.parse().unwrap(), p.trim().parse().unwrap()) {
                Ok(shares) => println!("{}", shares.iter().map(|s| s.to_string()).collect::<Vec<_>>().join(" ")),
                Err(e) => println!("error: {e}"),
            }
        }
    }
    '''),
    [('100 3\n', 'tests 3/3\n34 33 33\n'), ('7 0\n9 9\n', 'tests 3/3\nerror: no people\n1 1 1 1 1 1 1 1 1\n'), ('2 5\n', 'tests 3/3\n1 1 0 0 0\n')],
    ('''
    **Theory.** The buggy version divides only, so 10 / 3 gives three shares of 3 and one rupiah disappears; with 0 people it panics on division by zero, which is what running the starter shows. The tests encode both rules: shares sum to the total, and zero people is an error. `u64::from(i < extra)` turns `true` into 1, giving the remainder to the first people.

    **Practice.** Write the edge cases as tests before fixing: when the report says `tests 3/3`, the function matches the specification.
    ''', '''
    **Teori.** Versi yang bermasalah hanya membagi, sehingga 10 / 3 memberi tiga bagian bernilai 3 dan satu rupiah hilang; dengan 0 orang ia panic karena pembagian dengan nol, seperti yang terlihat saat starter dijalankan. Tes-tesnya mengodekan kedua aturan: jumlah bagian sama dengan total, dan nol orang adalah error. `u64::from(i < extra)` mengubah `true` menjadi 1, memberi sisa bagi kepada orang-orang pertama.

    **Praktik.** Tulis kasus tepi sebagai tes sebelum memperbaiki: ketika laporannya berbunyi `tests 3/3`, fungsinya sudah sesuai spesifikasi.
    ''')),
  T(('Assert helper', 'Fungsi bantu assert'),
    ('''
    Write `fn check(name: &str, got: i64, want: i64) -> bool` that prints `ok <name>` when equal, or `FAIL <name>: got <got>, want <want>`, and returns whether it passed. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers. Evaluate it, call `check`, and finish with `<passed> passed, <failed> failed`.
    ''', '''
    Tulis `fn check(name: &str, got: i64, want: i64) -> bool` yang mencetak `ok <nama>` ketika sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan mengembalikan apakah lulus. Setiap baris masukan berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` dengan bilangan bulat. Evaluasi ekspresinya, panggil `check`, dan akhiri dengan `<lulus> passed, <gagal> failed`.
    '''),
    RS('''
    use std::io;

    fn check(name: &str, got: i64, want: i64) -> bool {
        @TODO@
        got == want
    }

    fn eval(expr: &str) -> i64 {
        0
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let p: Vec<&str> = line.split_whitespace().collect();
            check(p[0], eval(p[1]), p[2].parse().unwrap());
        }
    }
    '''),
    RS('''
    use std::io;

    fn check(name: &str, got: i64, want: i64) -> bool {
        if got == want {
            println!("ok {name}");
            true
        } else {
            println!("FAIL {name}: got {got}, want {want}");
            false
        }
    }

    fn eval(expr: &str) -> i64 {
        let pos = expr[1..].find(['+', '-', '*']).map(|i| i + 1).unwrap();
        let a: i64 = expr[..pos].parse().unwrap();
        let b: i64 = expr[pos + 1..].parse().unwrap();
        match &expr[pos..pos + 1] {
            "+" => a + b,
            "-" => a - b,
            _ => a * b,
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let (mut passed, mut failed) = (0, 0);
        for line in input.lines() {
            let p: Vec<&str> = line.split_whitespace().collect();
            if check(p[0], eval(p[1]), p[2].parse().unwrap()) {
                passed += 1;
            } else {
                failed += 1;
            }
        }
        println!("{passed} passed, {failed} failed");
    }
    '''),
    [('add 2+3 5\nmul 4*5 21\n', 'ok add\nFAIL mul: got 20, want 21\n1 passed, 1 failed\n'), ('neg -3+1 -2\nsub 10-15 -5\n', 'ok neg\nok sub\n2 passed, 0 failed\n'), ('big 100000*100000 10000000000\n', 'ok big\n1 passed, 0 failed\n')],
    ('''
    **Theory.** This is what `assert_eq!` does, minus the panic: compare, report both values on failure, and let the caller count results. Showing `got` and `want` side by side is what makes a failing test quick to diagnose. Searching for the operator from index 1 lets the first number be negative.

    **Practice.** `i64` holds 100000 × 100000 = 10¹⁰, which overflows `i32`.
    ''', '''
    **Teori.** Inilah yang dilakukan `assert_eq!`, minus panic-nya: membandingkan, melaporkan kedua nilai saat gagal, dan membiarkan pemanggil menghitung hasilnya. Menampilkan `got` dan `want` berdampingan membuat tes yang gagal cepat didiagnosis. Mencari operator mulai dari indeks 1 membuat angka pertama boleh negatif.

    **Praktik.** `i64` menampung 100000 × 100000 = 10¹⁰, yang membuat `i32` overflow.
    ''')),
])

exam(L, 'idioms', [
  Q(('Which is more idiomatic for "value or default"?', 'Mana yang lebih idiomatis untuk "nilai atau bawaan"?'),
    [('`match opt { Some(v) => v, None => 0 }`', '`match opt { Some(v) => v, None => 0 }`'), ('`opt.unwrap_or(0)`', '`opt.unwrap_or(0)`'), ('`opt.unwrap()`', '`opt.unwrap()`')], 1,
    ('Same meaning, one call.', 'Arti sama, satu pemanggilan.')),
  Q(('What does `let Some(x) = opt else { return; };` do?', 'Apa yang dilakukan `let Some(x) = opt else { return; };`?'),
    [('Binds x or leaves the function', 'Mengikat x atau keluar dari fungsi'), ('Panics on None', 'Panic pada None'), ('Loops', 'Mengulang')], 0,
    ('The else block must diverge.', 'Blok else harus keluar (diverge).')),
  Q(('Why prefer `&str` over `String` in a parameter that only reads text?', 'Mengapa lebih memilih `&str` daripada `String` di parameter yang hanya membaca teks?'),
    [('It accepts both String and literals without taking ownership', 'Ia menerima String dan literal tanpa mengambil kepemilikan'), ('It is mutable', 'Bisa diubah'), ('No reason', 'Tidak ada alasan')], 0,
    ('Borrow when you do not need to own.', 'Pinjam ketika tidak perlu memiliki.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written like C. Rewrite `fn summary(lines: &[&str]) -> String` idiomatically (iterators, `filter_map`, `Option` combinators, no index loops). It parses each line as an integer, ignores the ones that fail, and returns `count=<n> sum=<s> max=<m> evens=<e>` where `max` is `-` when there are no numbers. Print the summary of the input lines.
    ''', '''
    Starter-nya berjalan tetapi ditulis seperti C. Tulis ulang `fn summary(lines: &[&str]) -> String` secara idiomatis (iterator, `filter_map`, kombinator `Option`, tanpa loop indeks). Fungsi itu mem-parse setiap baris sebagai bilangan bulat, mengabaikan yang gagal, dan mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berupa `-` ketika tidak ada angka. Cetak ringkasan dari baris-baris masukan.
    '''),
    RS('''
    use std::io;

    fn summary(lines: &[&str]) -> String {
        let mut count = 0;
        let mut sum = 0;
        let mut max = i64::MIN;
        let mut evens = 0;
        let mut i = 0;
        while i < lines.len() {
            let r = lines[i].trim().parse::<i64>();
            if r.is_ok() {
                let n = r.unwrap();
                count = count + 1;
                sum = sum + n;
                if n > max {
                    max = n;
                }
                if n % 2 == 0 {
                    evens = evens + 1;
                }
            }
            i = i + 1;
        }
        @TODO@
        let max_text = if count == 0 { "-".to_string() } else { max.to_string() };
        format!("count={} sum={} max={} evens={}", count, sum, max_text, evens)
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let lines: Vec<&str> = input.lines().collect();
        println!("{}", summary(&lines));
    }
    '''),
    RS('''
    use std::io;

    fn summary(lines: &[&str]) -> String {
        let nums: Vec<i64> = lines.iter().filter_map(|l| l.trim().parse().ok()).collect();
        let sum: i64 = nums.iter().sum();
        let max = nums.iter().max().map_or("-".to_string(), |m| m.to_string());
        let evens = nums.iter().filter(|&&n| n % 2 == 0).count();
        format!("count={} sum={sum} max={max} evens={evens}", nums.len())
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        let lines: Vec<&str> = input.lines().collect();
        println!("{}", summary(&lines));
    }
    '''),
    [('4\nx\n-7\n10\n', 'count=3 sum=7 max=10 evens=2\n'), ('a\nb\n', 'count=0 sum=0 max=- evens=0\n'), ('-2\n -4 \n3.5\n', 'count=2 sum=-6 max=-2 evens=2\n')],
    ('''
    **Theory.** `filter_map(|l| l.trim().parse().ok())` parses and drops failures in one step: `ok()` turns `Result` into `Option`, and `filter_map` keeps only the `Some` values. `max()` returns an `Option`, so `map_or` handles the empty case without a sentinel like `i64::MIN`. `-4 % 2` is `0` in Rust, so negative even numbers count.

    **Practice.** Each statistic becomes one readable line; there is no index to get wrong.
    ''', '''
    **Teori.** `filter_map(|l| l.trim().parse().ok())` mem-parse dan membuang yang gagal dalam satu langkah: `ok()` mengubah `Result` menjadi `Option`, dan `filter_map` hanya mempertahankan nilai `Some`. `max()` mengembalikan `Option`, jadi `map_or` menangani kasus kosong tanpa nilai penanda seperti `i64::MIN`. `-4 % 2` bernilai `0` di Rust, jadi bilangan genap negatif ikut terhitung.

    **Praktik.** Setiap statistik menjadi satu baris yang mudah dibaca; tidak ada indeks yang bisa salah.
    ''')),
  T(('Builder with Default', 'Builder dengan Default'),
    ('''
    Define `struct Order { item: String, qty: u32, express: bool, note: Option<String> }` with a `Default` (item `unknown`, qty 1, express false, note None). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); missing keys use the default, unknown keys are ignored. Start each order from `Order::default()` and print `<qty>x <item><" (express)" if express><" - " + note if present>`.
    ''', '''
    Definisikan `struct Order { item: String, qty: u32, express: bool, note: Option<String> }` dengan `Default` (item `unknown`, qty 1, express false, note None). Setiap baris masukan berisi pasangan `kunci=nilai` yang dipisah spasi (`item`, `qty`, `express`, `note`); kunci yang tidak ada memakai nilai bawaan, kunci yang tidak dikenal diabaikan. Mulai setiap pesanan dari `Order::default()` lalu cetak `<qty>x <item>`, diikuti ` (express)` jika express, lalu ` - <note>` jika note ada.
    '''),
    RS('''
    use std::io;

    struct Order {
        item: String,
        qty: u32,
        express: bool,
        note: Option<String>,
    }

    @TODO@

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            println!("{line}");
        }
    }
    '''),
    RS('''
    use std::io;

    struct Order {
        item: String,
        qty: u32,
        express: bool,
        note: Option<String>,
    }

    impl Default for Order {
        fn default() -> Self {
            Order { item: "unknown".into(), qty: 1, express: false, note: None }
        }
    }

    impl Order {
        fn describe(&self) -> String {
            let mut s = format!("{}x {}", self.qty, self.item);
            if self.express {
                s += " (express)";
            }
            if let Some(note) = &self.note {
                s += &format!(" - {note}");
            }
            s
        }
    }

    fn main() {
        let input = io::read_to_string(io::stdin()).unwrap();
        for line in input.lines() {
            let mut order = Order::default();
            for pair in line.split_whitespace() {
                let Some((key, value)) = pair.split_once('=') else { continue };
                match key {
                    "item" => order.item = value.to_string(),
                    "qty" => order.qty = value.parse().unwrap_or(order.qty),
                    "express" => order.express = value == "true",
                    "note" => order.note = Some(value.to_string()),
                    _ => {}
                }
            }
            println!("{}", order.describe());
        }
    }
    '''),
    [('item=tea qty=2\n', '2x tea\n'), ('item=cake express=true note=birthday\nqty=3\n', '1x cake (express) - birthday\n3x unknown\n'), ('color=red qty=x item=rice\nexpress=false\n', '1x rice\n1x unknown\n')],
    ('''
    **Theory.** `Default` gathers sensible starting values in one place, so every order starts complete and parsing only overrides what the line mentions. `let … else { continue }` skips malformed pairs without nesting, and `Option<String>` makes "no note" explicit instead of using an empty string. With fixed values known up front, `Order { qty: 3, ..Default::default() }` would set one field and default the rest.

    **Practice.** `unwrap_or(order.qty)` keeps the default when `qty` is not a number.
    ''', '''
    **Teori.** `Default` mengumpulkan nilai awal yang masuk akal di satu tempat, sehingga setiap pesanan dimulai lengkap dan parsing hanya menimpa yang disebut barisnya. `let … else { continue }` melewati pasangan yang rusak tanpa bersarang, dan `Option<String>` membuat "tanpa catatan" menjadi eksplisit alih-alih memakai string kosong. Dengan nilai tetap yang sudah diketahui, `Order { qty: 3, ..Default::default() }` akan mengatur satu field dan memakai bawaan untuk sisanya.

    **Praktik.** `unwrap_or(order.qty)` mempertahankan nilai bawaan ketika `qty` bukan angka.
    ''')),
])
