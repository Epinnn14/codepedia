import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'csharp'

exam(L, 'collections', [
  Q(('What happens with `list[5]` on a 2-element List?', 'Apa yang terjadi pada `list[5]` untuk List berisi 2 elemen?'),
    [('ArgumentOutOfRangeException is thrown', 'ArgumentOutOfRangeException dilempar'), ('It returns 0', 'Mengembalikan 0'), ('It grows the list', 'List-nya membesar')], 0,
    ('Arrays throw IndexOutOfRangeException.', 'Array melempar IndexOutOfRangeException.')),
  Q(('What is the difference between an array and a `List<T>`?', 'Apa beda array dan `List<T>`?'),
    [('An array has a fixed length; a List grows with Add', 'Array punya panjang tetap; List membesar dengan Add'), ('None', 'Tidak ada'), ('A List can only hold ints', 'List hanya bisa menampung int')], 0,
    ('Both index from 0.', 'Keduanya berindeks mulai 0.')),
  Q(('What does `^1` mean in `items[^1]`?', 'Apa arti `^1` pada `items[^1]`?'),
    [('The last element', 'Elemen terakhir'), ('The first element', 'Elemen pertama'), ('Bitwise xor', 'Xor bitwise')], 0,
    ('^2 is the second to last.', '^2 adalah elemen kedua dari belakang.')),
], [
  T(('Leaderboard', 'Papan peringkat'),
    ('''
    Each line is `name score`. Print the players sorted by score from high to low; equal scores in alphabetical order. Each line is `<rank>. <name> <score>`; players with equal scores share a rank and the next rank skips accordingly (1, 2, 2, 4).
    ''', '''
    Setiap baris berisi `nama skor`. Cetak pemain yang diurutkan berdasarkan skor dari tinggi ke rendah; skor yang sama diurutkan menurut abjad. Setiap baris berbentuk `<peringkat>. <nama> <skor>`; pemain dengan skor sama berbagi peringkat dan peringkat berikutnya melompat sesuai jumlahnya (1, 2, 2, 4).
    '''),
    '''
    var players = new List<(string Name, int Score)>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        players.Add((p[0], int.Parse(p[1])));
    }
    @TODO@
    ''',
    '''
    var players = new List<(string Name, int Score)>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        players.Add((p[0], int.Parse(p[1])));
    }
    players.Sort((x, y) => x.Score != y.Score
        ? y.Score.CompareTo(x.Score)
        : string.CompareOrdinal(x.Name, y.Name));
    int rank = 0;
    for (int i = 0; i < players.Count; i++)
    {
        if (i == 0 || players[i].Score != players[i - 1].Score)
            rank = i + 1;
        Console.WriteLine($"{rank}. {players[i].Name} {players[i].Score}");
    }
    ''',
    ct('collections', 0),
    ('''
    **Theory.** `List<T>.Sort` takes a comparison that returns a negative number, zero or a positive number. Comparing `y` to `x` reverses the order for scores; names break ties. A rank changes only when the score changes, and then it jumps to the position `i + 1`, which skips the shared places.

    **Practice.** A list of named tuples (`(string Name, int Score)`) holds pairs without declaring a class.
    ''', '''
    **Teori.** `List<T>.Sort` menerima perbandingan yang mengembalikan bilangan negatif, nol, atau positif. Membandingkan `y` dengan `x` membalik urutan untuk skor; nama memutus seri. Peringkat hanya berubah ketika skornya berubah, lalu ia melompat ke posisi `i + 1`, yang melewati tempat yang dipakai bersama.

    **Praktik.** List berisi tuple bernama (`(string Name, int Score)`) menyimpan pasangan tanpa perlu mendeklarasikan class.
    ''')),
  T(('Rotate and window', 'Rotasi dan jendela'),
    ('''
    The first line has integers; the second has `k`. Print the list rotated left by `k` positions (k may exceed the length), then the largest sum of 3 consecutive numbers in the **original** list, or `too short` if it has fewer than 3. Print the list as space-separated numbers.
    ''', '''
    Baris pertama berisi bilangan bulat; baris kedua berisi `k`. Cetak list yang dirotasi ke kiri sebanyak `k` posisi (k boleh melebihi panjangnya), lalu jumlah terbesar dari 3 bilangan berurutan di list **asli**, atau `too short` jika isinya kurang dari 3. Cetak list sebagai bilangan yang dipisah spasi.
    '''),
    '''
    int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
    int k = int.Parse(Console.ReadLine()!);
    @TODO@
    ''',
    '''
    int[] nums = Console.ReadLine()!.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(int.Parse).ToArray();
    int k = int.Parse(Console.ReadLine()!);
    int n = nums.Length;
    int shift = n == 0 ? 0 : k % n;
    int[] rotated = [.. nums[shift..], .. nums[..shift]];
    Console.WriteLine(string.Join(" ", rotated));
    if (n < 3)
    {
        Console.WriteLine("too short");
    }
    else
    {
        int window = nums[0] + nums[1] + nums[2];
        int best = window;
        for (int i = 3; i < n; i++)
        {
            window += nums[i] - nums[i - 3];
            best = Math.Max(best, window);
        }
        Console.WriteLine(best);
    }
    ''',
    ct('collections', 1),
    ('''
    **Theory.** `k % n` removes full turns, so rotating by 5 on 2 items is the same as rotating by 1. Ranges slice an array (`nums[shift..]` is from `shift` to the end) and a collection expression with spreads (`[.. a, .. b]`) joins the two parts into a new array, leaving `nums` unchanged. The sliding window adds the new number and removes the one that left, so each step is O(1).

    **Practice.** Starting `best` from the first window, not from 0, handles lists of only negative numbers.
    ''', '''
    **Teori.** `k % n` membuang putaran penuh, jadi rotasi 5 pada 2 item sama dengan rotasi 1. Range memotong array (`nums[shift..]` dari `shift` sampai akhir) dan collection expression dengan spread (`[.. a, .. b]`) menggabungkan kedua bagian menjadi array baru, tanpa mengubah `nums`. Jendela geser menambahkan bilangan baru dan membuang yang keluar, jadi setiap langkah O(1).

    **Praktik.** Memulai `best` dari jendela pertama, bukan dari 0, menangani list yang isinya bilangan negatif semua.
    ''')),
])

