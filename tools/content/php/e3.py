import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'php'

exam(L, 'collections', [
  Q(('What does `$a[5]` give on a 2-element list?', 'Apa hasil `$a[5]` pada list berisi 2 elemen?'),
    [('A warning and null', 'Warning dan null'), ('An exception', 'Exception'), ('0', '0')], 0,
    ('$a[5] ?? default avoids the warning.', '$a[5] ?? default menghindari warning-nya.')),
  Q(('Which call removes elements in place and can insert others?', 'Panggilan mana yang menghapus elemen di tempat dan bisa menyisipkan elemen lain?'),
    [('array_splice', 'array_splice'), ('array_slice', 'array_slice'), ('array_filter', 'array_filter')], 0,
    ('array_slice returns a copy of a part.', 'array_slice mengembalikan salinan sebagian.')),
  Q(('What does `usort($a, fn($x, $y) => $y <=> $x)` do?', 'Apa yang dilakukan `usort($a, fn($x, $y) => $y <=> $x)`?'),
    [('Sorts $a from high to low', 'Mengurutkan $a dari tinggi ke rendah'), ('Sorts from low to high', 'Mengurutkan dari rendah ke tinggi'), ('Returns a sorted copy', 'Mengembalikan salinan terurut')], 0,
    ('Swapping the operands reverses the order.', 'Menukar operand membalik urutannya.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).
    '''),
    '''
    <?php
    $players = [];
    while (($line = fgets(STDIN)) !== false) {
        [$name, $score] = explode(" ", trim($line));
        $players[] = [$name, (int) $score];
    }
    @TODO@
    ''',
    '''
    <?php
    $players = [];
    while (($line = fgets(STDIN)) !== false) {
        [$name, $score] = explode(" ", trim($line));
        $players[] = [$name, (int) $score];
    }
    usort($players, fn($a, $b) => [$b[1], $a[0]] <=> [$a[1], $b[0]]);
    $rank = 0;
    foreach ($players as $i => [$name, $score]) {
        if ($i === 0 || $score !== $players[$i - 1][1]) {
            $rank = $i + 1;
        }
        echo "$rank. $name $score\\n";
    }
    ''',
    ct('collections', 0),
    ('''
    **Theory.** Arrays compared with `<=>` are compared element by element, so `[$b[1], $a[0]] <=> [$a[1], $b[0]]` sorts by score (reversed, because `$b` comes first) and then by name. A rank changes only when the score changes, and then it jumps to the position `$i + 1`, which skips the shared places. `usort` renumbers the keys, so `$i` is the position.

    **Practice.** `foreach ($players as $i => [$name, $score])` unpacks each pair right in the loop header.
    ''', '''
    **Teori.** Array yang dibandingkan dengan `<=>` dibandingkan elemen demi elemen, jadi `[$b[1], $a[0]] <=> [$a[1], $b[0]]` mengurutkan berdasarkan skor (terbalik, karena `$b` didahulukan) lalu berdasarkan nama. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `$i + 1`, yang melewati tempat yang dipakai bersama. `usort` menomori ulang key-nya, jadi `$i` adalah posisinya.

    **Praktik.** `foreach ($players as $i => [$name, $score])` membongkar setiap pasangan langsung di kepala loop.
    ''')),
  T(('Rotate and window', 'Rotasi dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.
    '''),
    '''
    <?php
    $nums = array_map('intval', explode(" ", trim(readline())));
    $k = (int) readline();
    @TODO@
    ''',
    '''
    <?php
    $nums = array_map('intval', explode(" ", trim(readline())));
    $k = (int) readline();
    $n = count($nums);
    $shift = $k % $n;
    $rotated = array_merge(array_slice($nums, $shift), array_slice($nums, 0, $shift));
    echo implode(" ", $rotated), "\\n";
    if ($n < 3) {
        echo "too short\\n";
    } else {
        $window = $nums[0] + $nums[1] + $nums[2];
        $best = $window;
        for ($i = 3; $i < $n; $i++) {
            $window += $nums[$i] - $nums[$i - 3];
            $best = max($best, $window);
        }
        echo "$best\\n";
    }
    ''',
    ct('collections', 1),
    ('''
    **Theory.** `$k % $n` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. `array_slice` returns copies, so `array_merge` of the tail and the head builds the rotated list and leaves `$nums` unchanged. The sliding window adds the new number and removes the one that left, so each step is O(1).

    **Practice.** Starting `$best` from the first window, not from 0, handles lists of only negative numbers.
    ''', '''
    **Teori.** `$k % $n` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. `array_slice` mengembalikan salinan, jadi `array_merge` dari ekor dan kepala membangun list yang dirotasi tanpa mengubah `$nums`. Jendela geser menambahkan bilangan baru dan membuang yang keluar, jadi setiap langkah O(1).

    **Praktik.** Memulai `$best` dari jendela pertama, bukan dari 0, menangani list yang isinya bilangan negatif semua.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `isset($m["k"])` return for a missing key?', 'Apa yang dikembalikan `isset($m["k"])` untuk key yang tidak ada?'),
    [('false, without a warning', 'false, tanpa warning'), ('A warning', 'Warning'), ('null', 'null')], 0,
    ('It is also false when the value is null.', 'Ia juga false ketika nilainya null.')),
  Q(('What happens to the key `"5"` in `["5" => "x"]`?', 'Apa yang terjadi pada key `"5"` di `["5" => "x"]`?'),
    [('It becomes the int 5', 'Ia menjadi int 5'), ('It stays a string', 'Ia tetap string'), ('It is an error', 'Itu error')], 0,
    ('Canonical numeric strings become ints.', 'String numerik kanonik menjadi int.')),
  Q(('What does `ksort($m)` do?', 'Apa yang dilakukan `ksort($m)`?'),
    [('Sorts by key, keeping each key with its value', 'Mengurutkan berdasarkan key, menjaga setiap key bersama nilainya'), ('Sorts values and drops keys', 'Mengurutkan nilai dan membuang key'), ('Returns a sorted copy', 'Mengembalikan salinan terurut')], 0,
    ('asort sorts by value.', 'asort mengurutkan berdasarkan nilai.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.
    '''),
    '''
    <?php
    $text = stream_get_contents(STDIN);
    $counts = [];
    @TODO@
    ''',
    '''
    <?php
    $text = stream_get_contents(STDIN);
    $counts = [];
    preg_match_all('/[a-z]+/', strtolower($text), $matches);
    foreach ($matches[0] as $word) {
        $counts[$word] = ($counts[$word] ?? 0) + 1;
    }
    uksort($counts, fn($a, $b) => [$counts[$b], $a] <=> [$counts[$a], $b]);
    foreach (array_slice($counts, 0, 3, true) as $word => $n) {
        echo "$word $n\\n";
    }
    ''',
    ct('maps-sets', 0),
    ('''
    **Theory.** `preg_match_all('/[a-z]+/', …)` finds every run of letters in the lower-cased text, so `dog's` gives `dog` and `s`. `($counts[$word] ?? 0) + 1` counts without a missing-key warning. `uksort` sorts the keys with a callback that can look up the counts, ordering by count (reversed) and then by word, and keeps each key with its count.

    **Practice.** `array_slice(…, 0, 3, true)` keeps the string keys while taking the first three.
    ''', '''
    **Teori.** `preg_match_all('/[a-z]+/', …)` menemukan setiap deretan huruf di teks yang sudah dikecilkan, jadi `dog's` memberi `dog` dan `s`. `($counts[$word] ?? 0) + 1` menghitung tanpa warning key yang tidak ada. `uksort` mengurutkan key dengan callback yang bisa melihat hitungannya, berdasarkan jumlah (terbalik) lalu berdasarkan kata, dan menjaga setiap key bersama hitungannya.

    **Praktik.** `array_slice(…, 0, 3, true)` mempertahankan key string sambil mengambil tiga yang pertama.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use arrays keyed by name as sets.
    ''', '''
    Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai array yang key-nya nama sebagai himpunan.
    '''),
    '''
    <?php
    function readSet(): array
    {
        $names = preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
        return array_fill_keys($names, true);
    }

    $a = readSet();
    $b = readSet();
    @TODO@
    ''',
    '''
    <?php
    function readSet(): array
    {
        $names = preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
        return array_fill_keys($names, true);
    }

    function show(array $set): string
    {
        $names = array_map('strval', array_keys($set));
        sort($names);
        return $names === [] ? "-" : implode(", ", $names);
    }

    $a = readSet();
    $b = readSet();
    echo "both: ", show(array_intersect_key($a, $b)), "\\n";
    echo "only A: ", show(array_diff_key($a, $b)), "\\n";
    echo "only B: ", show(array_diff_key($b, $a)), "\\n";
    ''',
    ct('maps-sets', 1),
    ('''
    **Theory.** `array_fill_keys($names, true)` turns a list into a set: keys are unique, so repeated names collapse. `array_intersect_key` keeps keys present in both arrays and `array_diff_key` keeps keys missing from the second, so set operations work directly on the keys. `(string) fgets(STDIN)` turns a missing line (`false`) into an empty string.

    **Practice.** One `show` helper handles sorting, joining and the `-` case for all three lines.
    ''', '''
    **Teori.** `array_fill_keys($names, true)` mengubah list menjadi himpunan: key bersifat unik, jadi nama yang berulang menyatu. `array_intersect_key` menyimpan key yang ada di kedua array dan `array_diff_key` menyimpan key yang tidak ada di array kedua, jadi operasi himpunan bekerja langsung pada key. `(string) fgets(STDIN)` mengubah baris yang tidak ada (`false`) menjadi string kosong.

    **Praktik.** Satu fungsi bantu `show` menangani pengurutan, penggabungan, dan kasus `-` untuk ketiga baris.
    ''')),
])

