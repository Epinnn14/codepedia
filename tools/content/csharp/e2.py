import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'csharp'

exam(L, 'input-output', [
  Q(('What does `Console.ReadLine()` return when the input has ended?', 'Apa yang dikembalikan `Console.ReadLine()` ketika input sudah habis?'),
    [('null', 'null'), ('An empty string', 'String kosong'), ('It throws', 'Ia melempar exception')], 0,
    ('An empty line returns "".', 'Baris kosong mengembalikan "".')),
  Q(('What does `{x,-8}` do in an interpolated string?', 'Apa yang dilakukan `{x,-8}` di string interpolasi?'),
    [('Left-aligns x in 8 columns', 'Meratakan x ke kiri dalam 8 kolom'), ('Right-aligns x in 8 columns', 'Meratakan x ke kanan dalam 8 kolom'), ('Subtracts 8', 'Mengurangi 8')], 0,
    ('A positive width right-aligns.', 'Lebar positif meratakan ke kanan.')),
  Q(('Does `int.TryParse(" 5", out int n)` succeed?', 'Apakah `int.TryParse(" 5", out int n)` berhasil?'),
    [('Yes, surrounding spaces and a sign are allowed', 'Ya, spasi di sekitarnya dan tanda boleh ada'), ('No', 'Tidak'), ('It throws', 'Ia melempar exception')], 0,
    ('Check the text yourself for a stricter rule.', 'Periksa teksnya sendiri untuk aturan yang lebih ketat.')),
], [
  T(('Receipt table', 'Tabel struk'),
    ('''
    Each input line is `name qty price`. Print one row per item: the name left-aligned in 8 columns, the quantity right-aligned in 3, a space, and the line total (qty × price) right-aligned in 8. Finish with a line of 20 `-` and `TOTAL` left-aligned in 12 followed by the grand total right-aligned in 8.
    ''', '''
    Setiap baris input berisi `nama jumlah harga`. Cetak satu baris per barang: nama rata kiri dalam 8 kolom, jumlah rata kanan dalam 3 kolom, satu spasi, dan total baris (jumlah × harga) rata kanan dalam 8 kolom. Akhiri dengan baris berisi 20 `-` dan `TOTAL` rata kiri dalam 12 kolom diikuti total keseluruhan rata kanan dalam 8 kolom.
    '''),
    '''
    long grand = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        @TODO@
    }
    Console.WriteLine(new string('-', 20));
    ''',
    '''
    long grand = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        string name = p[0];
        int qty = int.Parse(p[1]);
        long total = qty * long.Parse(p[2]);
        grand += total;
        Console.WriteLine($"{name,-8}{qty,3} {total,8}");
    }
    Console.WriteLine(new string('-', 20));
    Console.WriteLine($"{"TOTAL",-12}{grand,8}");
    ''',
    ct('input-output', 0),
    ('''
    **Theory.** In `{value,width}` a positive width pads on the left (right-aligned) and a negative width pads on the right (left-aligned). Widths are minimums: a longer value is printed in full.

    **Practice.** Keeping a running `grand` total while printing each row avoids a second pass over the input.
    ''', '''
    **Teori.** Pada `{nilai,lebar}`, lebar positif menambah spasi di kiri (rata kanan) dan lebar negatif menambah spasi di kanan (rata kiri). Lebar adalah nilai minimum: nilai yang lebih panjang dicetak utuh.

    **Praktik.** Menyimpan total berjalan `grand` sambil mencetak setiap baris menghindari pembacaan input kedua kalinya.
    ''')),
  T(('Line checker', 'Pemeriksa baris'),
    ('''
    Each line should hold one whole number. For every line print `<n>: ok <value>`, `<n>: empty` for a blank line, or `<n>: bad "<text>"` when it is not a clean integer (only digits, with an optional leading `-`; no spaces, no `+`). Then print `sum <s>` of the valid numbers.
    ''', '''
    Setiap baris seharusnya berisi satu bilangan bulat. Untuk setiap baris cetak `<n>: ok <nilai>`, `<n>: empty` untuk baris kosong, atau `<n>: bad "<teks>"` jika bukan bilangan bulat yang bersih (hanya angka, boleh diawali `-`; tanpa spasi, tanpa `+`). Lalu cetak `sum <s>` dari bilangan yang valid.
    '''),
    '''
    static bool IsCleanInt(string s, out int value)
    {
        @TODO@
        value = 0;
        return false;
    }

    int n = 0;
    long sum = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        n++;
    }
    Console.WriteLine($"sum {sum}");
    ''',
    '''
    static bool IsCleanInt(string s, out int value)
    {
        value = 0;
        string digits = s.StartsWith('-') ? s[1..] : s;
        if (digits.Length == 0 || !digits.All(char.IsDigit))
            return false;
        return int.TryParse(s, out value);
    }

    int n = 0;
    long sum = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        n++;
        if (line.Length == 0)
        {
            Console.WriteLine($"{n}: empty");
        }
        else if (IsCleanInt(line, out int value))
        {
            sum += value;
            Console.WriteLine($"{n}: ok {value}");
        }
        else
        {
            Console.WriteLine($"{n}: bad \\"{line}\\"");
        }
    }
    Console.WriteLine($"sum {sum}");
    ''',
    ct('input-output', 1),
    ('''
    **Theory.** `int.TryParse` returns `false` instead of throwing, but it is lenient: it accepts `" 5"` and `"+7"`. When the rule is stricter, check the characters first (`All(char.IsDigit)`), then let `TryParse` handle the range. An `out` parameter lets one method return both a success flag and a value.

    **Practice.** Inside an interpolated string, `\\"` writes a literal quote.
    ''', '''
    **Teori.** `int.TryParse` mengembalikan `false` alih-alih melempar exception, tetapi ia longgar: ia menerima `" 5"` dan `"+7"`. Ketika aturannya lebih ketat, periksa karakternya dulu (`All(char.IsDigit)`), lalu biarkan `TryParse` menangani batas nilainya. Parameter `out` membuat satu method bisa mengembalikan tanda berhasil sekaligus nilainya.

    **Praktik.** Di dalam string interpolasi, `\\"` menulis tanda kutip apa adanya.
    ''')),
])