exam(L, 'maps-sets', [
  Q(('What does `dict["x"]` do when the key is missing?', 'Apa yang dilakukan `dict["x"]` ketika key-nya tidak ada?'),
    [('Throws KeyNotFoundException', 'Melempar KeyNotFoundException'), ('Returns the default value', 'Mengembalikan nilai bawaan'), ('Adds the key', 'Menambahkan key-nya')], 0,
    ('Use TryGetValue or GetValueOrDefault.', 'Pakai TryGetValue atau GetValueOrDefault.')),
  Q(('What does `set.Add(x)` return when x is already in a HashSet?', 'Apa yang dikembalikan `set.Add(x)` ketika x sudah ada di HashSet?'),
    [('false', 'false'), ('true', 'true'), ('It throws', 'Ia melempar exception')], 0,
    ('Dictionary.Add would throw for a duplicate key.', 'Dictionary.Add akan melempar untuk key ganda.')),
  Q(('Which collection keeps its keys sorted?', 'Koleksi mana yang menjaga key-nya tetap terurut?'),
    [('SortedDictionary', 'SortedDictionary'), ('Dictionary', 'Dictionary'), ('HashSet', 'HashSet')], 0,
    ('Dictionary order is not guaranteed.', 'Urutan Dictionary tidak dijamin.')),
], [
  T(('Word frequency', 'Frekuensi kata'),
    ('''
    Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.
    ''', '''
    Baca seluruh teks. Hitung kata tanpa membedakan huruf besar/kecil, dengan kata adalah deretan huruf ASCII (karakter lain memisahkan kata). Cetak 3 kata paling sering sebagai `<kata> <jumlah>` dalam huruf kecil, seri diurutkan menurut abjad. Cetak lebih sedikit jika kata yang berbeda lebih sedikit.
    '''),
    '''
    string text = Console.In.ReadToEnd();
    var counts = new Dictionary<string, int>();
    @TODO@
    ''',
    '''
    string text = Console.In.ReadToEnd();
    var counts = new Dictionary<string, int>();
    var word = new StringBuilder();
    foreach (char c in text + " ")
    {
        if (char.IsAsciiLetter(c))
        {
            word.Append(char.ToLowerInvariant(c));
        }
        else if (word.Length > 0)
        {
            string w = word.ToString();
            counts[w] = counts.GetValueOrDefault(w) + 1;
            word.Clear();
        }
    }
    var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Take(3);
    foreach (var (w, n) in top)
        Console.WriteLine($"{w} {n}");
    ''',
    ct('maps-sets', 0),
    ('''
    **Theory.** `counts[w] = counts.GetValueOrDefault(w) + 1` reads 0 for a new word and stores the increment, all without a separate `ContainsKey`. `OrderByDescending(...).ThenBy(...)` sorts by count, then by word; `Take(3)` stops after three. Appending a space to the text makes the last word end like the others.

    **Practice.** `StringComparer.Ordinal` compares by character codes, which gives plain alphabetical order for lower-case ASCII on every machine, and a `KeyValuePair` can be deconstructed into `(w, n)` in `foreach`.
    ''', '''
    **Teori.** `counts[w] = counts.GetValueOrDefault(w) + 1` membaca 0 untuk kata baru lalu menyimpan hasil tambahannya, tanpa `ContainsKey` terpisah. `OrderByDescending(...).ThenBy(...)` mengurutkan berdasarkan jumlah, lalu berdasarkan kata; `Take(3)` berhenti setelah tiga. Menambahkan spasi di akhir teks membuat kata terakhir berakhir seperti kata lainnya.

    **Praktik.** `StringComparer.Ordinal` membandingkan berdasarkan kode karakter, yang memberi urutan abjad biasa untuk huruf kecil ASCII di setiap mesin, dan `KeyValuePair` bisa diurai menjadi `(w, n)` di `foreach`.
    ''')),
  T(('Class overlap', 'Irisan kelas'),
    ('''
    The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `HashSet<string>` and its set operations.
    ''', '''
    Baris pertama berisi daftar siswa kelas A, baris kedua kelas B (nama dipisah spasi; sebuah baris boleh kosong; nama boleh berulang). Cetak `both: …`, `only A: …`, `only B: …`, masing-masing dengan nama terurut dan dipisah `, `, atau `-` jika kosong. Pakai `HashSet<string>` dan operasi himpunannya.
    '''),
    '''
    static HashSet<string> ReadSet() =>
        new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

    HashSet<string> a = ReadSet();
    HashSet<string> b = ReadSet();
    @TODO@
    ''',
    '''
    static HashSet<string> ReadSet() =>
        new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

    static string Show(IEnumerable<string> names)
    {
        var sorted = names.OrderBy(n => n, StringComparer.Ordinal).ToList();
        return sorted.Count == 0 ? "-" : string.Join(", ", sorted);
    }

    HashSet<string> a = ReadSet();
    HashSet<string> b = ReadSet();
    var both = new HashSet<string>(a);
    both.IntersectWith(b);
    var onlyA = new HashSet<string>(a);
    onlyA.ExceptWith(b);
    var onlyB = new HashSet<string>(b);
    onlyB.ExceptWith(a);
    Console.WriteLine($"both: {Show(both)}");
    Console.WriteLine($"only A: {Show(onlyA)}");
    Console.WriteLine($"only B: {Show(onlyB)}");
    ''',
    ct('maps-sets', 1),
    ('''
    **Theory.** A `HashSet` drops duplicates as it is built, so `x x y` becomes `{x, y}`. `IntersectWith` and `ExceptWith` change the set they are called on, so each result starts as a copy (`new HashSet<string>(a)`) to keep `a` and `b` intact. A hash set has no order, so the names are sorted only for printing.

    **Practice.** One `Show` helper handles sorting, joining and the `-` case for all three lines.
    ''', '''
    **Teori.** `HashSet` membuang duplikat saat dibangun, jadi `x x y` menjadi `{x, y}`. `IntersectWith` dan `ExceptWith` mengubah himpunan tempat ia dipanggil, jadi setiap hasil dimulai dari salinan (`new HashSet<string>(a)`) agar `a` dan `b` tetap utuh. Hash set tidak punya urutan, jadi nama diurutkan hanya saat dicetak.

    **Praktik.** Satu fungsi bantu `Show` menangani pengurutan, penggabungan, dan kasus `-` untuk ketiga baris.
    ''')),
])

