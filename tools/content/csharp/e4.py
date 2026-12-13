import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'csharp'

exam(L, 'errors', [
  Q(('Which block runs whether or not an exception was thrown?', 'Blok mana yang berjalan baik ada exception maupun tidak?'),
    [('finally', 'finally'), ('catch', 'catch'), ('else', 'else')], 0,
    ('using is a shorthand for try/finally with Dispose.', 'using adalah singkatan try/finally dengan Dispose.')),
  Q(('Why is `catch (Exception)` around a whole program usually a bad idea?', 'Mengapa `catch (Exception)` di sekitar seluruh program biasanya ide buruk?'),
    [('It hides bugs you did not expect', 'Ia menyembunyikan bug yang tidak kamu duga'), ('It does not compile', 'Tidak bisa dikompilasi'), ('It is slow', 'Lambat')], 0,
    ('Catch the specific exceptions you can handle.', 'Tangkap exception spesifik yang bisa kamu tangani.')),
  Q(('What does `throw;` inside a catch block do?', 'Apa yang dilakukan `throw;` di dalam blok catch?'),
    [('Rethrows the same exception and keeps its stack trace', 'Melempar ulang exception yang sama dan mempertahankan stack trace-nya'), ('Throws a new empty exception', 'Melempar exception kosong yang baru'), ('Ends the program', 'Mengakhiri program')], 0,
    ('throw e; resets the stack trace.', 'throw e; mengatur ulang stack trace.')),
], [
  T(('Config validator', 'Validator konfigurasi'),
    ('''
    Each line is `key=value`. Write `static (string Key, int Value) ParseLine(string line)` that throws a custom `ConfigException` with the message `missing '='`, `empty key` or `bad number` (the value must be a whole number from 0 to 65535). Trim spaces around key and value. Catch the exception per line and print `<key> = <value>` or `line <n>: <message>`.
    ''', '''
    Setiap baris berisi `key=value`. Tulis `static (string Key, int Value) ParseLine(string line)` yang melempar `ConfigException` buatan sendiri dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap exception-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.
    '''),
    '''
    static (string Key, int Value) ParseLine(string line)
    {
        @TODO@
        return ("", 0);
    }

    int n = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        n++;
    }

    class ConfigException(string message) : Exception(message);
    ''',
    '''
    static (string Key, int Value) ParseLine(string line)
    {
        int eq = line.IndexOf('=');
        if (eq < 0)
            throw new ConfigException("missing '='");
        string key = line[..eq].Trim();
        string value = line[(eq + 1)..].Trim();
        if (key.Length == 0)
            throw new ConfigException("empty key");
        if (!int.TryParse(value, out int number) || number is < 0 or > 65535)
            throw new ConfigException("bad number");
        return (key, number);
    }

    int n = 0;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        n++;
        try
        {
            var (key, value) = ParseLine(line);
            Console.WriteLine($"{key} = {value}");
        }
        catch (ConfigException e)
        {
            Console.WriteLine($"line {n}: {e.Message}");
        }
    }

    class ConfigException(string message) : Exception(message);
    ''',
    ct('errors', 0),
    ('''
    **Theory.** A custom exception class (`ConfigException : Exception`) lets callers catch exactly the errors this parser reports, while other exceptions, which would be bugs, still surface. The message is passed to the base constructor and read back through `e.Message`. The `try` sits inside the loop, so one bad line does not stop the others.

    **Practice.** A method that returns a tuple `(string Key, int Value)` can be deconstructed at the call site with `var (key, value) = …`.
    ''', '''
    **Teori.** Class exception buatan sendiri (`ConfigException : Exception`) membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. Pesannya dikirim ke constructor induk lalu dibaca kembali lewat `e.Message`. `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan baris lainnya.

    **Praktik.** Method yang mengembalikan tuple `(string Key, int Value)` bisa diurai di tempat pemanggilan dengan `var (key, value) = …`.
    ''')),
  T(('Safe division chain', 'Rantai pembagian aman'),
    ('''
    Each line is a start number followed by divisors (integers). Divide the start by each divisor in turn with integer division. Parse with `long.Parse` and let the exceptions tell what went wrong: print the result, `invalid` when a word on the line is not a number (`FormatException`), or `undefined` for a zero divisor (`DivideByZeroException`).
    ''', '''
    Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai pembagian bilangan bulat. Parse dengan `long.Parse` dan biarkan exception yang memberi tahu kesalahannya: cetak hasilnya, `invalid` jika ada kata di baris itu yang bukan bilangan (`FormatException`), atau `undefined` untuk pembagi nol (`DivideByZeroException`).
    '''),
    '''
    static long Chain(List<long> nums)
    {
        @TODO@
        return 0;
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        Console.WriteLine(line);
    }
    ''',
    '''
    static long Chain(List<long> nums)
    {
        long value = nums[0];
        foreach (long d in nums.Skip(1))
            value /= d;
        return value;
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        try
        {
            var nums = line.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(long.Parse).ToList();
            Console.WriteLine(Chain(nums));
        }
        catch (FormatException)
        {
            Console.WriteLine("invalid");
        }
        catch (DivideByZeroException)
        {
            Console.WriteLine("undefined");
        }
    }
    ''',
    ct('errors', 1),
    ('''
    **Theory.** Integer division by zero throws `DivideByZeroException` in C#; `long.Parse` throws `FormatException` for text that is not a number. Several `catch` blocks after one `try` handle each kind differently. `ToList()` parses every word before any division, so a bad word is reported even when a zero comes first.

    **Practice.** `Chain` stays simple because it does not handle errors itself; the caller, which knows what to print, catches them.
    ''', '''
    **Teori.** Pembagian bilangan bulat dengan nol melempar `DivideByZeroException` di C#; `long.Parse` melempar `FormatException` untuk teks yang bukan bilangan. Beberapa blok `catch` setelah satu `try` menangani setiap jenis secara berbeda. `ToList()` mem-parse setiap kata sebelum pembagian apa pun, jadi kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu.

    **Praktik.** `Chain` tetap sederhana karena ia tidak menangani error sendiri; pemanggilnya, yang tahu apa yang harus dicetak, yang menangkapnya.
    ''')),
])

