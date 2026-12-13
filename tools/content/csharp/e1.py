import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'csharp'

exam(L, 'intro', [
  Q(('Which statement prints a line in C#?', 'Pernyataan mana yang mencetak satu baris di C#?'),
    [('`Console.WriteLine("hi");`', '`Console.WriteLine("hi");`'), ('`print("hi")`', '`print("hi")`'), ('`System.out.println("hi");`', '`System.out.println("hi");`')], 0,
    ('Console.Write prints without the newline.', 'Console.Write mencetak tanpa baris baru.')),
  Q(('What are top-level statements?', 'Apa itu top-level statement?'),
    [('Code written directly in Program.cs; the compiler wraps it in Main', 'Kode yang ditulis langsung di Program.cs; compiler membungkusnya dalam Main'), ('Comments at the top of a file', 'Komentar di bagian atas file'), ('Statements that run before using', 'Pernyataan yang berjalan sebelum using')], 0,
    ('Only one file per project may have them.', 'Hanya satu file per proyek yang boleh memilikinya.')),
  Q(('What does `dotnet run` do?', 'Apa yang dilakukan `dotnet run`?'),
    [('Builds the project to IL, then runs it on the .NET runtime', 'Membangun proyek menjadi IL, lalu menjalankannya di runtime .NET'), ('Interprets the source line by line', 'Menafsirkan sumbernya baris per baris'), ('Only checks syntax', 'Hanya memeriksa sintaks')], 0,
    ('The JIT turns IL into machine code while it runs.', 'JIT mengubah IL menjadi kode mesin saat berjalan.')),
], [
  T(('Greeting card', 'Kartu ucapan'),
    ('''
    Read a name from the first line (it may contain spaces) and print exactly three lines: `Hello, <name>!`, `Welcome to C#.` and `<name> has <n> characters.` where `n` is the name's length.
    ''', '''
    Baca nama dari baris pertama (boleh berisi spasi) lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to C#.`, dan `<nama> has <n> characters.` dengan `n` adalah panjang nama.
    '''),
    '''
    string name = Console.ReadLine() ?? "";
    @TODO@
    Console.WriteLine(name);
    ''',
    '''
    string name = Console.ReadLine() ?? "";
    Console.WriteLine($"Hello, {name}!");
    Console.WriteLine("Welcome to C#.");
    Console.WriteLine($"{name} has {name.Length} characters.");
    ''',
    ct('intro', 0, fix=lambda o: o.replace('C++', 'C#')),
    ('''
    **Theory.** `Console.ReadLine()` returns the whole line without its newline, so names with spaces stay intact. It returns `null` at the end of input, which is why its type is `string?`; `?? ""` turns that into an empty string. An interpolated string (`$"…{expr}…"`) puts values straight into the text.

    **Practice.** `name.Length` is a property, not a method, so it has no parentheses.
    ''', '''
    **Teori.** `Console.ReadLine()` mengembalikan seluruh baris tanpa karakter baris barunya, jadi nama berspasi tetap utuh. Ia mengembalikan `null` di akhir input, itulah sebabnya tipenya `string?`; `?? ""` mengubahnya menjadi string kosong. String interpolasi (`$"…{ekspresi}…"`) menaruh nilai langsung ke dalam teks.

    **Praktik.** `name.Length` adalah property, bukan method, jadi tidak memakai tanda kurung.
    ''')),
  T(('Name in a box', 'Nama dalam kotak'),
    ('''
    Read a name and print it inside a box: a line of `+`, then `-` repeated (length + 2) times, then `+`; the line `| <name> |`; and the first line again.
    ''', '''
    Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (panjang + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi.
    '''),
    '''
    string name = Console.ReadLine() ?? "";
    @TODO@
    Console.WriteLine($"| {name} |");
    ''',
    '''
    string name = Console.ReadLine() ?? "";
    string edge = "+" + new string('-', name.Length + 2) + "+";
    Console.WriteLine(edge);
    Console.WriteLine($"| {name} |");
    Console.WriteLine(edge);
    ''',
    ct('intro', 1),
    ('''
    **Theory.** `new string(ch, count)` builds a string of one repeated character, and `+` joins strings. Building the edge once and printing it twice keeps the top and bottom identical.

    **Practice.** A variable named for what it holds (`edge`) makes the three output lines easy to read.
    ''', '''
    **Teori.** `new string(ch, jumlah)` membangun string berisi satu karakter yang diulang, dan `+` menggabungkan string. Membangun garis tepi sekali lalu mencetaknya dua kali menjaga bagian atas dan bawah tetap sama.

    **Praktik.** Variabel yang dinamai sesuai isinya (`edge`) membuat tiga baris output mudah dibaca.
    ''')),
])