exam(L, 'oop', [
  Q(('What does `public decimal Balance { get; private set; }` allow?', 'Apa yang diizinkan `public decimal Balance { get; private set; }`?'),
    [('Anyone can read it; only the class can change it', 'Siapa pun bisa membacanya; hanya class itu yang bisa mengubahnya'), ('Anyone can change it', 'Siapa pun bisa mengubahnya'), ('Nobody can read it', 'Tidak ada yang bisa membacanya')], 0,
    ('Encapsulation protects the invariants.', 'Enkapsulasi melindungi invariannya.')),
  Q(('How do two `record` instances compare with `==`?', 'Bagaimana dua instance `record` dibandingkan dengan `==`?'),
    [('By their values', 'Berdasarkan nilainya'), ('By reference', 'Berdasarkan referensi'), ('They cannot be compared', 'Tidak bisa dibandingkan')], 0,
    ('Classes compare by reference by default.', 'Class dibandingkan berdasarkan referensi secara bawaan.')),
  Q(('Which keyword lets a subclass replace a base method?', 'Kata kunci mana yang membuat subclass bisa mengganti method induk?'),
    [('virtual in the base and override in the subclass', 'virtual di induk dan override di subclass'), ('new in both', 'new di keduanya'), ('static', 'static')], 0,
    ('Methods are not virtual by default.', 'Method tidak virtual secara bawaan.')),
], [
  T(('Bank account', 'Rekening bank'),
    ('''
    Write `class Account` with a constructor taking the owner, read-only properties `Owner` and `Balance` (balance changes only inside the class), `void Deposit(long amount)` and `bool Withdraw(long amount)` (returns false and changes nothing when funds are short). The first input line is the owner; each later line is `deposit N` or `withdraw N`. Print `ok <balance>` after each successful command or `error: insufficient funds (<balance>)`. Finish with `<owner>: <balance>`.
    ''', '''
    Tulis `class Account` dengan constructor yang menerima pemilik, property hanya-baca `Owner` dan `Balance` (saldo hanya berubah di dalam class), `void Deposit(long amount)`, dan `bool Withdraw(long amount)` (mengembalikan false dan tidak mengubah apa pun jika dana kurang). Baris input pertama adalah pemilik; baris berikutnya berisi `deposit N` atau `withdraw N`. Cetak `ok <saldo>` setelah setiap perintah yang berhasil atau `error: insufficient funds (<saldo>)`. Akhiri dengan `<pemilik>: <saldo>`.
    '''),
    '''
    var account = new Account(Console.ReadLine()!);
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        long amount = long.Parse(p[1]);
    }
    Console.WriteLine($"{account.Owner}: {account.Balance}");

    class Account
    {
        @TODO@
        public Account(string owner) => Owner = owner;
        public string Owner { get; }
        public long Balance { get; }
    }
    ''',
    '''
    var account = new Account(Console.ReadLine()!);
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        long amount = long.Parse(p[1]);
        bool ok = true;
        if (p[0] == "deposit")
            account.Deposit(amount);
        else
            ok = account.Withdraw(amount);
        Console.WriteLine(ok ? $"ok {account.Balance}" : $"error: insufficient funds ({account.Balance})");
    }
    Console.WriteLine($"{account.Owner}: {account.Balance}");

    class Account
    {
        public Account(string owner) => Owner = owner;
        public string Owner { get; }
        public long Balance { get; private set; }

        public void Deposit(long amount) => Balance += amount;

        public bool Withdraw(long amount)
        {
            if (amount > Balance)
                return false;
            Balance -= amount;
            return true;
        }
    }
    ''',
    ct('oop', 0),
    ('''
    **Theory.** `Owner { get; }` can only be set in the constructor, and `Balance { get; private set; }` can be read by anyone but changed only by the class's own methods. That is encapsulation: the only way to lower the balance is `Withdraw`, which refuses to go below zero, so no caller can break that rule.

    **Practice.** Returning `bool` from `Withdraw` lets the caller decide what to print; the class does not write to the console itself.
    ''', '''
    **Teori.** `Owner { get; }` hanya bisa diatur di constructor, dan `Balance { get; private set; }` bisa dibaca siapa pun tetapi hanya bisa diubah oleh method class itu sendiri. Itulah enkapsulasi: satu-satunya cara menurunkan saldo adalah `Withdraw`, yang menolak turun di bawah nol, jadi tidak ada pemanggil yang bisa melanggar aturan itu.

    **Praktik.** Mengembalikan `bool` dari `Withdraw` membuat pemanggil yang memutuskan apa yang dicetak; class-nya tidak menulis ke konsol sendiri.
    ''')),
  T(('Money type', 'Tipe uang'),
    ('''
    Write `readonly record struct Money(long Amount) : IComparable<Money>` with `operator +`, `operator *` by an `int`, `CompareTo`, and a `ToString()` that returns `Rp` followed by the amount with `.` every three digits (`Rp1.250.000`). Each input line is `price qty`; print `<qty> x <price> = <line total>` using `Money`, then `total <sum>` and `max <largest line>`.
    ''', '''
    Tulis `readonly record struct Money(long Amount) : IComparable<Money>` dengan `operator +`, `operator *` dengan `int`, `CompareTo`, dan `ToString()` yang mengembalikan `Rp` diikuti jumlahnya dengan `.` setiap tiga digit (`Rp1.250.000`). Setiap baris input berisi `harga jumlah`; cetak `<jumlah> x <harga> = <total baris>` memakai `Money`, lalu `total <jumlah semua>` dan `max <baris terbesar>`.
    '''),
    '''
    var lines = new List<Money>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        var price = new Money(long.Parse(p[0]));
        int qty = int.Parse(p[1]);
    }

    readonly record struct Money(long Amount)
    {
        @TODO@
    }
    ''',
    '''
    var lines = new List<Money>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        var price = new Money(long.Parse(p[0]));
        int qty = int.Parse(p[1]);
        Money total = price * qty;
        lines.Add(total);
        Console.WriteLine($"{qty} x {price} = {total}");
    }
    Money sum = new(0);
    foreach (Money m in lines)
        sum += m;
    Console.WriteLine($"total {sum}");
    Console.WriteLine($"max {lines.Max()}");

    readonly record struct Money(long Amount) : IComparable<Money>
    {
        public static Money operator +(Money a, Money b) => new(a.Amount + b.Amount);
        public static Money operator *(Money a, int n) => new(a.Amount * n);
        public int CompareTo(Money other) => Amount.CompareTo(other.Amount);
        public override string ToString() => "Rp" + Amount.ToString("N0").Replace(',', '.');
    }
    ''',
    ct('oop', 1),
    ('''
    **Theory.** A `record struct` is a value type with value equality and a generated constructor; `readonly` makes every field immutable, so `+` and `*` return new values. Operators are `public static` methods named `operator +`. Implementing `IComparable<Money>` is what lets `Max()` find the largest line, and overriding `ToString()` is what string interpolation calls.

    **Practice.** `ToString("N0")` inserts group separators for the invariant culture (`1,250,000`); replacing `,` with `.` gives the Indonesian style.
    ''', '''
    **Teori.** `record struct` adalah tipe nilai dengan kesetaraan berdasarkan nilai dan constructor yang dibuatkan; `readonly` membuat setiap field immutable, jadi `+` dan `*` mengembalikan nilai baru. Operator adalah method `public static` bernama `operator +`. Mengimplementasikan `IComparable<Money>` itulah yang membuat `Max()` bisa menemukan baris terbesar, dan meng-override `ToString()` itulah yang dipanggil string interpolasi.

    **Praktik.** `ToString("N0")` menyisipkan pemisah ribuan untuk invariant culture (`1,250,000`); mengganti `,` dengan `.` memberi gaya Indonesia.
    ''')),
])

