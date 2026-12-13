import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'php'

exam(L, 'memory', [
  Q(('A function receives an object and sets one of its properties. Does the caller see it?', 'Sebuah fungsi menerima objek lalu mengubah salah satu property-nya. Apakah pemanggil melihatnya?'),
    [('Yes, both hold a handle to the same object', 'Ya, keduanya memegang handle ke objek yang sama'), ('No, objects are copied', 'Tidak, objek disalin'), ('Only with &', 'Hanya dengan &')], 0,
    ('Arrays, by contrast, are copied.', 'Sebaliknya, array disalin.')),
  Q(('What does copy-on-write mean for `$b = $a;` with a big array?', 'Apa arti copy-on-write untuk `$b = $a;` dengan array besar?'),
    [('Nothing is copied until one of them changes', 'Tidak ada yang disalin sampai salah satunya berubah'), ('The array is copied at once', 'Array-nya langsung disalin'), ('Both share it forever', 'Keduanya berbagi selamanya')], 0,
    ('Assignment stays cheap.', 'Assignment tetap murah.')),
  Q(('When is an object without cycles freed?', 'Kapan objek tanpa siklus dibebaskan?'),
    [('As soon as no variable refers to it', 'Begitu tidak ada variabel yang merujuknya'), ('At the end of the script only', 'Hanya di akhir skrip'), ('When you call free()', 'Ketika kamu memanggil free()')], 0,
    ('Cycles wait for the cycle collector.', 'Siklus menunggu pengumpul siklus.')),
], [
  T(('Linked stack', 'Stack berantai'),
    ('''
    Implement a stack of ints as a linked list: `final class Node` with readonly `int $value` and `?Node $next`, and `final class LinkedStack` holding the top node and a count. Provide `push(int $v): void`, `pop(): ?int`, `peek(): ?int` and `count(): int`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <count>`. Do not use PHP arrays for the stack.
    ''', '''
    Implementasikan stack berisi int sebagai linked list: `final class Node` dengan `int $value` dan `?Node $next` yang readonly, dan `final class LinkedStack` yang memegang node teratas dan jumlahnya. Sediakan `push(int $v): void`, `pop(): ?int`, `peek(): ?int`, dan `count(): int`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <jumlah>`. Jangan memakai array PHP untuk stack-nya.
    '''),
    '''
    <?php
    final class Node
    {
        public function __construct(public readonly int $value, public readonly ?Node $next) {}
    }

    final class LinkedStack
    {
        @TODO@
        public function count(): int
        {
            return 0;
        }
    }

    $stack = new LinkedStack();
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line));
    }
    echo "left ", $stack->count(), "\\n";
    ''',
    '''
    <?php
    final class Node
    {
        public function __construct(public readonly int $value, public readonly ?Node $next) {}
    }

    final class LinkedStack
    {
        private ?Node $top = null;
        private int $size = 0;

        public function push(int $v): void
        {
            $this->top = new Node($v, $this->top);
            $this->size++;
        }

        public function pop(): ?int
        {
            if ($this->top === null) {
                return null;
            }
            $value = $this->top->value;
            $this->top = $this->top->next;
            $this->size--;
            return $value;
        }

        public function peek(): ?int
        {
            return $this->top?->value;
        }

        public function count(): int
        {
            return $this->size;
        }
    }

    $stack = new LinkedStack();
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line));
        $result = match ($p[0]) {
            "push" => $stack->push((int) $p[1]),
            "pop" => ($v = $stack->pop()) === null ? "empty" : "popped $v",
            default => ($v = $stack->peek()) === null ? "empty" : "peeked $v",
        };
        if ($result !== null) {
            echo $result, "\\n";
        }
    }
    echo "left ", $stack->count(), "\\n";
    ''',
    ct('memory', 0),
    ('''
    **Theory.** Each `Node` holds a handle to the next one, so the stack is a chain of objects. `push` creates a node pointing at the old top; `pop` moves `$top` to `$top->next`. The popped node is no longer referenced, so its reference count reaches zero and PHP frees it at once. Readonly properties make each node immutable; only `$top` changes.

    **Practice.** `?int` says "maybe no value" without a magic number, and `$this->top?->value` gives `null` for an empty stack.
    ''', '''
    **Teori.** Setiap `Node` memegang handle ke node berikutnya, jadi stack-nya adalah rantai objek. `push` membuat node yang menunjuk ke puncak lama; `pop` memindahkan `$top` ke `$top->next`. Node yang di-pop tidak dirujuk lagi, jadi hitungan referensinya mencapai nol dan PHP langsung membebaskannya. Property readonly membuat setiap node immutable; hanya `$top` yang berubah.

    **Praktik.** `?int` menyatakan "mungkin tidak ada nilai" tanpa bilangan ajaib, dan `$this->top?->value` memberi `null` untuk stack kosong.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one playlist object: `$userA = new Playlist(); $userB = $userA;`. `Playlist` keeps a private array of songs with `add`, `remove` (returns false when the song is missing) and `songs`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <true|false>` from `$userA === $userB`.
    ''', '''
    Dua pengguna berbagi satu objek playlist: `$userA = new Playlist(); $userB = $userA;`. `Playlist` menyimpan array lagu privat dengan `add`, `remove` (mengembalikan false jika lagunya tidak ada), dan `songs`. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <true|false>` dari `$userA === $userB`.
    '''),
    '''
    <?php
    final class Playlist
    {
        @TODO@
    }

    $userA = new Playlist();
    $userB = $userA;
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line), 3);
        $playlist = $p[0] === "a" ? $userA : $userB;
    }
    echo "same ", var_export($userA === $userB, true), "\\n";
    ''',
    '''
    <?php
    final class Playlist
    {
        /** @var list<string> */
        private array $songs = [];

        public function add(string $song): void
        {
            $this->songs[] = $song;
        }

        public function remove(string $song): bool
        {
            $i = array_search($song, $this->songs, true);
            if ($i === false) {
                return false;
            }
            array_splice($this->songs, $i, 1);
            return true;
        }

        public function songs(): array
        {
            return $this->songs;
        }
    }

    $userA = new Playlist();
    $userB = $userA;
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line), 3);
        $playlist = $p[0] === "a" ? $userA : $userB;
        if ($p[1] === "add") {
            $playlist->add($p[2]);
        } elseif ($p[1] === "remove") {
            if (!$playlist->remove($p[2])) {
                echo "not found\\n";
            }
        } else {
            $songs = $playlist->songs();
            echo "$p[0]: ", $songs === [] ? "empty" : implode(", ", $songs), "\\n";
        }
    }
    echo "same ", var_export($userA === $userB, true), "\\n";
    ''',
    ct('memory', 1, fix=lambda o: o.replace('owners 3', 'same true')),
    ('''
    **Theory.** `$userB = $userA;` copies the object handle, so both variables reach one `Playlist`: a song added through `b` is visible through `a`, and `===` is true because it is the same instance. If `Playlist` were a plain array, the assignment would have made an independent copy. `songs()` returns the array by value, so callers cannot change the list behind the object's back.

    **Practice.** `array_search(…, true)` compares strictly and `array_splice` removes the element and renumbers the list.
    ''', '''
    **Teori.** `$userB = $userA;` menyalin handle objeknya, jadi kedua variabel menjangkau satu `Playlist`: lagu yang ditambah lewat `b` terlihat lewat `a`, dan `===` bernilai true karena instance-nya sama. Jika `Playlist` hanyalah array biasa, assignment itu akan membuat salinan yang mandiri. `songs()` mengembalikan array berdasarkan nilai, jadi pemanggil tidak bisa mengubah list tanpa sepengetahuan objeknya.

    **Praktik.** `array_search(…, true)` membandingkan secara ketat dan `array_splice` membuang elemen lalu menomori ulang list-nya.
    ''')),
])