exam(L, 'variables', [
  Q(('What is the type of `var x = 2.5;`?', 'Apa tipe `var x = 2.5;`?'),
    [('double', 'double'), ('float', 'float'), ('decimal', 'decimal')], 0,
    ('2.5f is float, 2.5m is decimal.', '2.5f adalah float, 2.5m adalah decimal.')),
  Q(('Which type should hold money amounts?', 'Tipe mana yang sebaiknya menyimpan jumlah uang?'),
    [('decimal', 'decimal'), ('double', 'double'), ('float', 'float')], 0,
    ('decimal stores base-10 fractions exactly.', 'decimal menyimpan pecahan basis 10 secara tepat.')),
  Q(('What does `const int Max = 10;` require?', 'Apa yang disyaratkan `const int Max = 10;`?'),
    [('A value known at compile time', 'Nilai yang diketahui saat kompilasi'), ('Nothing, any value works', 'Tidak ada, nilai apa pun boleh'), ('A static class', 'Class statis')], 0,
    ('Use readonly for values computed at run time.', 'Pakai readonly untuk nilai yang dihitung saat berjalan.')),
], [
  T(('Shopping total', 'Total belanja'),
    ('''
    The input has two lines: a unit price and a quantity, both whole numbers. Print `subtotal <s>`, then `tax <t>` (11% of the subtotal, rounded down) and `total <s + t>`. Subtotals can exceed 2 billion.
    ''', '''
    Masukan terdiri dari dua baris: harga satuan dan jumlah, keduanya bilangan bulat. Cetak `subtotal <s>`, lalu `tax <t>` (11% dari subtotal, dibulatkan ke bawah), dan `total <s + t>`. Subtotal bisa melebihi 2 miliar.
    '''),
    '''
    long price = long.Parse(Console.ReadLine()!);
    int qty = int.Parse(Console.ReadLine()!);
    @TODO@
    ''',
    '''
    long price = long.Parse(Console.ReadLine()!);
    int qty = int.Parse(Console.ReadLine()!);
    long subtotal = price * qty;
    long tax = subtotal * 11 / 100;
    Console.WriteLine($"subtotal {subtotal}");
    Console.WriteLine($"tax {tax}");
    Console.WriteLine($"total {subtotal + tax}");
    ''',
    ct('variables', 0),
    ('''
    **Theory.** `int` holds up to about 2.1 billion; `long` holds 64-bit values. `price * qty` is computed as `long` because one operand is `long`, so 3,000,000,000 × 4 does not wrap around. Integer division drops the fraction, which rounds down for positive numbers.

    **Practice.** Multiply before dividing (`subtotal * 11 / 100`) so the fraction is dropped only once at the end.
    ''', '''
    **Teori.** `int` menampung sampai sekitar 2,1 miliar; `long` menampung nilai 64-bit. `price * qty` dihitung sebagai `long` karena salah satu operandnya `long`, jadi 3.000.000.000 × 4 tidak meluap. Pembagian bilangan bulat membuang pecahan, yang berarti membulatkan ke bawah untuk bilangan positif.

    **Praktik.** Kalikan sebelum membagi (`subtotal * 11 / 100`) agar pecahan hanya dibuang sekali di akhir.
    ''')),
  T(('Swap and describe', 'Tukar dan jelaskan'),
    ('''
    Read two integers `a` and `b` (may be negative). Swap them with a tuple assignment and print `a=<a> b=<b>`, then on a second line `sum=<a+b> average=<avg>` with the average to one decimal place.
    ''', '''
    Baca dua bilangan bulat `a` dan `b` (boleh negatif). Tukar keduanya dengan assignment tuple lalu cetak `a=<a> b=<b>`, kemudian di baris kedua `sum=<a+b> average=<rata>` dengan rata-rata satu angka di belakang koma.
    '''),
    '''
    int a = int.Parse(Console.ReadLine()!);
    int b = int.Parse(Console.ReadLine()!);
    @TODO@
    Console.WriteLine($"a={a} b={b}");
    ''',
    '''
    int a = int.Parse(Console.ReadLine()!);
    int b = int.Parse(Console.ReadLine()!);
    (a, b) = (b, a);
    Console.WriteLine($"a={a} b={b}");
    double average = (a + b) / 2.0;
    Console.WriteLine($"sum={a + b} average={average:F1}");
    ''',
    ct('variables', 1),
    ('''
    **Theory.** `(a, b) = (b, a);` builds a tuple of the old values and then assigns them, so no temporary variable is needed. Dividing by `2.0` makes the division a `double` division; `(a + b) / 2` would drop the `.5`.

    **Practice.** The format specifier `:F1` in an interpolated string prints exactly one digit after the point, so `3` becomes `3.0`.
    ''', '''
    **Teori.** `(a, b) = (b, a);` membangun tuple dari nilai lama lalu memberikannya, jadi tidak butuh variabel sementara. Membagi dengan `2.0` membuat pembagiannya bertipe `double`; `(a + b) / 2` akan membuang `.5`.

    **Praktik.** Penentu format `:F1` di string interpolasi mencetak tepat satu angka di belakang titik, jadi `3` menjadi `3.0`.
    ''')),
])