exam(L, 'modules', [
  Q(('What does `internal` mean on a class?', 'Apa arti `internal` pada sebuah class?'),
    [('Visible only inside the same assembly (project)', 'Hanya terlihat di dalam assembly (proyek) yang sama'), ('Visible everywhere', 'Terlihat di mana saja'), ('Visible only in the same file', 'Hanya terlihat di file yang sama')], 0,
    ('file limits a type to one file.', 'file membatasi tipe ke satu file.')),
  Q(('What does a `namespace` do?', 'Apa yang dilakukan `namespace`?'),
    [('Groups types under a name to avoid clashes', 'Mengelompokkan tipe di bawah sebuah nama untuk menghindari bentrok'), ('Creates a new project', 'Membuat proyek baru'), ('Hides code from other files', 'Menyembunyikan kode dari file lain')], 0,
    ('using brings a namespace into scope.', 'using membawa namespace ke dalam cakupan.')),
  Q(('How do you add a NuGet package to a project?', 'Bagaimana menambahkan paket NuGet ke proyek?'),
    [('`dotnet add package <name>`', '`dotnet add package <nama>`'), ('`npm install <name>`', '`npm install <nama>`'), ('Copy the DLL by hand', 'Salin DLL-nya secara manual')], 0,
    ('It adds a PackageReference to the .csproj.', 'Ia menambahkan PackageReference ke .csproj.')),
], [
  T(('Temperature module', 'Modul suhu'),
    ('''
    In a namespace `Units`, write a `public static class Temperature` with `CToF`, `FToC` and `CToK` (all `double -> double`) and a `private static` helper `Round1` used by all three to round to one decimal, with halves rounded away from zero. Each input line is a number and a conversion `C>F`, `F>C` or `C>K`; print the result with one decimal, or `unsupported`.
    ''', '''
    Di dalam namespace `Units`, tulis `public static class Temperature` dengan `CToF`, `FToC`, dan `CToK` (semuanya `double -> double`) serta fungsi bantu `private static` bernama `Round1` yang dipakai ketiganya untuk membulatkan ke satu desimal, dengan setengah dibulatkan menjauhi nol. Setiap baris input berisi bilangan dan konversi `C>F`, `F>C`, atau `C>K`; cetak hasilnya dengan satu desimal, atau `unsupported`.
    '''),
    '''
    using System.Globalization;

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        double value = double.Parse(p[0], CultureInfo.InvariantCulture);
    }

    namespace Units
    {
        public static class Temperature
        {
            @TODO@
        }
    }
    ''',
    '''
    using System.Globalization;
    using Units;

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        double value = double.Parse(p[0], CultureInfo.InvariantCulture);
        double? result = p[1] switch
        {
            "C>F" => Temperature.CToF(value),
            "F>C" => Temperature.FToC(value),
            "C>K" => Temperature.CToK(value),
            _ => null,
        };
        Console.WriteLine(result is double r ? r.ToString("F1", CultureInfo.InvariantCulture) : "unsupported");
    }

    namespace Units
    {
        public static class Temperature
        {
            public static double CToF(double c) => Round1(c * 9 / 5 + 32);
            public static double FToC(double f) => Round1((f - 32) * 5 / 9);
            public static double CToK(double c) => Round1(c + 273.15);

            private static double Round1(double x) => Math.Round(x, 1, MidpointRounding.AwayFromZero);
        }
    }
    ''',
    ct('modules', 0),
    ('''
    **Theory.** A namespace groups related types, and `using Units;` lets the code call `Temperature.CToF` without the prefix. `public` members form the class's interface; `private` `Round1` is an implementation detail other code cannot call. `Math.Round` rounds halves to even by default (banker's rounding), so `MidpointRounding.AwayFromZero` is passed to get the school rule.

    **Practice.** In a file with top-level statements, namespace and type declarations come after the statements.
    ''', '''
    **Teori.** Namespace mengelompokkan tipe yang berkaitan, dan `using Units;` membuat kode bisa memanggil `Temperature.CToF` tanpa awalan. Member `public` membentuk antarmuka class; `Round1` yang `private` adalah detail implementasi yang tidak bisa dipanggil kode lain. `Math.Round` secara bawaan membulatkan setengah ke bilangan genap (pembulatan bankir), jadi `MidpointRounding.AwayFromZero` dikirim untuk mendapatkan aturan sekolah.

    **Praktik.** Di file dengan top-level statement, deklarasi namespace dan tipe ditulis setelah pernyataan-pernyataannya.
    ''')),
  T(('Inventory class', 'Class inventaris'),
    ('''
    In a namespace `Store`, write a class `Inventory` with a private `SortedDictionary<string, int>` and public methods `Add(item, qty)`, `bool Take(item, qty)` (false and no change if not enough) and `string Report()` (`item:qty` pairs joined by spaces, sorted, zero items removed, or `empty`). Input lines are `add ITEM N` or `take ITEM N`; print `no` for each failed take, then the report.
    ''', '''
    Di dalam namespace `Store`, tulis class `Inventory` dengan `SortedDictionary<string, int>` privat dan method publik `Add(item, qty)`, `bool Take(item, qty)` (false dan tidak berubah jika stok kurang), dan `string Report()` (pasangan `item:jumlah` digabung spasi, terurut, item yang nol dibuang, atau `empty`). Baris input berisi `add ITEM N` atau `take ITEM N`; cetak `no` untuk setiap take yang gagal, lalu laporannya.
    '''),
    '''
    var inventory = new Store.Inventory();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
    }

    namespace Store
    {
        public class Inventory
        {
            @TODO@
        }
    }
    ''',
    '''
    var inventory = new Store.Inventory();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        int qty = int.Parse(p[2]);
        if (p[0] == "add")
            inventory.Add(p[1], qty);
        else if (!inventory.Take(p[1], qty))
            Console.WriteLine("no");
    }
    Console.WriteLine(inventory.Report());

    namespace Store
    {
        public class Inventory
        {
            private readonly SortedDictionary<string, int> _stock = new(StringComparer.Ordinal);

            public void Add(string item, int qty) => _stock[item] = _stock.GetValueOrDefault(item) + qty;

            public bool Take(string item, int qty)
            {
                if (_stock.GetValueOrDefault(item) < qty)
                    return false;
                _stock[item] -= qty;
                if (_stock[item] == 0)
                    _stock.Remove(item);
                return true;
            }

            public string Report() =>
                _stock.Count == 0 ? "empty" : string.Join(" ", _stock.Select(kv => $"{kv.Key}:{kv.Value}"));
        }
    }
    ''',
    ct('modules', 1),
    ('''
    **Theory.** The dictionary is `private readonly`, so the only way to change stock is through `Add` and `Take`, which keep the rule "never below zero". Removing an item when it reaches zero means `Report` never has to filter. `SortedDictionary` keeps keys in order, so the report is sorted for free.

    **Practice.** `new Store.Inventory()` uses the full name; a `using Store;` at the top of the file would shorten it.
    ''', '''
    **Teori.** Dictionary-nya `private readonly`, jadi satu-satunya cara mengubah stok adalah lewat `Add` dan `Take`, yang menjaga aturan "tidak pernah di bawah nol". Menghapus item ketika mencapai nol berarti `Report` tidak perlu menyaring. `SortedDictionary` menjaga urutan key, jadi laporannya otomatis terurut.

    **Praktik.** `new Store.Inventory()` memakai nama lengkap; `using Store;` di bagian atas file akan memendekkannya.
    ''')),
])