exam(L, 'oop', [
  Q(('Where can a `private` property be read?', 'Di mana property `private` bisa dibaca?'),
    [('Only inside its own class', 'Hanya di dalam class-nya sendiri'), ('In subclasses too', 'Juga di subclass'), ('Everywhere', 'Di mana saja')], 0,
    ('protected also allows subclasses.', 'protected juga mengizinkan subclass.')),
  Q(('What does `$a == $b` compare for two objects?', 'Apa yang dibandingkan `$a == $b` untuk dua objek?'),
    [('Their class and property values', 'Class dan nilai property-nya'), ('Whether they are the same instance', 'Apakah keduanya instance yang sama'), ('Nothing', 'Tidak ada')], 0,
    ('=== checks for the same instance.', '=== memeriksa instance yang sama.')),
  Q(('What does `self::$count` refer to?', 'Apa yang dirujuk `self::$count`?'),
    [('A static property of the current class', 'Property static milik class saat ini'), ('A property of $this', 'Property milik $this'), ('A global variable', 'Variabel global')], 0,
    ('Static members belong to the class.', 'Member static milik class.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Write `class Account` with a readonly public `owner` set by the constructor, a private `balance` starting at 0, `deposit(int $amount): void`, `withdraw(int $amount): bool` (returns false and changes nothing when funds are short) and `balance(): int`. The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Tulis `class Account` dengan property publik readonly `owner` yang diatur constructor, `balance` privat yang dimulai dari 0, `deposit(int $amount): void`, `withdraw(int $amount): bool` (mengembalikan false dan tidak mengubah apa pun jika dana kurang), dan `balance(): int`. Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    '''
    <?php
    class Account
    {
        @TODO@
        public function __construct(public readonly string $owner)
        {
        }
    }

    $account = new Account(readline());
    while (($line = fgets(STDIN)) !== false) {
        [$command, $amount] = explode(" ", trim($line));
    }
    ''',
    '''
    <?php
    class Account
    {
        private int $balance = 0;

        public function __construct(public readonly string $owner)
        {
        }

        public function deposit(int $amount): void
        {
            $this->balance += $amount;
        }

        public function withdraw(int $amount): bool
        {
            if ($amount > $this->balance) {
                return false;
            }
            $this->balance -= $amount;
            return true;
        }

        public function balance(): int
        {
            return $this->balance;
        }
    }

    $account = new Account(readline());
    while (($line = fgets(STDIN)) !== false) {
        [$command, $amount] = explode(" ", trim($line));
        $ok = true;
        if ($command === "deposit") {
            $account->deposit((int) $amount);
        } else {
            $ok = $account->withdraw((int) $amount);
        }
        echo $ok ? "ok {$account->balance()}" : "error: insufficient funds ({$account->balance()})", "\\n";
    }
    echo "{$account->owner}: {$account->balance()}\\n";
    ''',
    ct('oop', 0),
    ('''
    **Theory.** `private int $balance` can only be changed by the class's own methods, so the only way to lower it is `withdraw`, which refuses to go below zero: no caller can break that rule. `public readonly string $owner` can be read by anyone but set only once, by constructor promotion.

    **Practice.** Returning `bool` from `withdraw` lets the caller decide what to print; the class does not echo anything itself.
    ''', '''
    **Teori.** `private int $balance` hanya bisa diubah oleh method class itu sendiri, jadi satu-satunya cara menurunkannya adalah `withdraw`, yang menolak turun di bawah nol: tidak ada pemanggil yang bisa melanggar aturan itu. `public readonly string $owner` bisa dibaca siapa pun tetapi hanya diatur sekali, lewat constructor promotion.

    **Praktik.** Mengembalikan `bool` dari `withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak meng-echo apa pun sendiri.
    ''')),
  T(('Money type', 'Tipe uang'),
    ('''
    Write `final class Money` holding rupiah in a readonly `int $amount`, with `plus(Money $o): Money`, `times(int $n): Money`, `compare(Money $o): int` (using `<=>`) and `__toString()` returning `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.
    ''', '''
    Tulis `final class Money` yang menyimpan rupiah dalam `int $amount` readonly, dengan `plus(Money $o): Money`, `times(int $n): Money`, `compare(Money $o): int` (memakai `<=>`), dan `__toString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.
    '''),
    '''
    <?php
    final class Money
    {
        public function __construct(public readonly int $amount)
        {
        }
        @TODO@
    }

    $lines = [];
    while (($line = fgets(STDIN)) !== false) {
        [$price, $qty] = array_map('intval', explode(" ", trim($line)));
    }
    ''',
    '''
    <?php
    final class Money
    {
        public function __construct(public readonly int $amount)
        {
        }

        public function plus(Money $o): Money
        {
            return new Money($this->amount + $o->amount);
        }

        public function times(int $n): Money
        {
            return new Money($this->amount * $n);
        }

        public function compare(Money $o): int
        {
            return $this->amount <=> $o->amount;
        }

        public function __toString(): string
        {
            return "Rp" . number_format($this->amount, 0, ",", ".");
        }
    }

    $lines = [];
    while (($line = fgets(STDIN)) !== false) {
        [$price, $qty] = array_map('intval', explode(" ", trim($line)));
        $unit = new Money($price);
        $total = $unit->times($qty);
        $lines[] = $total;
        echo "$qty x $unit = $total\\n";
    }
    $sum = array_reduce($lines, fn(Money $carry, Money $m) => $carry->plus($m), new Money(0));
    $max = array_reduce($lines, fn(?Money $best, Money $m) => $best === null || $m->compare($best) > 0 ? $m : $best);
    echo "total $sum\\n";
    echo "max $max\\n";
    ''',
    ct('oop', 1),
    ('''
    **Theory.** `Money` is immutable: `plus` and `times` return new objects, so a value can be shared safely. `__toString` is what string interpolation calls, which is why `"$qty x $unit = $total"` prints formatted money. `number_format($amount, 0, ",", ".")` sets no decimals, `,` as the decimal point and `.` between thousands.

    **Practice.** `array_reduce` with `plus` sums the lines, and a second reduce with `compare` finds the largest without sorting.
    ''', '''
    **Teori.** `Money` bersifat immutable: `plus` dan `times` mengembalikan objek baru, sehingga nilainya aman dibagikan. `__toString` itulah yang dipanggil interpolasi string, sebabnya `"$qty x $unit = $total"` mencetak uang yang sudah diformat. `number_format($amount, 0, ",", ".")` mengatur tanpa desimal, `,` sebagai titik desimal, dan `.` di antara ribuan.

    **Praktik.** `array_reduce` dengan `plus` menjumlahkan baris-barisnya, dan reduce kedua dengan `compare` menemukan yang terbesar tanpa mengurutkan.
    ''')),
])

exam(L, 'interfaces', [
  Q(('What must a class do when it `implements` an interface?', 'Apa yang harus dilakukan class ketika meng-`implements` interface?'),
    [('Define every method the interface declares', 'Mendefinisikan setiap method yang dideklarasikan interface'), ('Nothing', 'Tidak ada'), ('Extend another class', 'Mewarisi class lain')], 0,
    ('A missing method is a fatal error.', 'Method yang hilang adalah fatal error.')),
  Q(('What is a trait for?', 'Untuk apa trait?'),
    [('Sharing methods between classes that do not share a parent', 'Berbagi method antar class yang tidak punya induk yang sama'), ('Declaring types', 'Mendeklarasikan tipe'), ('Creating objects', 'Membuat objek')], 0,
    ('use TraitName; copies it into the class.', 'use NamaTrait; menyalinnya ke dalam class.')),
  Q(('How does PHP compare the strings "Ada" and "ada" with `<=>`?', 'Bagaimana PHP membandingkan string "Ada" dan "ada" dengan `<=>`?'),
    [('By byte value, so "ada" is larger', 'Berdasarkan nilai byte, jadi "ada" lebih besar'), ('Case-insensitively, so they are equal', 'Tanpa membedakan huruf, jadi keduanya sama'), ('By length', 'Berdasarkan panjang')], 0,
    ('Lower-case letters have larger codes.', 'Huruf kecil punya kode yang lebih besar.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Write `interface Priced` with `price(): int` and `label(): string`, and a trait `PricedLine` with `line(): string` returning `<label>: <price>`. Implement them in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in an array, print each `line()`, then `total <sum>`.
    ''', '''
    Tulis `interface Priced` dengan `price(): int` dan `label(): string`, serta trait `PricedLine` dengan `line(): string` yang mengembalikan `<label>: <harga>`. Implementasikan di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di array, cetak setiap `line()`, lalu `total <jumlah>`.
    '''),
    '''
    <?php
    interface Priced
    {
        @TODO@
    }

    $items = [];
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line));
    }
    ''',
    '''
    <?php
    interface Priced
    {
        public function price(): int;
        public function label(): string;
    }

    trait PricedLine
    {
        public function line(): string
        {
            return $this->label() . ": " . $this->price();
        }
    }

    final class Food implements Priced
    {
        use PricedLine;

        public function __construct(private string $name, private int $cost) {}
        public function price(): int { return $this->cost; }
        public function label(): string { return $this->name; }
    }

    final class Ticket implements Priced
    {
        use PricedLine;

        public function __construct(private string $event, private int $seats, private int $each) {}
        public function price(): int { return $this->seats * $this->each; }
        public function label(): string { return "{$this->event} x{$this->seats}"; }
    }

    $items = [];
    while (($line = fgets(STDIN)) !== false) {
        $p = explode(" ", trim($line));
        $items[] = $p[0] === "food"
            ? new Food($p[1], (int) $p[2])
            : new Ticket($p[1], (int) $p[2], (int) $p[3]);
    }
    foreach ($items as $item) {
        echo $item->line(), "\\n";
    }
    echo "total ", array_sum(array_map(fn(Priced $i) => $i->price(), $items)), "\\n";
    ''',
    ct('interfaces', 0),
    ('''
    **Theory.** The interface says what every item can do; `Food` and `Ticket` decide how. The trait supplies `line()` once, written only in terms of `label()` and `price()`, so both classes get the same formatting without a common parent class. Code that takes `Priced` works for any new kind of item.

    **Practice.** The total maps every item to its price through the interface, so it never checks which class an item is.
    ''', '''
    **Teori.** Interface menyatakan apa yang bisa dilakukan setiap barang; `Food` dan `Ticket` yang menentukan caranya. Trait menyediakan `line()` sekali, yang hanya ditulis dengan `label()` dan `price()`, sehingga kedua class mendapat format yang sama tanpa class induk bersama. Kode yang menerima `Priced` bekerja untuk jenis barang baru apa pun.

    **Praktik.** Total memetakan setiap barang ke harganya lewat interface, sehingga tidak pernah memeriksa class apa sebuah barang.
    ''')),
  T(('Largest of any type', 'Terbesar dari tipe apa pun'),
    ('''
    Write `function largest(array $items): mixed` returning the largest element compared with `<=>` (the first one on ties), or `null` for an empty array. The input has three lines: integers, then decimals, then words (any may be empty). Convert the first line with `intval` and the second with `floatval`, keep the words as strings, and print `largest: <value>` or `largest: none` for each line.
    ''', '''
    Tulis `function largest(array $items): mixed` yang mengembalikan elemen terbesar yang dibandingkan dengan `<=>` (yang pertama jika seri), atau `null` untuk array kosong. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal, lalu kata (setiap baris boleh kosong). Ubah baris pertama dengan `intval` dan baris kedua dengan `floatval`, biarkan kata tetap string, lalu cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.
    '''),
    '''
    <?php
    /**
     * @template T
     * @param list<T> $items
     * @return T|null
     */
    function largest(array $items): mixed
    {
        @TODO@
        return null;
    }

    function words(): array
    {
        return preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    }
    ''',
    '''
    <?php
    /**
     * @template T
     * @param list<T> $items
     * @return T|null
     */
    function largest(array $items): mixed
    {
        $best = null;
        foreach ($items as $item) {
            if ($best === null || ($item <=> $best) > 0) {
                $best = $item;
            }
        }
        return $best;
    }

    function words(): array
    {
        return preg_split('/\\s+/', trim((string) fgets(STDIN)), flags: PREG_SPLIT_NO_EMPTY);
    }

    $lines = [array_map('intval', words()), array_map('floatval', words()), words()];
    foreach ($lines as $items) {
        $best = largest($items);
        echo "largest: ", $best ?? "none", "\\n";
    }
    ''',
    ct('interfaces', 1),
    ('''
    **Theory.** PHP has no generics, so `largest` takes `mixed` and relies on `<=>`, which works for ints, floats and strings: two non-numeric strings are compared byte by byte, so `ada` is larger than `Ada`. The `@template T` doc comment tells PHPStan or Psalm that the result has the type of the elements. Using `> 0` keeps the first element on ties.

    **Practice.** `$best ?? "none"` prints the fallback only for `null`, so a real `0` or `0.0` would still be printed.
    ''', '''
    **Teori.** PHP tidak punya generik, jadi `largest` menerima `mixed` dan mengandalkan `<=>`, yang bekerja untuk int, float, dan string: dua string non-numerik dibandingkan byte demi byte, jadi `ada` lebih besar daripada `Ada`. Komentar dokumentasi `@template T` memberi tahu PHPStan atau Psalm bahwa hasilnya bertipe sama dengan elemennya. Memakai `> 0` mempertahankan elemen pertama jika seri.

    **Praktik.** `$best ?? "none"` mencetak nilai cadangan hanya untuk `null`, jadi `0` atau `0.0` yang sungguhan tetap tercetak.
    ''')),
])