exam(L, 'conditionals', [
  Q(('What does a `switch` expression do when no arm matches and there is no `_` arm?', 'Apa yang dilakukan switch expression ketika tidak ada cabang yang cocok dan tidak ada cabang `_`?'),
    [('Throws SwitchExpressionException', 'Melempar SwitchExpressionException'), ('Returns null', 'Mengembalikan null'), ('Returns 0', 'Mengembalikan 0')], 0,
    ('The compiler also warns about it.', 'Compiler juga memberi warning soal itu.')),
  Q(('Can a C# `switch` statement fall through from one case to the next?', 'Bisakah pernyataan `switch` di C# jatuh dari satu case ke case berikutnya?'),
    [('No, each non-empty case must end with break, return or goto', 'Tidak, setiap case yang tidak kosong harus diakhiri break, return, atau goto'), ('Yes, like C', 'Ya, seperti C'), ('Only for strings', 'Hanya untuk string')], 0,
    ('Empty cases can be stacked.', 'Case kosong boleh ditumpuk.')),
  Q(('What does `score is >= 85 and <= 100` test?', 'Apa yang diuji `score is >= 85 and <= 100`?'),
    [('That score is in the range 85 to 100', 'Bahwa score berada di rentang 85 sampai 100'), ('That score equals 85', 'Bahwa score sama dengan 85'), ('It does not compile', 'Tidak bisa dikompilasi')], 0,
    ('Relational patterns combine with and/or/not.', 'Pola relasional bisa digabung dengan and/or/not.')),
], [
  T(('Grade letters', 'Huruf nilai'),
    ('''
    Each line has a score. Print `<line> <letter>` where 85 to 100 is `A`, 70 to 84 `B`, 55 to 69 `C`, 0 to 54 `D`. A score outside 0 to 100 or a line that is not a whole number prints `<line> invalid`. Use a `switch` expression with relational patterns.
    ''', '''
    Setiap baris berisi sebuah nilai. Cetak `<baris> <huruf>` dengan 85 sampai 100 adalah `A`, 70 sampai 84 `B`, 55 sampai 69 `C`, 0 sampai 54 `D`. Nilai di luar 0 sampai 100 atau baris yang bukan bilangan bulat mencetak `<baris> invalid`. Pakai switch expression dengan pola relasional.
    '''),
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        @TODO@
    }
    ''',
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string grade = int.TryParse(line, out int score)
            ? score switch
            {
                > 100 or < 0 => "invalid",
                >= 85 => "A",
                >= 70 => "B",
                >= 55 => "C",
                _ => "D",
            }
            : "invalid";
        Console.WriteLine($"{line} {grade}");
    }
    ''',
    ct('conditionals', 0),
    ('''
    **Theory.** Arms of a `switch` expression are tried from top to bottom, so after `> 100 or < 0` is ruled out, `>= 85` only needs the lower bound. The `_` arm catches everything left. Testing for invalid values first keeps the other arms simple.

    **Practice.** `int.TryParse(line, out int score)` declares `score` inside the condition, and it is only used on the branch where parsing succeeded.
    ''', '''
    **Teori.** Cabang switch expression dicoba dari atas ke bawah, jadi setelah `> 100 or < 0` disingkirkan, `>= 85` hanya butuh batas bawah. Cabang `_` menangkap semua sisanya. Menguji nilai yang tidak valid lebih dulu membuat cabang lain tetap sederhana.

    **Praktik.** `int.TryParse(line, out int score)` mendeklarasikan `score` di dalam kondisi, dan ia hanya dipakai di cabang tempat parsing berhasil.
    ''')),
  T(('Calculator commands', 'Perintah kalkulator'),
    ('''
    Each line is `a op b` with integers and an operator character `+ - * / %`, separated by spaces. Use a `switch` on the operator to print the result. Division or remainder by zero prints `error: division by zero`; any other operator prints `error: unknown operator <op>`.
    ''', '''
    Setiap baris berisi `a op b` dengan bilangan bulat dan karakter operator `+ - * / %`, dipisah spasi. Pakai `switch` pada operator untuk mencetak hasilnya. Pembagian atau sisa bagi dengan nol mencetak `error: division by zero`; operator lain mencetak `error: unknown operator <op>`.
    '''),
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        long a = long.Parse(p[0]);
        char op = p[1][0];
        long b = long.Parse(p[2]);
        @TODO@
    }
    ''',
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        long a = long.Parse(p[0]);
        char op = p[1][0];
        long b = long.Parse(p[2]);
        switch (op)
        {
            case '+':
                Console.WriteLine(a + b);
                break;
            case '-':
                Console.WriteLine(a - b);
                break;
            case '*':
                Console.WriteLine(a * b);
                break;
            case '/' or '%' when b == 0:
                Console.WriteLine("error: division by zero");
                break;
            case '/':
                Console.WriteLine(a / b);
                break;
            case '%':
                Console.WriteLine(a % b);
                break;
            default:
                Console.WriteLine($"error: unknown operator {op}");
                break;
        }
    }
    ''',
    ct('conditionals', 1),
    ('''
    **Theory.** A `case` can combine patterns (`'/' or '%'`) and add a `when` guard, so the zero check sits next to the operators it protects. Integer division truncates towards zero (`-9 / 2` is `-4`) and `%` keeps the sign of the left operand (`-9 % 2` is `-1`).

    **Practice.** Every non-empty case ends with `break`; C# does not let a case fall into the next one by accident.
    ''', '''
    **Teori.** Sebuah `case` bisa menggabungkan pola (`'/' or '%'`) dan menambahkan penjaga `when`, jadi pemeriksaan nol berada di samping operator yang dilindunginya. Pembagian bilangan bulat memotong ke arah nol (`-9 / 2` adalah `-4`) dan `%` mengikuti tanda operand kiri (`-9 % 2` adalah `-1`).

    **Praktik.** Setiap case yang tidak kosong diakhiri `break`; C# tidak membiarkan sebuah case jatuh ke case berikutnya secara tidak sengaja.
    ''')),
])