exam(L, 'concurrency', [
  Q(('Do two PHP-FPM requests share PHP variables?', 'Apakah dua permintaan PHP-FPM berbagi variabel PHP?'),
    [('No, each runs in its own worker with its own memory', 'Tidak, masing-masing berjalan di worker-nya sendiri dengan memorinya sendiri'), ('Yes', 'Ya'), ('Only globals', 'Hanya variabel global')], 0,
    ('Share state through a database, cache or files.', 'Bagikan state lewat database, cache, atau file.')),
  Q(('What does `$gen->current()` return for a generator that has just been created?', 'Apa yang dikembalikan `$gen->current()` untuk generator yang baru dibuat?'),
    [('The first yielded value (the generator runs up to its first yield)', 'Nilai pertama yang di-yield (generator berjalan sampai yield pertamanya)'), ('null always', 'Selalu null'), ('An error', 'Error')], 0,
    ('next() moves to the following yield.', 'next() berpindah ke yield berikutnya.')),
  Q(('What does `flock($h, LOCK_EX)` do when another process holds the lock?', 'Apa yang dilakukan `flock($h, LOCK_EX)` ketika proses lain memegang lock-nya?'),
    [('Waits until it is released', 'Menunggu sampai lock-nya dilepas'), ('Fails at once', 'Langsung gagal'), ('Takes it anyway', 'Tetap mengambilnya')], 0,
    ('LOCK_NB makes it fail instead of waiting.', 'LOCK_NB membuatnya gagal alih-alih menunggu.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks with generators. Each input line is `name work`. Write `function job(string $name, int $work): Generator` that, for each slice of at most 3 units, yields `[$ran, $left]`. The scheduler advances every unfinished job once per round, in input order, and prints `<name> ran <units>, <left> left`; when a slice leaves 0, it also prints `<name> finished at round <r>` and drops the job. Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif dengan generator. Setiap baris input berisi `nama kerja`. Tulis `function job(string $name, int $work): Generator` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `[$ran, $left]`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak `<nama> ran <unit>, <sisa> left`; ketika sebuah potongan menyisakan 0, ia juga mencetak `<nama> finished at round <r>` dan membuang job itu. Akhiri dengan `rounds <r>`.
    '''),
    '''
    <?php
    function job(string $name, int $work): Generator
    {
        @TODO@
        yield [0, 0];
    }

    $jobs = [];
    while (($line = fgets(STDIN)) !== false) {
        [$name, $work] = explode(" ", trim($line));
        $jobs[$name] = job($name, (int) $work);
    }
    $round = 0;
    echo "rounds $round\\n";
    ''',
    '''
    <?php
    function job(string $name, int $work): Generator
    {
        while ($work > 0) {
            $slice = min(3, $work);
            $work -= $slice;
            yield [$slice, $work];
        }
    }

    $jobs = [];
    while (($line = fgets(STDIN)) !== false) {
        [$name, $work] = explode(" ", trim($line));
        $jobs[$name] = job($name, (int) $work);
    }
    $round = 0;
    while ($jobs !== []) {
        $round++;
        foreach ($jobs as $name => $job) {
            [$ran, $left] = $job->current();
            echo "$name ran $ran, $left left\\n";
            $job->next();
            if ($left === 0) {
                echo "$name finished at round $round\\n";
                unset($jobs[$name]);
            }
        }
    }
    echo "rounds $round\\n";
    ''',
    ct('concurrency', 0),
    ('''
    **Theory.** A generator runs until its next `yield` and then pauses with `$work` remembered; `current()` reads the yielded slice and `next()` resumes it. Advancing every job once per round is cooperative multitasking: no threads, and each job decides where it can pause. Yielding `[$ran, $left]` instead of text lets the scheduler see that a job is done in the same round.

    **Practice.** `foreach` over `$jobs` works on a copy of the array, so `unset($jobs[$name])` inside the loop is safe.
    ''', '''
    **Teori.** Generator berjalan sampai `yield` berikutnya lalu berhenti sejenak dengan `$work` tetap diingat; `current()` membaca potongan yang di-yield dan `next()` melanjutkannya. Memajukan setiap job sekali per ronde adalah multitasking kooperatif: tanpa thread, dan setiap job menentukan di mana ia boleh berhenti. Meng-yield `[$ran, $left]` alih-alih teks membuat penjadwal bisa melihat bahwa sebuah job selesai di ronde yang sama.

    **Praktik.** `foreach` atas `$jobs` bekerja pada salinan array, jadi `unset($jobs[$name])` di dalam loop aman dilakukan.
    ''')),
  T(('Locked visit counters', 'Penghitung kunjungan terkunci'),
    ('''
    A site counts visits for the pages `/home`, `/shop`, `/cart`, `/help` in `visits.json`, shared by many PHP processes. Write `function hit(string $path, string $page): int` that opens the file with mode `"c+"`, takes an exclusive `flock`, reads the JSON counts (an empty file means no counts), increments the page, writes the JSON back, releases the lock and returns the new count. Each input line is a path: print `<path> #<n>` for known pages or `<path> 404`. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Sebuah situs menghitung kunjungan untuk halaman `/home`, `/shop`, `/cart`, `/help` di `visits.json`, yang dipakai bersama banyak proses PHP. Tulis `function hit(string $path, string $page): int` yang membuka file dengan mode `"c+"`, mengambil `flock` eksklusif, membaca hitungan JSON (file kosong berarti belum ada hitungan), menambah hitungan halaman itu, menulis JSON kembali, melepas lock, dan mengembalikan hitungan baru. Setiap baris input berisi path: cetak `<path> #<n>` untuk halaman yang dikenal atau `<path> 404`. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.
    '''),
    '''
    <?php
    const PAGES = ["/home", "/shop", "/cart", "/help"];
    const FILE = "visits.json";
    file_put_contents(FILE, "");

    function hit(string $path, string $page): int
    {
        @TODO@
        return 0;
    }

    while (($line = fgets(STDIN)) !== false) {
        $page = trim($line);
    }
    ''',
    '''
    <?php
    const PAGES = ["/home", "/shop", "/cart", "/help"];
    const FILE = "visits.json";
    file_put_contents(FILE, "");

    function hit(string $path, string $page): int
    {
        $h = fopen($path, "c+");
        try {
            flock($h, LOCK_EX);
            $text = stream_get_contents($h);
            $counts = $text === "" ? [] : json_decode($text, true, flags: JSON_THROW_ON_ERROR);
            $counts[$page] = ($counts[$page] ?? 0) + 1;
            ftruncate($h, 0);
            rewind($h);
            fwrite($h, json_encode($counts));
            fflush($h);
            return $counts[$page];
        } finally {
            flock($h, LOCK_UN);
            fclose($h);
        }
    }

    while (($line = fgets(STDIN)) !== false) {
        $page = trim($line);
        if (!in_array($page, PAGES, true)) {
            echo "$page 404\\n";
            continue;
        }
        echo "$page #", hit(FILE, $page), "\\n";
    }
    $counts = json_decode(file_get_contents(FILE) ?: "{}", true);
    foreach (PAGES as $page) {
        if (($counts[$page] ?? 0) > 0) {
            echo "$page {$counts[$page]}\\n";
        }
    }
    echo "total ", array_sum($counts), "\\n";
    ''',
    ct('concurrency', 1),
    ('''
    **Theory.** Reading, incrementing and writing are three steps; without the lock, two processes could both read 1 and both write 2, losing a visit. `flock($h, LOCK_EX)` makes the whole read-modify-write happen for one process at a time. Mode `"c+"` opens for reading and writing, creates the file if needed and does **not** truncate it, so the old counts are still there to read; `ftruncate` and `rewind` replace them afterwards.

    **Practice.** Releasing the lock and closing the file in `finally` keeps other processes from waiting forever if something throws.
    ''', '''
    **Teori.** Membaca, menambah, dan menulis adalah tiga langkah; tanpa lock, dua proses bisa sama-sama membaca 1 lalu sama-sama menulis 2, sehingga satu kunjungan hilang. `flock($h, LOCK_EX)` membuat seluruh baca-ubah-tulis terjadi untuk satu proses pada satu waktu. Mode `"c+"` membuka untuk membaca dan menulis, membuat file jika perlu, dan **tidak** mengosongkannya, jadi hitungan lama masih ada untuk dibaca; `ftruncate` dan `rewind` menggantinya setelah itu.

    **Praktik.** Melepas lock dan menutup file di `finally` mencegah proses lain menunggu selamanya jika ada yang melempar exception.
    ''')),
])

exam(L, 'testing', [
  Q(('What does `assertSame(5, "5")` do in PHPUnit?', 'Apa yang dilakukan `assertSame(5, "5")` di PHPUnit?'),
    [('Fails, because the types differ', 'Gagal, karena tipenya berbeda'), ('Passes', 'Lulus'), ('Throws a TypeError', 'Melempar TypeError')], 0,
    ('assertEquals would pass.', 'assertEquals akan lulus.')),
  Q(('What is a data provider for?', 'Untuk apa data provider?'),
    [('Running one test method with many sets of arguments', 'Menjalankan satu method tes dengan banyak set argumen'), ('Connecting to a database', 'Terhubung ke database'), ('Generating fake users', 'Membuat pengguna palsu')], 0,
    ('Each row is reported separately.', 'Setiap baris dilaporkan terpisah.')),
  Q(('Which tool finds type errors without running the code?', 'Perkakas mana yang menemukan error tipe tanpa menjalankan kode?'),
    [('PHPStan', 'PHPStan'), ('PHPUnit', 'PHPUnit'), ('Composer', 'Composer')], 0,
    ('Psalm does the same.', 'Psalm melakukan hal yang sama.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `splitBill(int $total, int $people): ?array` should return each person's share, where the first `$total % $people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the function so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `splitBill(int $total, int $people): ?array` seharusnya mengembalikan bagian setiap orang, dengan `$total % $people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki fungsinya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.
    '''),
    '''
    <?php
    function splitBill(int $total, int $people): ?array
    {
        @TODO@
        if ($people === 0) {
            return null;
        }
        return array_fill(0, $people, intdiv($total, $people));
    }

    function runTests(): int
    {
        $passed = 0;
        $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
        $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
        $passed += splitBill(5, 0) === null ? 1 : 0;
        return $passed;
    }

    echo "tests ", runTests(), "/3\\n";
    ''',
    '''
    <?php
    function splitBill(int $total, int $people): ?array
    {
        if ($people === 0) {
            return null;
        }
        $base = intdiv($total, $people);
        $extra = $total % $people;
        return array_map(fn(int $i) => $i < $extra ? $base + 1 : $base, range(0, $people - 1));
    }

    function runTests(): int
    {
        $passed = 0;
        $passed += splitBill(100, 4) === [25, 25, 25, 25] ? 1 : 0;
        $passed += splitBill(10, 3) === [4, 3, 3] ? 1 : 0;
        $passed += splitBill(5, 0) === null ? 1 : 0;
        return $passed;
    }

    echo "tests ", runTests(), "/3\\n";
    while (($line = fgets(STDIN)) !== false) {
        [$total, $people] = array_map('intval', explode(" ", trim($line)));
        $shares = splitBill($total, $people);
        echo $shares === null ? "error: no people" : implode(" ", $shares), "\\n";
    }
    ''',
    ct('testing', 0),
    ('''
    **Theory.** The starter passed 2 of 3 tests: the failing case `splitBill(10, 3)` shows that the remainder was lost (3 + 3 + 3 = 9). Spreading `$total % $people` extra units over the first people makes the shares add up. Running the tests before reading input means a broken function is noticed first.

    **Practice.** `===` on arrays checks the same keys, values, types and order, so `[4, 3, 3]` must match exactly.
    ''', '''
    **Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `splitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `$total % $people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. Menjalankan tes sebelum membaca input berarti fungsi yang rusak ketahuan lebih dulu.

    **Praktik.** `===` pada array memeriksa key, nilai, tipe, dan urutan yang sama, jadi `[4, 3, 3]` harus cocok persis.
    ''')),
  T(('Check helper', 'Fungsi bantu pemeriksa'),
    ('''
    Write `final class Checker` with `check(string $name, mixed $got, mixed $want): void` that prints `ok <name>` when the values are identical (`===`), or `FAIL <name>: got <got>, want <want>`, and counts passes and failures, plus `summary(): string` returning `<passed> passed, <failed> failed`. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it as an `int`, call `check` with the expected value as an `int`, and finish with the summary.
    ''', '''
    Tulis `final class Checker` dengan `check(string $name, mixed $got, mixed $want): void` yang mencetak `ok <nama>` ketika nilainya identik (`===`), atau `FAIL <nama>: got <hasil>, want <harapan>`, dan menghitung yang lulus dan gagal, serta `summary(): string` yang mengembalikan `<lulus> passed, <gagal> failed`. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung sebagai `int`, panggil `check` dengan nilai harapan sebagai `int`, lalu akhiri dengan ringkasannya.
    '''),
    '''
    <?php
    final class Checker
    {
        @TODO@
        public function summary(): string
        {
            return "";
        }
    }

    $checker = new Checker();
    while (($line = fgets(STDIN)) !== false) {
        [$name, $expr, $want] = explode(" ", trim($line));
    }
    echo $checker->summary(), "\\n";
    ''',
    '''
    <?php
    final class Checker
    {
        private int $passed = 0;
        private int $failed = 0;

        public function check(string $name, mixed $got, mixed $want): void
        {
            if ($got === $want) {
                $this->passed++;
                echo "ok $name\\n";
                return;
            }
            $this->failed++;
            echo "FAIL $name: got ", var_export($got, true), ", want ", var_export($want, true), "\\n";
        }

        public function summary(): string
        {
            return "{$this->passed} passed, {$this->failed} failed";
        }
    }

    function evaluate(string $expr): int
    {
        preg_match('/^(-?\\d+)([-+*])(-?\\d+)$/', $expr, $m);
        [, $a, $op, $b] = $m;
        return match ($op) {
            "+" => (int) $a + (int) $b,
            "-" => (int) $a - (int) $b,
            "*" => (int) $a * (int) $b,
        };
    }

    $checker = new Checker();
    while (($line = fgets(STDIN)) !== false) {
        [$name, $expr, $want] = explode(" ", trim($line));
        $checker->check($name, evaluate($expr), (int) $want);
    }
    echo $checker->summary(), "\\n";
    ''',
    ct('testing', 1),
    ('''
    **Theory.** Comparing with `===` means `20` and `"20"` are different, which is exactly what a test should notice; that is why the expected value is converted to `int` first. Printing both values with `var_export` on failure is what makes a test useful. Keeping the counters inside an object avoids global variables.

    **Practice.** The pattern `^(-?\\d+)([-+*])(-?\\d+)$` captures the first number with its optional minus, the operator and the second number, so `-3+1` is read correctly.
    ''', '''
    **Teori.** Membandingkan dengan `===` berarti `20` dan `"20"` berbeda, persis hal yang seharusnya disadari sebuah tes; itulah sebabnya nilai harapan diubah ke `int` lebih dulu. Mencetak kedua nilai dengan `var_export` saat gagal itulah yang membuat tes berguna. Menyimpan penghitung di dalam objek menghindari variabel global.

    **Praktik.** Pola `^(-?\\d+)([-+*])(-?\\d+)$` menangkap bilangan pertama beserta minus opsionalnya, operator, dan bilangan kedua, jadi `-3+1` terbaca dengan benar.
    ''')),
])