exam(L, 'operators', [
  Q(('What is `7 / 2` in C#?', 'Berapa `7 / 2` di C#?'),
    [('3', '3'), ('3.5', '3.5'), ('4', '4')], 0,
    ('Both operands are int, so the fraction is dropped.', 'Kedua operand int, jadi pecahannya dibuang.')),
  Q(('What is `-7 % 3`?', 'Berapa `-7 % 3`?'),
    [('-1', '-1'), ('2', '2'), ('1', '1')], 0,
    ('The remainder takes the sign of the left operand.', 'Sisa bagi mengikuti tanda operand kiri.')),
  Q(('What does `checked(x + y)` do when the sum overflows?', 'Apa yang dilakukan `checked(x + y)` ketika jumlahnya meluap?'),
    [('Throws OverflowException', 'Melempar OverflowException'), ('Wraps around silently', 'Berputar diam-diam'), ('Returns 0', 'Mengembalikan 0')], 0,
    ('By default integer arithmetic wraps.', 'Secara bawaan aritmetika bilangan bulat berputar.')),
], [
  T(('Time split', 'Memecah waktu'),
    ('''
    Read a number of seconds (0 or more, fits in an int). Print it as `H:MM:SS` where hours are not padded and minutes and seconds have two digits.
    ''', '''
    Baca jumlah detik (0 atau lebih, muat di int). Cetak sebagai `H:MM:SS` dengan jam tanpa nol di depan, sedangkan menit dan detik dua digit.
    '''),
    '''
    int total = int.Parse(Console.ReadLine()!);
    @TODO@
    ''',
    '''
    int total = int.Parse(Console.ReadLine()!);
    int hours = total / 3600;
    int minutes = total % 3600 / 60;
    int seconds = total % 60;
    Console.WriteLine($"{hours}:{minutes:D2}:{seconds:D2}");
    ''',
    ct('operators', 0),
    ('''
    **Theory.** `/` on integers gives the whole quotient and `%` gives the remainder. `total % 3600` is what is left after whole hours, and dividing that by 60 gives the minutes. `%` and `/` have the same precedence and run left to right.

    **Practice.** `:D2` pads an integer to two digits with a leading zero.
    ''', '''
    **Teori.** `/` pada bilangan bulat menghasilkan hasil bagi bulat dan `%` menghasilkan sisanya. `total % 3600` adalah sisa setelah jam penuh, dan membaginya dengan 60 menghasilkan menit. `%` dan `/` punya prioritas yang sama dan berjalan dari kiri ke kanan.

    **Praktik.** `:D2` melengkapi bilangan bulat menjadi dua digit dengan nol di depan.
    ''')),
  T(('Safe add', 'Penjumlahan aman'),
    ('''
    Each line holds two numbers `a b` between 0 and 255. For each line print `a+b=<sum> even` or `odd` when the sum fits in a `byte`, otherwise `a+b=overflow`. Use a `checked` conversion to detect the overflow.
    ''', '''
    Setiap baris berisi dua bilangan `a b` antara 0 dan 255. Untuk setiap baris cetak `a+b=<jumlah> even` atau `odd` jika jumlahnya muat di `byte`, selain itu `a+b=overflow`. Pakai konversi `checked` untuk mendeteksi luapan.
    '''),
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] parts = line.Split(' ');
        byte a = byte.Parse(parts[0]);
        byte b = byte.Parse(parts[1]);
        @TODO@
    }
    ''',
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] parts = line.Split(' ');
        byte a = byte.Parse(parts[0]);
        byte b = byte.Parse(parts[1]);
        try
        {
            byte sum = checked((byte)(a + b));
            string parity = sum % 2 == 0 ? "even" : "odd";
            Console.WriteLine($"{a}+{b}={sum} {parity}");
        }
        catch (OverflowException)
        {
            Console.WriteLine($"{a}+{b}=overflow");
        }
    }
    ''',
    ct('operators', 1),
    ('''
    **Theory.** `a + b` on two bytes is computed as `int`, so the sum itself never overflows. Converting it back to `byte` would silently keep only the low 8 bits (`250 + 10` becomes `4`); inside `checked(...)` the conversion throws `OverflowException` instead.

    **Practice.** The `?:` operator picks between two strings in one expression.
    ''', '''
    **Teori.** `a + b` pada dua byte dihitung sebagai `int`, jadi jumlahnya sendiri tidak pernah meluap. Mengubahnya kembali ke `byte` akan diam-diam hanya menyimpan 8 bit terbawah (`250 + 10` menjadi `4`); di dalam `checked(...)` konversi itu justru melempar `OverflowException`.

    **Praktik.** Operator `?:` memilih di antara dua string dalam satu ekspresi.
    ''')),
])