exam(L, 'interfaces', [
  Q(('Can a class implement several interfaces?', 'Bisakah sebuah class mengimplementasikan beberapa interface?'),
    [('Yes, but it can inherit from only one class', 'Ya, tetapi ia hanya bisa mewarisi satu class'), ('No, only one', 'Tidak, hanya satu'), ('Only abstract classes can', 'Hanya class abstrak yang bisa')], 0,
    ('class Food : Item, IPriced, IComparable<Food>', 'class Food : Item, IPriced, IComparable<Food>')),
  Q(('What does `where T : IComparable<T>` do?', 'Apa yang dilakukan `where T : IComparable<T>`?'),
    [('Allows only types that can compare themselves, so CompareTo can be called', 'Hanya mengizinkan tipe yang bisa membandingkan dirinya, sehingga CompareTo bisa dipanggil'), ('Converts T to int', 'Mengubah T menjadi int'), ('Nothing at compile time', 'Tidak ada saat kompilasi')], 0,
    ('Constraints are checked by the compiler.', 'Constraint diperiksa oleh compiler.')),
  Q(('What is an extension method?', 'Apa itu extension method?'),
    [('A static method with `this` on its first parameter, called like an instance method', 'Method statis dengan `this` pada parameter pertamanya, dipanggil seperti method instance'), ('A method added at run time', 'Method yang ditambahkan saat berjalan'), ('A virtual method', 'Method virtual')], 0,
    ('LINQ is built from extension methods.', 'LINQ dibangun dari extension method.')),
], [
  T(('Priced items', 'Barang berharga'),
    ('''
    Write `interface IPriced` with properties `long Price` and `string Label`, and an extension method `string Line(this IPriced item)` returning `<label>: <price>`. Implement it in `Food` (label is the name) and `Ticket` (label `<event> x<seats>`, price seats × each). Input lines are `food NAME PRICE` or `ticket EVENT SEATS EACH`. Store them in a `List<IPriced>`, print each `Line()`, then `total <sum>`.
    ''', '''
    Tulis `interface IPriced` dengan property `long Price` dan `string Label`, serta extension method `string Line(this IPriced item)` yang mengembalikan `<label>: <harga>`. Implementasikan di `Food` (label adalah namanya) dan `Ticket` (label `<acara> x<kursi>`, harga kursi × harga satuan). Baris input berisi `food NAMA HARGA` atau `ticket ACARA KURSI SATUAN`. Simpan di `List<IPriced>`, cetak setiap `Line()`, lalu `total <jumlah>`.
    '''),
    '''
    var items = new List<IPriced>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
    }

    interface IPriced
    {
        @TODO@
    }
    ''',
    '''
    var items = new List<IPriced>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        items.Add(p[0] == "food"
            ? new Food(p[1], long.Parse(p[2]))
            : new Ticket(p[1], int.Parse(p[2]), long.Parse(p[3])));
    }
    foreach (IPriced item in items)
        Console.WriteLine(item.Line());
    Console.WriteLine($"total {items.Sum(i => i.Price)}");

    interface IPriced
    {
        long Price { get; }
        string Label { get; }
    }

    record Food(string Name, long Price) : IPriced
    {
        public string Label => Name;
    }

    record Ticket(string Event, int Seats, long Each) : IPriced
    {
        public long Price => Seats * Each;
        public string Label => $"{Event} x{Seats}";
    }

    static class PricedExtensions
    {
        public static string Line(this IPriced item) => $"{item.Label}: {item.Price}";
    }
    ''',
    ct('interfaces', 0),
    ('''
    **Theory.** An interface lists what a type can do without saying how. `Food` gets `Price` from its positional parameter, while `Ticket` computes it; code that holds a `List<IPriced>` treats both the same. The extension method adds `Line()` to every `IPriced` in one place, without a base class.

    **Practice.** `items.Sum(i => i.Price)` works on the interface, so new kinds of item are totalled without changing this line.
    ''', '''
    **Teori.** Interface mendaftar apa yang bisa dilakukan sebuah tipe tanpa menyebut caranya. `Food` mendapat `Price` dari parameter posisionalnya, sedangkan `Ticket` menghitungnya; kode yang memegang `List<IPriced>` memperlakukan keduanya sama. Extension method menambahkan `Line()` ke setiap `IPriced` di satu tempat, tanpa class induk.

    **Praktik.** `items.Sum(i => i.Price)` bekerja pada interface, jadi jenis barang baru ikut dijumlahkan tanpa mengubah baris ini.
    ''')),
  T(('Generic largest', 'Terbesar generik'),
    ('''
    Write the generic `static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>`, which sets `largest` to the largest element (the first one on ties) and returns `false` for an empty list. The input has three lines: integers, then decimals (with `.`), then words (any may be empty). Words compare by character code. Print `largest: <value>` or `largest: none` for each line.
    ''', '''
    Tulis fungsi generik `static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>` yang mengisi `largest` dengan elemen terbesar (yang pertama jika seri) dan mengembalikan `false` untuk list kosong. Input terdiri dari tiga baris: bilangan bulat, lalu bilangan desimal (dengan `.`), lalu kata (setiap baris boleh kosong). Kata dibandingkan berdasarkan kode karakter. Cetak `largest: <nilai>` atau `largest: none` untuk setiap baris.
    '''),
    '''
    using System.Globalization;

    static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
    {
        @TODO@
        largest = default!;
        return false;
    }

    static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();
    ''',
    '''
    using System.Globalization;

    static bool TryLargest<T>(List<T> items, out T largest) where T : IComparable<T>
    {
        largest = default!;
        if (items.Count == 0)
            return false;
        largest = items[0];
        foreach (T item in items)
            if (item.CompareTo(largest) > 0)
                largest = item;
        return true;
    }

    static void Show<T>(List<T> items) where T : IComparable<T> =>
        Console.WriteLine(TryLargest(items, out T best) ? $"largest: {best}" : "largest: none");

    static List<string> Words() => (Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries).ToList();

    Show(Words().Select(int.Parse).ToList());
    Show(Words().Select(w => double.Parse(w, CultureInfo.InvariantCulture)).ToList());
    Show(Words().Select(w => new OrdinalString(w)).ToList());

    readonly record struct OrdinalString(string Value) : IComparable<OrdinalString>
    {
        public int CompareTo(OrdinalString other) => string.CompareOrdinal(Value, other.Value);
        public override string ToString() => Value;
    }
    ''',
    [ct('interfaces', 1)[0], ct('interfaces', 1)[1], ('\n2.75 2.5\nAda ada Zed\n', 'largest: none\nlargest: 2.75\nlargest: ada\n')],
    ('''
    **Theory.** The constraint `where T : IComparable<T>` is what allows `item.CompareTo(largest)` inside the generic method; `int`, `double` and `string` all implement it. Using `> 0` keeps the first element on ties. `string.CompareTo` follows the current culture, which can put `ada` before `Ada`; wrapping the word in a small type whose `CompareTo` calls `string.CompareOrdinal` makes the order the same on every machine.

    **Practice.** The `TryX(..., out T value)` pattern returns success as `bool` and works for value types, where `null` is not available. `CultureInfo.InvariantCulture` makes `2.75` parse the same on a machine set to a culture that uses `,` for decimals.
    ''', '''
    **Teori.** Constraint `where T : IComparable<T>` itulah yang mengizinkan `item.CompareTo(largest)` di dalam method generik; `int`, `double`, dan `string` semuanya mengimplementasikannya. Memakai `> 0` mempertahankan elemen pertama jika seri. `string.CompareTo` mengikuti culture yang aktif, yang bisa menaruh `ada` sebelum `Ada`; membungkus kata dalam tipe kecil yang `CompareTo`-nya memanggil `string.CompareOrdinal` membuat urutannya sama di setiap mesin.

    **Praktik.** Pola `TryX(..., out T value)` mengembalikan keberhasilan sebagai `bool` dan bekerja untuk tipe nilai, yang tidak punya `null`. `CultureInfo.InvariantCulture` membuat `2.75` di-parse sama di mesin yang culture-nya memakai `,` untuk desimal.
    ''')),
])