exam(L, 'idioms', [
  Q(('What should the first statement of a modern PHP file usually be?', 'Apa pernyataan pertama file PHP modern yang biasanya dipakai?'),
    [('`declare(strict_types=1);`', '`declare(strict_types=1);`'), ('`error_reporting(0);`', '`error_reporting(0);`'), ('`global $config;`', '`global $config;`')], 0,
    ('It turns type mismatches into errors.', 'Ia mengubah tipe yang tidak cocok menjadi error.')),
  Q(('How do you "change" a property of a readonly value object?', 'Bagaimana "mengubah" property dari value object readonly?'),
    [('Create a new object with the new value', 'Membuat objek baru dengan nilai baru'), ('Assign to it again', 'Memberinya nilai lagi'), ('Use unset first', 'Pakai unset dulu')], 0,
    ('A with-method makes this convenient.', 'Method with membuatnya praktis.')),
  Q(('Which naming fits a PHP class constant?', 'Penamaan mana yang cocok untuk konstanta class PHP?'),
    [('`MAX_ITEMS`', '`MAX_ITEMS`'), ('`maxItems`', '`maxItems`'), ('`$MaxItems`', '`$MaxItems`')], 0,
    ('Methods use camelCase.', 'Method memakai camelCase.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written in an old style (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `function summary(array $nums): string` with array functions and `sprintf`. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that are whole numbers, and print the summary.
    ''', '''
    Starter-nya berjalan tetapi ditulis dengan gaya lama (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `function summary(array $nums): string` dengan fungsi array dan `sprintf`. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang berupa bilangan bulat, lalu cetak ringkasannya.
    '''),
    '''
    <?php
    function summary(array $nums): string
    {
        @TODO@
        $sum = 0;
        $max = -999999999999;
        $evens = 0;
        for ($i = 0; $i < count($nums); $i++) {
            $sum = $sum + $nums[$i];
            if ($nums[$i] > $max) {
                $max = $nums[$i];
            }
            if ($nums[$i] % 2 == 0) {
                $evens = $evens + 1;
            }
        }
        $maxText = $max == -999999999999 ? "-" : $max;
        return "count=" . count($nums) . " sum=" . $sum . " max=" . $maxText . " evens=" . $evens;
    }

    $nums = [];
    while (($line = fgets(STDIN)) !== false) {
        $value = filter_var(trim($line), FILTER_VALIDATE_INT);
        if ($value !== false) {
            $nums[] = $value;
        }
    }
    echo summary($nums), "\\n";
    ''',
    '''
    <?php
    declare(strict_types=1);

    /** @param list<int> $nums */
    function summary(array $nums): string
    {
        return sprintf(
            "count=%d sum=%d max=%s evens=%d",
            count($nums),
            array_sum($nums),
            $nums === [] ? "-" : (string) max($nums),
            count(array_filter($nums, fn(int $n) => $n % 2 === 0)),
        );
    }

    $nums = [];
    while (($line = fgets(STDIN)) !== false) {
        $value = filter_var(trim($line), FILTER_VALIDATE_INT);
        if ($value !== false) {
            $nums[] = $value;
        }
    }
    echo summary($nums), "\\n";
    ''',
    ct('idioms', 0),
    ('''
    **Theory.** The sentinel `-999999999999` is a bug waiting to happen: a list that really contains that number would print `-`. Checking `$nums === []` states the real condition, and `array_sum`, `max` and `count(array_filter(…))` each name what the old loop did. One `sprintf` replaces a chain of `.` and shows the output format in one place.

    **Practice.** A trailing comma after the last argument is allowed, which keeps diffs small when arguments are added.
    ''', '''
    **Teori.** Penanda `-999999999999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. Memeriksa `$nums === []` menyatakan kondisi sebenarnya, dan `array_sum`, `max`, serta `count(array_filter(…))` masing-masing menamai apa yang dilakukan loop lama. Satu `sprintf` menggantikan rantai `.` dan menunjukkan format output di satu tempat.

    **Praktik.** Koma setelah argumen terakhir diperbolehkan, yang menjaga diff tetap kecil ketika argumen ditambahkan.
    ''')),
  T(('Orders with defaults', 'Pesanan dengan nilai bawaan'),
    ('''
    Define `final readonly class Order` with promoted constructor parameters and defaults: `string $item = "unknown"`, `int $qty = 1`, `bool $express = false`, `?string $note = null`, and a `__toString` returning `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present. Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); collect the valid ones into an array of named arguments and create the order with `new Order(...$args)`. Unknown keys and bad values are ignored.
    ''', '''
    Definisikan `final readonly class Order` dengan parameter constructor yang dipromosikan dan nilai bawaan: `string $item = "unknown"`, `int $qty = 1`, `bool $express = false`, `?string $note = null`, serta `__toString` yang mengembalikan `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan. Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); kumpulkan yang valid ke dalam array argumen bernama lalu buat pesanannya dengan `new Order(...$args)`. Key yang tidak dikenal dan nilai yang buruk diabaikan.
    '''),
    '''
    <?php
    final readonly class Order
    {
        @TODO@
    }

    while (($line = fgets(STDIN)) !== false) {
        $args = [];
    }
    ''',
    '''
    <?php
    declare(strict_types=1);

    final readonly class Order
    {
        public function __construct(
            public string $item = "unknown",
            public int $qty = 1,
            public bool $express = false,
            public ?string $note = null,
        ) {}

        public function __toString(): string
        {
            return "{$this->qty}x {$this->item}"
                . ($this->express ? " (express)" : "")
                . ($this->note === null ? "" : " - {$this->note}");
        }
    }

    while (($line = fgets(STDIN)) !== false) {
        $args = [];
        foreach (preg_split('/\\s+/', trim($line), flags: PREG_SPLIT_NO_EMPTY) as $pair) {
            [$key, $value] = array_pad(explode("=", $pair, 2), 2, null);
            $parsed = match ($key) {
                "item", "note" => $value,
                "qty" => filter_var($value, FILTER_VALIDATE_INT, FILTER_NULL_ON_FAILURE),
                "express" => filter_var($value, FILTER_VALIDATE_BOOLEAN, FILTER_NULL_ON_FAILURE),
                default => null,
            };
            if ($parsed !== null) {
                $args[$key] = $parsed;
            }
        }
        echo new Order(...$args), "\\n";
    }
    ''',
    ct('idioms', 1),
    ('''
    **Theory.** Spreading an array with string keys (`new Order(...$args)`) passes **named arguments**, so every key that is missing keeps its default from the constructor. `readonly class` makes the order immutable once built. `filter_var` with `FILTER_NULL_ON_FAILURE` returns `null` for a bad value, so one `!== null` check drops bad numbers and booleans alike.

    **Practice.** `__toString` keeps the display rule next to the data, so `echo new Order(...)` prints the line.
    ''', '''
    **Teori.** Menyebarkan array berkey string (`new Order(...$args)`) mengirim **argumen bernama**, jadi setiap key yang tidak ada mempertahankan nilai bawaannya dari constructor. `readonly class` membuat pesanan immutable setelah dibangun. `filter_var` dengan `FILTER_NULL_ON_FAILURE` mengembalikan `null` untuk nilai yang buruk, jadi satu pemeriksaan `!== null` membuang bilangan dan boolean yang buruk sekaligus.

    **Praktik.** `__toString` menaruh aturan tampilan di samping datanya, sehingga `echo new Order(...)` mencetak barisnya.
    ''')),
])
