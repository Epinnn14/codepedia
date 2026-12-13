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

```php starter
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        // tulis kodemu di sini
        return 0;
    }

    public function line(): string
    {
        // tulis kodemu di sini
        return $this->name;
    }
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        // tulis kodemu di sini
    }

    public function remove(string $name): void
    {
        // tulis kodemu di sini
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        // tulis kodemu di sini
        return [];
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    // tulis kodemu di sini
    return [];
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\n";
    }
}
echo 'students ', count($book->students), "\n";
```

```php solution
<?php
declare(strict_types=1);

final class GradeError extends RuntimeException {}

final class Student
{
    /** @var list<int> */
    public array $scores = [];

    public function __construct(public readonly string $name) {}

    /** Ten times the average, rounded half up: 85.5 is 855. */
    public function average10(): int
    {
        $n = count($this->scores);
        return intdiv(array_sum($this->scores) * 10 + intdiv($n, 2), $n);
    }

    public function line(): string
    {
        $a = $this->average10();
        return sprintf('%s avg %d.%d best %d n %d', $this->name, intdiv($a, 10), $a % 10, max($this->scores), count($this->scores));
    }
}

/** The value of a short run of digits, or null. */
function whole(string $text): ?int
{
    return strlen($text) <= 6 && ctype_digit($text) ? (int) $text : null;
}

final class Gradebook
{
    /** @var array<string, Student> */
    public array $students = [];

    public function add(string $name, string $text): void
    {
        $score = whole($text);
        if ($score === null || $score > 100) {
            throw new GradeError("bad score $text");
        }
        $this->students[$name] ??= new Student($name);
        $this->students[$name]->scores[] = $score;
    }

    public function remove(string $name): void
    {
        if (!isset($this->students[$name])) {
            throw new GradeError("no student $name");
        }
        unset($this->students[$name]);
    }

    /** @return list<Student> */
    public function ranking(): array
    {
        $all = array_values($this->students);
        usort($all, fn(Student $a, Student $b) => [$b->average10(), $a->name] <=> [$a->average10(), $b->name]);
        return $all;
    }
}

/** Carries out one command and returns the lines to print. */
function run(Gradebook $book, array $words): array
{
    [$command, $args] = [$words[0], array_slice($words, 1)];
    switch ($command) {
        case 'add':
            if (count($args) !== 2) {
                throw new GradeError('usage: add <name> <score>');
            }
            $book->add($args[0], $args[1]);
            return [];
        case 'remove':
            if (count($args) !== 1) {
                throw new GradeError('usage: remove <name>');
            }
            $book->remove($args[0]);
            return ["removed {$args[0]}"];
        case 'top':
            if (count($args) !== 1) {
                throw new GradeError('usage: top <k>');
            }
            $k = whole($args[0]);
            if ($k === null || $k < 1) {
                throw new GradeError("bad number {$args[0]}");
            }
            $names = array_map(fn(Student $s) => $s->name, array_slice($book->ranking(), 0, $k));
            return $names === [] ? ['(no students)'] : ['top: ' . implode(', ', $names)];
        case 'report':
            $lines = array_map(fn(Student $s) => $s->line(), $book->ranking());
            return $lines === [] ? ['(no students)'] : $lines;
        default:
            throw new GradeError("unknown command $command");
    }
}

$book = new Gradebook();
while (($raw = fgets(STDIN)) !== false) {
    $words = preg_split('/\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if ($words === []) {
        continue;
    }
    try {
        foreach (run($book, $words) as $line) {
            echo $line, "\n";
        }
    } catch (GradeError $e) {
        echo 'error: ', $e->getMessage(), "\n";
    }
}
echo 'students ', count($book->students), "\n";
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