exam(L, 'files', [
  Q(('What does `File.ReadAllLines(path)` return?', 'Apa yang dikembalikan `File.ReadAllLines(path)`?'),
    [('A string array, one element per line, without newlines', 'Array string, satu elemen per baris, tanpa karakter baris baru'), ('One string', 'Satu string'), ('A stream', 'Sebuah stream')], 0,
    ('ReadAllText returns one string.', 'ReadAllText mengembalikan satu string.')),
  Q(('Why write `using var writer = new StreamWriter(path);`?', 'Mengapa menulis `using var writer = new StreamWriter(path);`?'),
    [('The file is flushed and closed at the end of the scope, even after an exception', 'File di-flush dan ditutup di akhir cakupan, bahkan setelah exception'), ('It makes writing faster', 'Membuat penulisan lebih cepat'), ('It is required to open a file', 'Wajib untuk membuka file')], 0,
    ('Unflushed data may never reach the disk.', 'Data yang belum di-flush bisa tidak pernah sampai ke disk.')),
  Q(('Which exception does opening a missing file for reading throw?', 'Exception mana yang dilempar ketika membuka file yang tidak ada untuk dibaca?'),
    [('FileNotFoundException', 'FileNotFoundException'), ('NullReferenceException', 'NullReferenceException'), ('None, it returns null', 'Tidak ada, ia mengembalikan null')], 0,
    ('File.Exists checks first.', 'File.Exists memeriksa lebih dulu.')),
], [
  T(('Save and reload notes', 'Simpan dan muat ulang catatan'),
    ('''
    Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.
    ''', '''
    Tulis setiap baris input yang tidak kosong (setelah spasi di kedua ujung dipangkas) ke `notes.txt` sebagai `<n>. <teks>`. Lalu tambahkan baris `(<jumlah> notes)` ke file itu. Terakhir baca kembali file-nya lalu cetak persis.
    '''),
    '''
    const string Path = "notes.txt";
    var notes = new List<string>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
    }
    @TODO@
    ''',
    '''
    const string Path = "notes.txt";
    var notes = new List<string>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string text = line.Trim();
        if (text.Length > 0)
            notes.Add($"{notes.Count + 1}. {text}");
    }
    File.WriteAllLines(Path, notes);
    File.AppendAllText(Path, $"({notes.Count} notes)\\n");
    Console.Write(File.ReadAllText(Path));
    ''',
    ct('files', 0),
    ('''
    **Theory.** `File.WriteAllLines` creates or replaces the file and writes each string followed by a newline; `File.AppendAllText` opens the existing file, adds to its end and closes it. Each of these methods opens and closes the file itself, so nothing stays half-written.

    **Practice.** `Console.Write` (not `WriteLine`) prints the file exactly, because its last line already ends with a newline.
    ''', '''
    **Teori.** `File.WriteAllLines` membuat atau mengganti file dan menulis setiap string diikuti baris baru; `File.AppendAllText` membuka file yang sudah ada, menambah di ujungnya, lalu menutupnya. Setiap method ini membuka dan menutup file-nya sendiri, jadi tidak ada yang tertinggal setengah tertulis.

    **Praktik.** `Console.Write` (bukan `WriteLine`) mencetak file-nya persis, karena baris terakhirnya sudah diakhiri baris baru.
    ''')),
  T(('CSV summary', 'Ringkasan CSV'),
    ('''
    The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back line by line, skipping the header. A line must have exactly two fields: a city and a number (with `.` for decimals); anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.
    ''', '''
    Input berupa teks CSV dengan header `city,temp`. Simpan ke `temps.csv`, lalu baca kembali baris per baris, lewati header-nya. Sebuah baris harus punya tepat dua field: kota dan bilangan (dengan `.` untuk desimal); selain itu dihitung buruk. Cetak `<kota> avg <rata>` per kota dengan satu desimal, terurut menurut kota, lalu `bad lines: <n>`.
    '''),
    '''
    using System.Globalization;

    File.WriteAllText("temps.csv", Console.In.ReadToEnd());
    var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
    int bad = 0;
    @TODO@
    Console.WriteLine($"bad lines: {bad}");
    ''',
    '''
    using System.Globalization;

    File.WriteAllText("temps.csv", Console.In.ReadToEnd());
    var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
    int bad = 0;
    foreach (string row in File.ReadLines("temps.csv").Skip(1))
    {
        string[] f = row.Split(',');
        if (f.Length != 2 || !double.TryParse(f[1], NumberStyles.Float, CultureInfo.InvariantCulture, out double t))
        {
            bad++;
            continue;
        }
        if (!temps.TryGetValue(f[0], out var list))
            temps[f[0]] = list = new List<double>();
        list.Add(t);
    }
    foreach (var (city, list) in temps)
        Console.WriteLine($"{city} avg {list.Average():F1}");
    Console.WriteLine($"bad lines: {bad}");
    ''',
    ct('files', 1),
    ('''
    **Theory.** `File.ReadLines` reads the file lazily, one line at a time, so `Skip(1)` drops the header without loading everything first. `double.TryParse` with `CultureInfo.InvariantCulture` reads `33.6` the same on every machine; without it, a computer set to Indonesian would expect `33,6`.

    **Practice.** `TryGetValue` followed by a one-time insert builds the per-city lists with a single lookup per row.
    ''', '''
    **Teori.** `File.ReadLines` membaca file secara malas, satu baris setiap kali, jadi `Skip(1)` membuang header tanpa memuat semuanya dulu. `double.TryParse` dengan `CultureInfo.InvariantCulture` membaca `33.6` dengan cara yang sama di setiap mesin; tanpanya, komputer yang diatur ke bahasa Indonesia akan mengharapkan `33,6`.

    **Praktik.** `TryGetValue` lalu menyisipkan sekali membangun list per kota dengan satu pencarian per baris.
    ''')),
])

