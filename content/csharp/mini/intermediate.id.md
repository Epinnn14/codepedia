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

```csharp starter
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10()
    {
        // tulis kodemu di sini
        return 0;
    }

    public string Line()
    {
        // tulis kodemu di sini
        return Name;
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    public void Add(string name, string text)
    {
        // tulis kodemu di sini
    }

    public void Remove(string name)
    {
        // tulis kodemu di sini
    }

    public List<Student> Ranking()
    {
        // tulis kodemu di sini
        return new();
    }
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        // tulis kodemu di sini
        return new();
    }
}
```

```csharp solution
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10() => (Scores.Sum() * 10 + Scores.Count / 2) / Scores.Count;

    public string Line()
    {
        int a = Average10();
        return $"{Name} avg {a / 10}.{a % 10} best {Scores.Max()} n {Scores.Count}";
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    // the value of a short run of digits, or -1
    public static int Whole(string text) =>
        text.Length is > 0 and <= 6 && text.All(char.IsAsciiDigit) ? int.Parse(text) : -1;

    public void Add(string name, string text)
    {
        int score = Whole(text);
        if (score is < 0 or > 100)
            throw new GradeException($"bad score {text}");
        if (!_students.TryGetValue(name, out var student))
            _students[name] = student = new Student(name);
        student.Scores.Add(score);
    }

    public void Remove(string name)
    {
        if (!_students.Remove(name))
            throw new GradeException($"no student {name}");
    }

    public List<Student> Ranking() =>
        _students.Values.OrderByDescending(s => s.Average10()).ThenBy(s => s.Name, StringComparer.Ordinal).ToList();
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        string command = words[0];
        int args = words.Length - 1;
        switch (command)
        {
            case "add":
                if (args != 2)
                    throw new GradeException("usage: add <name> <score>");
                book.Add(words[1], words[2]);
                return [];
            case "remove":
                if (args != 1)
                    throw new GradeException("usage: remove <name>");
                book.Remove(words[1]);
                return [$"removed {words[1]}"];
            case "top":
            {
                if (args != 1)
                    throw new GradeException("usage: top <k>");
                int k = Gradebook.Whole(words[1]);
                if (k < 1)
                    throw new GradeException($"bad number {words[1]}");
                var names = book.Ranking().Take(k).Select(s => s.Name).ToList();
                return names.Count == 0 ? ["(no students)"] : [$"top: {string.Join(", ", names)}"];
            }
            case "report":
            {
                var lines = book.Ranking().Select(s => s.Line()).ToList();
                return lines.Count == 0 ? ["(no students)"] : lines;
            }
            default:
                throw new GradeException($"unknown command {command}");
        }
    }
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