exam(L, 'loops', [
  Q(('How many times does `for (int i = 0; i < 5; i += 2)` run?', 'Berapa kali `for (int i = 0; i < 5; i += 2)` berjalan?'),
    [('3', '3'), ('2', '2'), ('5', '5')], 0,
    ('i is 0, 2 and 4.', 'i bernilai 0, 2, dan 4.')),
  Q(('Can you add to a List inside `foreach` over that list?', 'Bisakah menambah ke List di dalam `foreach` atas list itu?'),
    [('No, it throws InvalidOperationException', 'Tidak, ia melempar InvalidOperationException'), ('Yes', 'Ya'), ('Only at the end', 'Hanya di akhir')], 0,
    ('Loop over a copy or use an index loop.', 'Loop atas salinannya atau pakai loop indeks.')),
  Q(('What does `continue` do?', 'Apa yang dilakukan `continue`?'),
    [('Skips to the next iteration', 'Melompat ke iterasi berikutnya'), ('Leaves the loop', 'Keluar dari loop'), ('Restarts the loop', 'Mengulang loop dari awal')], 0,
    ('break leaves the loop.', 'break keluar dari loop.')),
], [
  T(('Multiplication table', 'Tabel perkalian'),
    ('''
    Read `n` (1 to 12). Print an n × n multiplication table: each row has the products of the row number with 1..n, every number right-aligned in 4 columns.
    ''', '''
    Baca `n` (1 sampai 12). Cetak tabel perkalian n × n: setiap baris berisi hasil kali nomor baris dengan 1..n, setiap bilangan rata kanan dalam 4 kolom.
    '''),
    '''
    int n = int.Parse(Console.ReadLine()!);
    @TODO@
    ''',
    '''
    int n = int.Parse(Console.ReadLine()!);
    for (int row = 1; row <= n; row++)
    {
        for (int col = 1; col <= n; col++)
            Console.Write($"{row * col,4}");
        Console.WriteLine();
    }
    ''',
    ct('loops', 0),
    ('''
    **Theory.** The outer loop picks the row and the inner loop runs completely for each row, so the body runs n × n times. `Console.Write` stays on the same line; `Console.WriteLine()` ends the row.

    **Practice.** `{value,4}` right-aligns each number so the columns line up for one-, two- and three-digit products.
    ''', '''
    **Teori.** Loop luar memilih baris dan loop dalam berjalan penuh untuk setiap baris, jadi isinya berjalan n × n kali. `Console.Write` tetap di baris yang sama; `Console.WriteLine()` mengakhiri baris.

    **Praktik.** `{nilai,4}` meratakan setiap bilangan ke kanan sehingga kolomnya sejajar untuk hasil kali satu, dua, dan tiga digit.
    ''')),
  T(('Collatz steps', 'Langkah Collatz'),
    ('''
    Each line has a positive integer `n`. Repeatedly replace `n` by `n / 2` if it is even or `3n + 1` if it is odd, until it reaches 1. Print `<start>: <steps> steps, peak <largest value seen>`. Values can grow beyond 2 billion.
    ''', '''
    Setiap baris berisi bilangan bulat positif `n`. Ganti `n` berulang kali dengan `n / 2` jika genap atau `3n + 1` jika ganjil, sampai mencapai 1. Cetak `<awal>: <langkah> steps, peak <nilai terbesar yang muncul>`. Nilainya bisa melebihi 2 miliar.
    '''),
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        long start = long.Parse(line);
        @TODO@
    }
    ''',
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        long start = long.Parse(line);
        long n = start, peak = start;
        int steps = 0;
        while (n != 1)
        {
            n = n % 2 == 0 ? n / 2 : 3 * n + 1;
            peak = Math.Max(peak, n);
            steps++;
        }
        Console.WriteLine($"{start}: {steps} steps, peak {peak}");
    }
    ''',
    ct('loops', 1),
    ('''
    **Theory.** A `while` loop fits when the number of iterations is not known in advance; the condition is checked before each pass, so a start of 1 runs zero steps. `long` keeps `3n + 1` from overflowing.

    **Practice.** Updating `peak` with `Math.Max` on every step tracks the largest value without storing the whole sequence.
    ''', '''
    **Teori.** Loop `while` cocok ketika jumlah iterasi tidak diketahui sebelumnya; kondisinya diperiksa sebelum setiap putaran, jadi awal 1 berjalan nol langkah. `long` mencegah `3n + 1` meluap.

    **Praktik.** Memperbarui `peak` dengan `Math.Max` di setiap langkah melacak nilai terbesar tanpa menyimpan seluruh deretnya.
    ''')),
])