exam(L, 'functional', [
  Q(('When does `numbers.Where(n => n > 2)` run its lambda?', 'Kapan `numbers.Where(n => n > 2)` menjalankan lambda-nya?'),
    [('When the result is enumerated (deferred execution)', 'Ketika hasilnya dienumerasi (eksekusi tertunda)'), ('Immediately', 'Langsung'), ('Never', 'Tidak pernah')], 0,
    ('ToList() forces it.', 'ToList() memaksanya berjalan.')),
  Q(('What is `Func<int, int>`?', 'Apa itu `Func<int, int>`?'),
    [('A delegate type for a function taking an int and returning an int', 'Tipe delegate untuk fungsi yang menerima int dan mengembalikan int'), ('A list of ints', 'List berisi int'), ('A tuple', 'Sebuah tuple')], 0,
    ('Action<T> returns nothing.', 'Action<T> tidak mengembalikan apa-apa.')),
  Q(('What does `Select` do?', 'Apa yang dilakukan `Select`?'),
    [('Transforms each element', 'Mengubah setiap elemen'), ('Filters elements', 'Menyaring elemen'), ('Sorts elements', 'Mengurutkan elemen')], 0,
    ('Where filters.', 'Where menyaring.')),
], [
  T(('Order pipeline', 'Pipeline pesanan'),
    ('''
    Each line is `customer amount status`. Using LINQ (no hand-written loops over the orders), print `paid total <sum>`, `cancelled <count>`, `largest <customer> <amount>` for the largest paid order (the first on ties) or `largest none`, and `customers <names>` with the paid customers unique, sorted and comma-separated, or `none`.
    ''', '''
    Setiap baris berisi `pelanggan jumlah status`. Dengan LINQ (tanpa loop tulisan tangan atas pesanan), cetak `paid total <jumlah>`, `cancelled <banyak>`, `largest <pelanggan> <jumlah>` untuk pesanan lunas terbesar (yang pertama jika seri) atau `largest none`, dan `customers <nama>` berisi pelanggan yang lunas tanpa duplikat, terurut, dan dipisah koma, atau `none`.
    '''),
    '''
    var orders = Console.In.ReadToEnd()
        .Split('\\n', StringSplitOptions.RemoveEmptyEntries)
        .Select(l => l.Split(' '))
        .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
        .ToList();
    @TODO@

    record Order(string Customer, long Amount, string Status);
    ''',
    '''
    var orders = Console.In.ReadToEnd()
        .Split('\\n', StringSplitOptions.RemoveEmptyEntries)
        .Select(l => l.Split(' '))
        .Select(p => new Order(p[0], long.Parse(p[1]), p[2]))
        .ToList();
    var paid = orders.Where(o => o.Status == "paid").ToList();
    Console.WriteLine($"paid total {paid.Sum(o => o.Amount)}");
    Console.WriteLine($"cancelled {orders.Count(o => o.Status == "cancelled")}");
    Order? largest = paid.MaxBy(o => o.Amount);
    Console.WriteLine(largest is null ? "largest none" : $"largest {largest.Customer} {largest.Amount}");
    var names = paid.Select(o => o.Customer).Distinct().OrderBy(n => n, StringComparer.Ordinal).ToList();
    Console.WriteLine($"customers {(names.Count == 0 ? "none" : string.Join(",", names))}");

    record Order(string Customer, long Amount, string Status);
    ''',
    ct('functional', 0),
    ('''
    **Theory.** LINQ methods each name one step: `Where` filters, `Select` transforms, `Distinct` removes duplicates, `OrderBy` sorts, and `Sum`, `Count` and `MaxBy` reduce to one value. `MaxBy` returns the first element with the largest key, or `null` for an empty sequence of a reference type. `ToList()` on `paid` runs the filter once instead of on every later query.

    **Practice.** A positional record turns each line into a named object, so the queries read `o.Amount` instead of `p[1]`.
    ''', '''
    **Teori.** Setiap method LINQ menamai satu langkah: `Where` menyaring, `Select` mengubah, `Distinct` membuang duplikat, `OrderBy` mengurutkan, dan `Sum`, `Count`, serta `MaxBy` meringkas menjadi satu nilai. `MaxBy` mengembalikan elemen pertama dengan key terbesar, atau `null` untuk deret kosong bertipe referensi. `ToList()` pada `paid` menjalankan penyaringan sekali, bukan di setiap kueri berikutnya.

    **Praktik.** Record posisional mengubah setiap baris menjadi objek bernama, sehingga kuerinya membaca `o.Amount` alih-alih `p[1]`.
    ''')),
  T(('Function composer', 'Penyusun fungsi'),
    ('''
    The first line is a number `x`; the second lists steps separated by spaces: `add:N`, `mul:N`, `neg`, `sq`. Build a `List<(string Name, Func<long, long> Fn)>` from the valid steps (lambdas capturing N), printing `skip <step>` for unknown or malformed steps, which are left out. Then apply the functions in order, printing `<step> -> <value>` after each, and finally `result <value>`.
    ''', '''
    Baris pertama berisi bilangan `x`; baris kedua berisi daftar langkah dipisah spasi: `add:N`, `mul:N`, `neg`, `sq`. Bangun `List<(string Name, Func<long, long> Fn)>` dari langkah yang valid (lambda yang menangkap N), sambil mencetak `skip <langkah>` untuk langkah yang tidak dikenal atau salah bentuk, yang tidak dimasukkan. Lalu terapkan fungsinya secara berurutan, cetak `<langkah> -> <nilai>` setelah masing-masing, dan terakhir `result <nilai>`.
    '''),
    '''
    long x = long.Parse(Console.ReadLine()!);
    string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
    var pipeline = new List<(string Name, Func<long, long> Fn)>();
    @TODO@
    Console.WriteLine($"result {x}");
    ''',
    '''
    static Func<long, long>? Build(string step)
    {
        string[] p = step.Split(':');
        if (p.Length == 1)
        {
            return p[0] switch
            {
                "neg" => v => -v,
                "sq" => v => v * v,
                _ => null,
            };
        }
        if (p.Length != 2 || !long.TryParse(p[1], out long n))
            return null;
        return p[0] switch
        {
            "add" => v => v + n,
            "mul" => v => v * n,
            _ => null,
        };
    }

    long x = long.Parse(Console.ReadLine()!);
    string[] steps = (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries);
    var pipeline = new List<(string Name, Func<long, long> Fn)>();
    foreach (string step in steps)
    {
        if (Build(step) is { } fn)
            pipeline.Add((step, fn));
        else
            Console.WriteLine($"skip {step}");
    }
    foreach (var (name, fn) in pipeline)
    {
        x = fn(x);
        Console.WriteLine($"{name} -> {x}");
    }
    Console.WriteLine($"result {x}");
    ''',
    ct('functional', 1),
    ('''
    **Theory.** `Func<long, long>` is a delegate type: a value that holds a function. The lambda `v => v + n` **captures** `n`, so each step remembers its own number after `Build` returns. Returning `null` for an invalid step keeps the parsing in one place, and `is { } fn` both checks for non-null and names the result.

    **Practice.** Storing the step name next to the function in a tuple lets the second loop print what it applies.
    ''', '''
    **Teori.** `Func<long, long>` adalah tipe delegate: nilai yang menyimpan sebuah fungsi. Lambda `v => v + n` **menangkap** `n`, jadi setiap langkah mengingat bilangannya sendiri setelah `Build` selesai. Mengembalikan `null` untuk langkah yang tidak valid menjaga parsing tetap di satu tempat, dan `is { } fn` sekaligus memeriksa bukan-null dan menamai hasilnya.

    **Praktik.** Menyimpan nama langkah di samping fungsinya dalam tuple membuat loop kedua bisa mencetak apa yang diterapkannya.
    ''')),
])