exam(L, 'strings', [
  Q(('Can you change a character with `s[0] = \'X\';`?', 'Bisakah mengubah karakter dengan `s[0] = \'X\';`?'),
    [('No, strings are immutable', 'Tidak, string bersifat immutable'), ('Yes', 'Ya'), ('Only for ASCII', 'Hanya untuk ASCII')], 0,
    ('Build a new string or use StringBuilder.', 'Bangun string baru atau pakai StringBuilder.')),
  Q(('What does `"a,b,,c".Split(\',\', StringSplitOptions.RemoveEmptyEntries)` return?', 'Apa hasil `"a,b,,c".Split(\',\', StringSplitOptions.RemoveEmptyEntries)`?'),
    [('["a", "b", "c"]', '["a", "b", "c"]'), ('["a", "b", "", "c"]', '["a", "b", "", "c"]'), ('["a,b,,c"]', '["a,b,,c"]')], 0,
    ('Without the option the empty item stays.', 'Tanpa opsi itu item kosong tetap ada.')),
  Q(('Why use StringBuilder in a loop?', 'Mengapa memakai StringBuilder di dalam loop?'),
    [('Each + builds a new string; StringBuilder appends in place', 'Setiap + membangun string baru; StringBuilder menambah di tempat'), ('It is required for interpolation', 'Ia wajib untuk interpolasi'), ('It sorts text', 'Ia mengurutkan teks')], 0,
    ('Call ToString() at the end.', 'Panggil ToString() di akhir.')),
], [
  T(('Initials and title case', 'Inisial dan huruf kapital'),
    ('''
    Read a full name (ASCII letters, words separated by one or more spaces). Print the name in title case (first letter of each word upper case, the rest lower case, words joined by single spaces) on the first line and the initials with dots (`B.S.`) on the second.
    ''', '''
    Baca nama lengkap (huruf ASCII, kata dipisah satu spasi atau lebih). Cetak nama dengan huruf awal kapital (huruf pertama setiap kata kapital, sisanya kecil, kata digabung dengan satu spasi) di baris pertama dan inisial bertitik (`B.S.`) di baris kedua.
    '''),
    '''
    string name = Console.ReadLine() ?? "";
    string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
    @TODO@
    ''',
    '''
    string name = Console.ReadLine() ?? "";
    string[] words = name.Split(' ', StringSplitOptions.RemoveEmptyEntries);
    var titled = new List<string>();
    var initials = new StringBuilder();
    foreach (string w in words)
    {
        titled.Add(char.ToUpper(w[0]) + w[1..].ToLower());
        initials.Append(char.ToUpper(w[0])).Append('.');
    }
    Console.WriteLine(string.Join(" ", titled));
    Console.WriteLine(initials);
    ''',
    ct('strings', 0),
    ('''
    **Theory.** `Split` with `RemoveEmptyEntries` drops the empty pieces that runs of spaces would create. Strings are immutable, so each word is rebuilt: `w[1..]` is a range that takes everything after the first character, and `char.ToUpper` works on one character.

    **Practice.** `string.Join(" ", …)` puts exactly one space between words, and `StringBuilder` collects the initials without creating a new string for every letter.
    ''', '''
    **Teori.** `Split` dengan `RemoveEmptyEntries` membuang potongan kosong yang muncul dari deretan spasi. String bersifat immutable, jadi setiap kata dibangun ulang: `w[1..]` adalah range yang mengambil semua karakter setelah yang pertama, dan `char.ToUpper` bekerja pada satu karakter.

    **Praktik.** `string.Join(" ", …)` menaruh tepat satu spasi di antara kata, dan `StringBuilder` mengumpulkan inisial tanpa membuat string baru untuk setiap huruf.
    ''')),
  T(('Palindrome check', 'Cek palindrom'),
    ('''
    Each line is a phrase (ASCII). Ignore everything except letters and digits, and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`.
    ''', '''
    Setiap baris adalah sebuah frasa (ASCII). Abaikan semua kecuali huruf dan angka, dan abaikan huruf besar/kecil. Cetak `yes` jika sisanya terbaca sama dari belakang, selain itu `no`.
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
        var kept = new StringBuilder();
        foreach (char c in line)
            if (char.IsLetterOrDigit(c))
                kept.Append(char.ToLower(c));
        string s = kept.ToString();
        bool same = true;
        for (int i = 0, j = s.Length - 1; i < j; i++, j--)
            if (s[i] != s[j])
                same = false;
        Console.WriteLine(same ? "yes" : "no");
    }
    ''',
    ct('strings', 1),
    ('''
    **Theory.** `char.IsLetterOrDigit` keeps only the characters that matter and `char.ToLower` removes the case difference. Two indexes walking towards each other compare the first and last characters, then the next pair, and stop in the middle.

    **Practice.** A `for` loop may declare and step two variables at once: `for (int i = 0, j = s.Length - 1; i < j; i++, j--)`.
    ''', '''
    **Teori.** `char.IsLetterOrDigit` hanya menyimpan karakter yang penting dan `char.ToLower` menghapus perbedaan huruf besar/kecil. Dua indeks yang berjalan saling mendekat membandingkan karakter pertama dan terakhir, lalu pasangan berikutnya, dan berhenti di tengah.

    **Praktik.** Loop `for` boleh mendeklarasikan dan memajukan dua variabel sekaligus: `for (int i = 0, j = s.Length - 1; i < j; i++, j--)`.
    ''')),
])