exam(L, 'functions', [
  Q(('What does `ref` on a parameter do?', 'Apa yang dilakukan `ref` pada parameter?'),
    [('The method works on the caller\'s variable', 'Method bekerja pada variabel milik pemanggil'), ('It copies the value', 'Ia menyalin nilainya'), ('It makes the parameter optional', 'Ia membuat parameter opsional')], 0,
    ('The caller writes ref too.', 'Pemanggil juga menulis ref.')),
  Q(('What does `int Square(int x) => x * x;` declare?', 'Apa yang dideklarasikan `int Square(int x) => x * x;`?'),
    [('An expression-bodied method', 'Method berbadan ekspresi'), ('A lambda variable', 'Variabel lambda'), ('A property', 'Property')], 0,
    ('Same as { return x * x; }.', 'Sama dengan { return x * x; }.')),
  Q(('What does a method return type `Stats?` (for a record class) mean?', 'Apa arti tipe kembalian `Stats?` (untuk record class)?'),
    [('It may return null, and callers are warned to check', 'Ia boleh mengembalikan null, dan pemanggil diperingatkan untuk memeriksa'), ('It returns a Task', 'Ia mengembalikan Task'), ('It never returns', 'Ia tidak pernah kembali')], 0,
    ('With nullable reference types enabled.', 'Dengan nullable reference type menyala.')),
], [
  T(('Prime checker', 'Pemeriksa bilangan prima'),
    ('''
    Write `static bool IsPrime(long n)` and use it: for each input number `n` print `<n> prime` or `<n> not prime`. After all numbers, print `primes: <count>`.
    ''', '''
    Tulis `static bool IsPrime(long n)` lalu pakai: untuk setiap bilangan input `n` cetak `<n> prime` atau `<n> not prime`. Setelah semua bilangan, cetak `primes: <jumlah>`.
    '''),
    '''
    static bool IsPrime(long n)
    {
        @TODO@
        return false;
    }

    int count = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        long n = long.Parse(line);
    }
    Console.WriteLine($"primes: {count}");
    ''',
    '''
    static bool IsPrime(long n)
    {
        if (n < 2)
            return false;
        for (long d = 2; d * d <= n; d++)
            if (n % d == 0)
                return false;
        return true;
    }

    int count = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        long n = long.Parse(line);
        if (IsPrime(n))
        {
            count++;
            Console.WriteLine($"{n} prime");
        }
        else
        {
            Console.WriteLine($"{n} not prime");
        }
    }
    Console.WriteLine($"primes: {count}");
    ''',
    ct('functions', 0),
    ('''
    **Theory.** A divisor larger than √n would pair with one smaller than √n, so testing up to `d * d <= n` is enough: about 31,623 steps for 1,000,000,007. `return` inside the loop stops as soon as a divisor is found. A `static` local function cannot capture outer variables, which keeps it a pure helper.

    **Practice.** Comparing `d * d <= n` avoids `Math.Sqrt` and its floating-point rounding.
    ''', '''
    **Teori.** Pembagi yang lebih besar dari √n pasti berpasangan dengan pembagi yang lebih kecil dari √n, jadi menguji sampai `d * d <= n` sudah cukup: sekitar 31.623 langkah untuk 1.000.000.007. `return` di dalam loop berhenti begitu pembagi ditemukan. Fungsi lokal `static` tidak bisa menangkap variabel luar, sehingga ia tetap menjadi fungsi bantu yang murni.

    **Praktik.** Membandingkan `d * d <= n` menghindari `Math.Sqrt` dan pembulatan floating point-nya.
    ''')),
  T(('Min, max and mean', 'Minimum, maksimum, dan rata-rata'),
    ('''
    Write `static Stats? GetStats(List<int> values)` where `record Stats(int Min, int Max, double Mean)`, returning `null` for an empty list. Each input line has space-separated integers (possibly none); print `min=<a> max=<b> mean=<m>` with one decimal, or `empty`.
    ''', '''
    Tulis `static Stats? GetStats(List<int> values)` dengan `record Stats(int Min, int Max, double Mean)`, yang mengembalikan `null` untuk list kosong. Setiap baris input berisi bilangan bulat dipisah spasi (boleh tidak ada); cetak `min=<a> max=<b> mean=<m>` dengan satu angka desimal, atau `empty`.
    '''),
    '''
    static Stats? GetStats(List<int> values)
    {
        @TODO@
        return null;
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
    }

    record Stats(int Min, int Max, double Mean);
    ''',
    '''
    static Stats? GetStats(List<int> values)
    {
        if (values.Count == 0)
            return null;
        int min = values[0], max = values[0];
        long sum = 0;
        foreach (int v in values)
        {
            min = Math.Min(min, v);
            max = Math.Max(max, v);
            sum += v;
        }
        return new Stats(min, max, (double)sum / values.Count);
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        var values = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToList();
        Stats? s = GetStats(values);
        Console.WriteLine(s is null ? "empty" : $"min={s.Min} max={s.Max} mean={s.Mean:F1}");
    }

    record Stats(int Min, int Max, double Mean);
    ''',
    ct('functions', 1),
    ('''
    **Theory.** Returning `null` for "no result" and marking the return type `Stats?` tells the caller, and the compiler's nullable analysis, that the value must be checked. A positional `record` gives a small data type with a constructor and properties in one line.

    **Practice.** Casting before dividing (`(double)sum / values.Count`) keeps the fraction; `sum / values.Count` would be integer division.
    ''', '''
    **Teori.** Mengembalikan `null` untuk "tidak ada hasil" dan menandai tipe kembaliannya `Stats?` memberi tahu pemanggil, dan analisis nullable milik compiler, bahwa nilainya harus diperiksa. `record` posisional memberi tipe data kecil dengan constructor dan property dalam satu baris.

    **Praktik.** Melakukan cast sebelum membagi (`(double)sum / values.Count`) mempertahankan pecahannya; `sum / values.Count` akan menjadi pembagian bilangan bulat.
    ''')),
])
