import sys; sys.path.insert(0, 'tools/content')
from gen import *
from ctests import ct
L = 'csharp'

exam(L, 'memory', [
  Q(('After `var b = a;` where a is a `List<int>`, what does `b.Add(1)` change?', 'Setelah `var b = a;` dengan a sebuah `List<int>`, apa yang diubah `b.Add(1)`?'),
    [('The one list both variables refer to', 'Satu list yang dirujuk kedua variabel'), ('Only b', 'Hanya b'), ('Nothing', 'Tidak ada')], 0,
    ('Assignment copies the reference.', 'Assignment menyalin referensinya.')),
  Q(('When is an object\'s memory freed in .NET?', 'Kapan memori sebuah objek dibebaskan di .NET?'),
    [('Some time after nothing references it, by the garbage collector', 'Beberapa saat setelah tidak ada yang merujuknya, oleh garbage collector'), ('When you call delete', 'Saat kamu memanggil delete'), ('At the end of the method', 'Di akhir method')], 0,
    ('Dispose is for other resources, not memory.', 'Dispose untuk sumber daya lain, bukan memori.')),
  Q(('What does assigning a `struct` variable copy?', 'Apa yang disalin ketika memberikan variabel `struct`?'),
    [('All of its fields', 'Semua field-nya'), ('A reference', 'Sebuah referensi'), ('Nothing', 'Tidak ada')], 0,
    ('Structs are value types.', 'Struct adalah tipe nilai.')),
], [
  T(('Linked stack', 'Stack berantai'),
    ('''
    Implement a stack of ints as a linked list: `class Node(int value, Node? next)` with read-only properties, and a class `LinkedStack` holding the top node and a count. Provide `Push`, `int? Pop()`, `int? Peek()` and `Count`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <count>`. Do not use the built-in `Stack<T>`.
    ''', '''
    Implementasikan stack berisi int sebagai linked list: `class Node(int value, Node? next)` dengan property hanya-baca, dan class `LinkedStack` yang memegang node teratas dan jumlahnya. Sediakan `Push`, `int? Pop()`, `int? Peek()`, dan `Count`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <jumlah>`. Jangan memakai `Stack<T>` bawaan.
    '''),
    '''
    var stack = new LinkedStack();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
    }
    Console.WriteLine($"left {stack.Count}");

    class Node(int value, Node? next)
    {
        public int Value { get; } = value;
        public Node? Next { get; } = next;
    }

    class LinkedStack
    {
        @TODO@
        public int Count { get; private set; }
    }
    ''',
    '''
    var stack = new LinkedStack();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        switch (p[0])
        {
            case "push":
                stack.Push(int.Parse(p[1]));
                break;
            case "pop":
                Console.WriteLine(stack.Pop() is int popped ? $"popped {popped}" : "empty");
                break;
            default:
                Console.WriteLine(stack.Peek() is int peeked ? $"peeked {peeked}" : "empty");
                break;
        }
    }
    Console.WriteLine($"left {stack.Count}");

    class Node(int value, Node? next)
    {
        public int Value { get; } = value;
        public Node? Next { get; } = next;
    }

    class LinkedStack
    {
        private Node? _top;
        public int Count { get; private set; }

        public void Push(int value)
        {
            _top = new Node(value, _top);
            Count++;
        }

        public int? Pop()
        {
            if (_top is null)
                return null;
            int value = _top.Value;
            _top = _top.Next;
            Count--;
            return value;
        }

        public int? Peek() => _top?.Value;
    }
    ''',
    ct('memory', 0),
    ('''
    **Theory.** Each `Node` holds a **reference** to the next one, so the stack is a chain of objects on the heap. Pushing creates a node pointing at the old top; popping moves `_top` to `_top.Next`. The popped node is no longer referenced, so the garbage collector frees it later; there is no `delete`.

    **Practice.** `int?` (a nullable value type) says "maybe no value" without a magic number, and `_top?.Value` gives `null` for an empty stack in one expression.
    ''', '''
    **Teori.** Setiap `Node` menyimpan **referensi** ke node berikutnya, jadi stack-nya adalah rantai objek di heap. Push membuat node yang menunjuk ke puncak lama; pop memindahkan `_top` ke `_top.Next`. Node yang di-pop tidak dirujuk lagi, jadi garbage collector membebaskannya nanti; tidak ada `delete`.

    **Praktik.** `int?` (tipe nilai nullable) menyatakan "mungkin tidak ada nilai" tanpa bilangan ajaib, dan `_top?.Value` memberi `null` untuk stack kosong dalam satu ekspresi.
    ''')),
  T(('Shared playlist', 'Playlist bersama'),
    ('''
    Two users share one playlist: `userA` and `userB` are two variables that refer to the same `List<string>`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <True|False>` from `ReferenceEquals(userA, userB)`.
    ''', '''
    Dua pengguna berbagi satu playlist: `userA` dan `userB` adalah dua variabel yang merujuk ke `List<string>` yang sama. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <True|False>` dari `ReferenceEquals(userA, userB)`.
    '''),
    '''
    var userA = new List<string>();
    var userB = userA;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ', 3);
        List<string> playlist = p[0] == "a" ? userA : userB;
        @TODO@
    }
    Console.WriteLine($"same {ReferenceEquals(userA, userB)}");
    ''',
    '''
    var userA = new List<string>();
    var userB = userA;
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ', 3);
        List<string> playlist = p[0] == "a" ? userA : userB;
        switch (p[1])
        {
            case "add":
                playlist.Add(p[2]);
                break;
            case "remove":
                if (!playlist.Remove(p[2]))
                    Console.WriteLine("not found");
                break;
            default:
                Console.WriteLine($"{p[0]}: {(playlist.Count == 0 ? "empty" : string.Join(", ", playlist))}");
                break;
        }
    }
    Console.WriteLine($"same {ReferenceEquals(userA, userB)}");
    ''',
    ct('memory', 1, fix=lambda o: o.replace('owners 3', 'same True')),
    ('''
    **Theory.** `var userB = userA;` copies the reference, not the list, so a song added through `b` is visible through `a`. That sharing is often exactly what you want; when it is not, copy with `new List<string>(userA)`. `List<T>.Remove` removes the first match and returns `false` when there was none.

    **Practice.** `Split(' ', 3)` stops after three pieces, so a song title with spaces stays in one piece.
    ''', '''
    **Teori.** `var userB = userA;` menyalin referensinya, bukan list-nya, jadi lagu yang ditambah lewat `b` terlihat lewat `a`. Berbagi seperti itu sering kali memang yang diinginkan; jika tidak, salin dengan `new List<string>(userA)`. `List<T>.Remove` menghapus kecocokan pertama dan mengembalikan `false` jika tidak ada.

    **Praktik.** `Split(' ', 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
    ''')),
])

exam(L, 'concurrency', [
  Q(('Does `await` block the thread while it waits?', 'Apakah `await` memblokir thread selama menunggu?'),
    [('No, the method pauses and the thread is free', 'Tidak, method-nya berhenti sejenak dan thread-nya bebas'), ('Yes', 'Ya'), ('Only on the UI thread', 'Hanya di thread UI')], 0,
    ('.Result and .Wait() do block.', '.Result dan .Wait() memang memblokir.')),
  Q(('Why use `Interlocked.Increment(ref count)` instead of `count++` from several threads?', 'Mengapa memakai `Interlocked.Increment(ref count)` alih-alih `count++` dari beberapa thread?'),
    [('count++ is read, add, write and updates can be lost', 'count++ terdiri dari baca, tambah, tulis dan pembaruan bisa hilang'), ('It is shorter', 'Lebih pendek'), ('count++ does not compile', 'count++ tidak bisa dikompilasi')], 0,
    ('Interlocked makes the update atomic.', 'Interlocked membuat pembaruannya atomik.')),
  Q(('What does a method with `yield return` produce?', 'Apa yang dihasilkan method dengan `yield return`?'),
    [('A sequence computed lazily, pausing between values', 'Deret yang dihitung malas, berhenti sejenak di antara nilai'), ('A thread', 'Sebuah thread'), ('A Task', 'Sebuah Task')], 0,
    ('Locals survive between values.', 'Variabel lokal bertahan di antara nilai.')),
], [
  T(('Round-robin scheduler', 'Penjadwal round-robin'),
    ('''
    Simulate cooperative tasks with iterators. Each input line is `name work`. Write `static IEnumerable<string> Job(string name, int work)` that, for each slice of at most 3 units, yields `<name> ran <units>, <left> left`. The scheduler advances every unfinished job once per round, in input order, and prints what it yields; when a job has no more slices, print `<name> finished at round <r>` in that same round (right after its last slice). Finish with `rounds <r>`.
    ''', '''
    Simulasikan task kooperatif dengan iterator. Setiap baris input berisi `nama kerja`. Tulis `static IEnumerable<string> Job(string name, int work)` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `<nama> ran <unit>, <sisa> left`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak apa yang dihasilkannya; ketika sebuah job tidak punya potongan lagi, cetak `<nama> finished at round <r>` di ronde yang sama (tepat setelah potongan terakhirnya). Akhiri dengan `rounds <r>`.
    '''),
    '''
    static IEnumerable<string> Job(string name, int work)
    {
        @TODO@
        yield break;
    }

    var jobs = new List<(string Name, int Work)>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        jobs.Add((p[0], int.Parse(p[1])));
    }
    int round = 0;
    Console.WriteLine($"rounds {round}");
    ''',
    '''
    static IEnumerable<string> Job(string name, int work)
    {
        while (work > 0)
        {
            int slice = Math.Min(3, work);
            work -= slice;
            yield return $"{name} ran {slice}, {work} left";
        }
    }

    var jobs = new List<(string Name, int Work)>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        jobs.Add((p[0], int.Parse(p[1])));
    }
    var running = jobs.Select(j => (j.Name, Steps: Job(j.Name, j.Work).GetEnumerator(), Left: j.Work)).ToList();
    int round = 0;
    while (running.Count > 0)
    {
        round++;
        foreach (var job in running.ToList())
        {
            if (job.Steps.MoveNext())
                Console.WriteLine(job.Steps.Current);
            if (!job.Steps.Current.EndsWith(" 0 left"))
                continue;
            Console.WriteLine($"{job.Name} finished at round {round}");
            running.Remove(job);
        }
    }
    Console.WriteLine($"rounds {round}");
    ''',
    ct('concurrency', 0),
    ('''
    **Theory.** A method with `yield return` becomes a state machine: each `MoveNext()` runs it until the next `yield`, then it pauses with `work` remembered. Advancing several iterators in turn is cooperative multitasking: no threads, and each job decides where it can be paused. `async`/`await` is built on the same idea.

    **Practice.** The scheduler loops over `running.ToList()`, a copy, so it can remove finished jobs from `running` during the round.
    ''', '''
    **Teori.** Method dengan `yield return` menjadi state machine: setiap `MoveNext()` menjalankannya sampai `yield` berikutnya, lalu ia berhenti sejenak dengan `work` tetap diingat. Memajukan beberapa iterator secara bergiliran adalah multitasking kooperatif: tanpa thread, dan setiap job yang menentukan di mana ia boleh dijeda. `async`/`await` dibangun di atas gagasan yang sama.

    **Praktik.** Penjadwal melakukan loop atas `running.ToList()`, sebuah salinan, sehingga ia bisa menghapus job yang selesai dari `running` di tengah ronde.
    ''')),
  T(('Atomic counters', 'Penghitung atomik'),
    ('''
    A server counts visits in an `int[]` with one slot per page in a fixed list: `/home`, `/shop`, `/cart`, `/help`. Each input line is a path; increment its slot with `Interlocked.Increment` and print `<path> #<n>` with the page's new count, or `<path> 404` for unknown paths. Then print each page with a non-zero count as `<path> <count>` in list order, and `total <sum>`.
    ''', '''
    Sebuah server menghitung kunjungan dalam `int[]` dengan satu slot per halaman dari daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris input berisi sebuah path; tambah slot-nya dengan `Interlocked.Increment` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.
    '''),
    '''
    string[] pages = { "/home", "/shop", "/cart", "/help" };
    int[] visits = new int[pages.Length];
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        @TODO@
    }
    ''',
    '''
    string[] pages = { "/home", "/shop", "/cart", "/help" };
    int[] visits = new int[pages.Length];
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        int i = Array.IndexOf(pages, line);
        if (i < 0)
        {
            Console.WriteLine($"{line} 404");
            continue;
        }
        int n = Interlocked.Increment(ref visits[i]);
        Console.WriteLine($"{line} #{n}");
    }
    for (int i = 0; i < pages.Length; i++)
        if (visits[i] > 0)
            Console.WriteLine($"{pages[i]} {visits[i]}");
    Console.WriteLine($"total {visits.Sum()}");
    ''',
    ct('concurrency', 1),
    ('''
    **Theory.** `Interlocked.Increment(ref visits[i])` adds one as a single atomic step and returns the **new** value, so two requests on different threads can never both read 1 and write 2. Using the returned value, rather than reading `visits[i]` again, gives each request its own number even under contention. A `ref` to an array element points at that slot.

    **Practice.** `Array.IndexOf` returns `-1` for an unknown path, which makes the 404 case one comparison.
    ''', '''
    **Teori.** `Interlocked.Increment(ref visits[i])` menambah satu sebagai satu langkah atomik dan mengembalikan nilai **baru**, jadi dua permintaan di thread berbeda tidak akan sama-sama membaca 1 lalu menulis 2. Memakai nilai yang dikembalikan, alih-alih membaca `visits[i]` lagi, memberi setiap permintaan nomornya sendiri bahkan ketika berebut. `ref` ke elemen array menunjuk ke slot itu.

    **Praktik.** `Array.IndexOf` mengembalikan `-1` untuk path yang tidak dikenal, sehingga kasus 404 cukup satu perbandingan.
    ''')),
])

exam(L, 'testing', [
  Q(('In xUnit, what is the order of arguments to `Assert.Equal`?', 'Di xUnit, bagaimana urutan argumen `Assert.Equal`?'),
    [('Expected first, then actual', 'Harapan dulu, lalu hasil'), ('Actual first', 'Hasil dulu'), ('It does not matter for the message', 'Tidak berpengaruh pada pesannya')], 0,
    ('Swapping them makes failure messages misleading.', 'Menukarnya membuat pesan kegagalan menyesatkan.')),
  Q(('What does `[Theory]` with `[InlineData(...)]` rows do?', 'Apa yang dilakukan `[Theory]` dengan baris `[InlineData(...)]`?'),
    [('Runs one test method once per row of data', 'Menjalankan satu method tes sekali per baris data'), ('Skips the test', 'Melewati tesnya'), ('Runs tests in parallel only', 'Hanya menjalankan tes secara paralel')], 0,
    ('[Fact] runs once with no data.', '[Fact] berjalan sekali tanpa data.')),
  Q(('A test checks `Discount(999, 50) == 499` but the method returns 499.5 by design. What should change?', 'Sebuah tes memeriksa `Discount(999, 50) == 499` padahal method-nya sengaja mengembalikan 499.5. Apa yang harus diubah?'),
    [('The test\'s expectation', 'Harapan di tesnya'), ('The method', 'Method-nya'), ('The test runner', 'Test runner-nya')], 0,
    ('Decide from the specification, not from which side is easier to edit.', 'Putuskan dari spesifikasinya, bukan dari sisi mana yang lebih mudah diubah.')),
], [
  T(('Fix the bill splitter', 'Perbaiki pembagi tagihan'),
    ('''
    `SplitBill(total, people)` should return each person's share as a `long[]`, where the first `total % people` people pay one more so the shares add up to the total, or `null` for 0 people. The starter has a buggy version and a test runner printing `tests <passed>/<run>`. Fix the method so all tests pass. Then, for each input line `total people`, print the shares separated by spaces or `error: no people`. The runner's line must stay first.
    ''', '''
    `SplitBill(total, people)` seharusnya mengembalikan bagian setiap orang sebagai `long[]`, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki method-nya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.
    '''),
    '''
    static long[]? SplitBill(long total, int people)
    {
        @TODO@
        if (people == 0)
            return null;
        return Enumerable.Repeat(total / people, people).ToArray();
    }

    static int RunTests()
    {
        int passed = 0;
        if (SplitBill(100, 4) is { } a && a.SequenceEqual(new long[] { 25, 25, 25, 25 }))
            passed++;
        if (SplitBill(10, 3) is { } b && b.SequenceEqual(new long[] { 4, 3, 3 }))
            passed++;
        if (SplitBill(5, 0) is null)
            passed++;
        return passed;
    }

    Console.WriteLine($"tests {RunTests()}/3");
    ''',
    '''
    static long[]? SplitBill(long total, int people)
    {
        if (people == 0)
            return null;
        long baseShare = total / people;
        long extra = total % people;
        return Enumerable.Range(0, people).Select(i => i < extra ? baseShare + 1 : baseShare).ToArray();
    }

    static int RunTests()
    {
        int passed = 0;
        if (SplitBill(100, 4) is { } a && a.SequenceEqual(new long[] { 25, 25, 25, 25 }))
            passed++;
        if (SplitBill(10, 3) is { } b && b.SequenceEqual(new long[] { 4, 3, 3 }))
            passed++;
        if (SplitBill(5, 0) is null)
            passed++;
        return passed;
    }

    Console.WriteLine($"tests {RunTests()}/3");
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        long[]? shares = SplitBill(long.Parse(p[0]), int.Parse(p[1]));
        Console.WriteLine(shares is null ? "error: no people" : string.Join(" ", shares));
    }
    ''',
    ct('testing', 0),
    ('''
    **Theory.** The starter passed 2 of 3 tests: the failing case `SplitBill(10, 3)` shows that the remainder was lost (3 + 3 + 3 = 9). Spreading `total % people` extra units over the first people makes the shares add up. Running the tests before reading input means a broken method is noticed first.

    **Practice.** Arrays compare by reference with `==`, so the runner uses `SequenceEqual` to compare contents.
    ''', '''
    **Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `SplitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `total % people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. Menjalankan tes sebelum membaca input berarti method yang rusak ketahuan lebih dulu.

    **Praktik.** Array dibandingkan berdasarkan referensi dengan `==`, jadi runner memakai `SequenceEqual` untuk membandingkan isinya.
    ''')),
  T(('Check helper', 'Fungsi bantu pemeriksa'),
    ('''
    Write a generic `Check<T>(string name, T got, T want)` that prints `ok <name>` when the values are equal, or `FAIL <name>: got <got>, want <want>`, and updates passed and failed counters. Each input line is `name expression expected`, where expression is `a+b`, `a-b` or `a*b` with integers (the first may be negative). Evaluate it with `long`, call `Check`, and finish with `<passed> passed, <failed> failed`.
    ''', '''
    Tulis fungsi generik `Check<T>(string name, T got, T want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung dengan `long`, panggil `Check`, lalu akhiri dengan `<lulus> passed, <gagal> failed`.
    '''),
    '''
    int passed = 0, failed = 0;

    void Check<T>(string name, T got, T want)
    {
        @TODO@
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
    }
    Console.WriteLine($"{passed} passed, {failed} failed");
    ''',
    '''
    int passed = 0, failed = 0;

    void Check<T>(string name, T got, T want)
    {
        if (EqualityComparer<T>.Default.Equals(got, want))
        {
            passed++;
            Console.WriteLine($"ok {name}");
        }
        else
        {
            failed++;
            Console.WriteLine($"FAIL {name}: got {got}, want {want}");
        }
    }

    static long Evaluate(string expr)
    {
        int at = expr.IndexOfAny(['+', '-', '*'], 1);
        long a = long.Parse(expr[..at]);
        long b = long.Parse(expr[(at + 1)..]);
        return expr[at] switch
        {
            '+' => a + b,
            '-' => a - b,
            _ => a * b,
        };
    }

    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        string[] p = line.Split(' ');
        Check(p[0], Evaluate(p[1]), long.Parse(p[2]));
    }
    Console.WriteLine($"{passed} passed, {failed} failed");
    ''',
    ct('testing', 1),
    ('''
    **Theory.** `EqualityComparer<T>.Default.Equals` compares any `T` correctly: by value for numbers, strings and records, and through `Equals` for other types, whereas `==` is not available on an unconstrained `T`. Printing both values on failure is what makes a test useful. The local function `Check` captures `passed` and `failed`, so it can update them.

    **Practice.** Searching for the operator from index 1 (`IndexOfAny(..., 1)`) skips a leading minus sign that belongs to the first number.
    ''', '''
    **Teori.** `EqualityComparer<T>.Default.Equals` membandingkan `T` apa pun dengan benar: berdasarkan nilai untuk bilangan, string, dan record, dan lewat `Equals` untuk tipe lain, sedangkan `==` tidak tersedia untuk `T` tanpa constraint. Mencetak kedua nilai saat gagal itulah yang membuat tes berguna. Fungsi lokal `Check` menangkap `passed` dan `failed`, sehingga bisa memperbaruinya.

    **Praktik.** Mencari operator mulai dari indeks 1 (`IndexOfAny(..., 1)`) melewati tanda minus di depan yang milik bilangan pertama.
    ''')),
])

exam(L, 'idioms', [
  Q(('When is `var` a good choice?', 'Kapan `var` menjadi pilihan yang baik?'),
    [('When the type is obvious from the right-hand side', 'Ketika tipenya jelas dari sisi kanan'), ('Always, to save typing', 'Selalu, agar tidak banyak mengetik'), ('Never', 'Tidak pernah')], 0,
    ('var list = new List<int>(); is clear.', 'var list = new List<int>(); sudah jelas.')),
  Q(('What does `order with { Qty = 3 }` do?', 'Apa yang dilakukan `order with { Qty = 3 }`?'),
    [('Returns a copy of the record with Qty changed', 'Mengembalikan salinan record dengan Qty diubah'), ('Changes order in place', 'Mengubah order di tempat'), ('Compares Qty to 3', 'Membandingkan Qty dengan 3')], 0,
    ('The original is unchanged.', 'Yang asli tidak berubah.')),
  Q(('Which naming fits a private field in C#?', 'Penamaan mana yang cocok untuk field privat di C#?'),
    [('`_balance`', '`_balance`'), ('`Balance`', '`Balance`'), ('`BALANCE`', '`BALANCE`')], 0,
    ('Properties use PascalCase.', 'Property memakai PascalCase.')),
], [
  T(('Refactor to idioms', 'Refaktor ke idiom'),
    ('''
    The starter works but is written like C (index loops, a magic sentinel for the maximum, string concatenation). Rewrite `static string Summary(IReadOnlyList<long> nums)` idiomatically with LINQ and string interpolation. It returns `count=<n> sum=<s> max=<m> evens=<e>` with `max` as `-` when empty. Read lines until the end of input, keeping only lines that parse as whole numbers, and print the summary.
    ''', '''
    Starter-nya berjalan tetapi ditulis seperti C (loop indeks, bilangan ajaib sebagai penanda maksimum, penggabungan string). Tulis ulang `static string Summary(IReadOnlyList<long> nums)` secara idiomatis dengan LINQ dan interpolasi string. Ia mengembalikan `count=<n> sum=<s> max=<m> evens=<e>` dengan `max` berisi `-` jika kosong. Baca baris sampai input habis, simpan hanya baris yang bisa di-parse sebagai bilangan bulat, lalu cetak ringkasannya.
    '''),
    '''
    static string Summary(IReadOnlyList<long> nums)
    {
        @TODO@
        long sum = 0;
        long max = -999999999999;
        int evens = 0;
        for (int i = 0; i < nums.Count; i++)
        {
            sum = sum + nums[i];
            if (nums[i] > max)
                max = nums[i];
            if (nums[i] % 2 == 0)
                evens = evens + 1;
        }
        string maxText = max == -999999999999 ? "-" : max.ToString();
        return "count=" + nums.Count + " sum=" + sum + " max=" + maxText + " evens=" + evens;
    }

    var nums = new List<long>();
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        long value;
        if (long.TryParse(line, out value))
            nums.Add(value);
    }
    Console.WriteLine(Summary(nums));
    ''',
    '''
    static string Summary(IReadOnlyList<long> nums)
    {
        string max = nums.Count == 0 ? "-" : nums.Max().ToString();
        return $"count={nums.Count} sum={nums.Sum()} max={max} evens={nums.Count(n => n % 2 == 0)}";
    }

    var nums = new List<long>();
    string? line;
    while ((line = Console.ReadLine()) != null)
        if (long.TryParse(line, out long value))
            nums.Add(value);
    Console.WriteLine(Summary(nums));
    ''',
    ct('idioms', 0),
    ('''
    **Theory.** The sentinel `-999999999999` is a bug waiting to happen: a list that really contains that number would print `-`. Checking `Count == 0` states the real condition, and `Max()`, `Sum()` and `Count(predicate)` each name what the old loop did. `IReadOnlyList<long>` tells callers the method will not change their list and accepts arrays as well as lists.

    **Practice.** `out long value` declares the variable at its first use, and one interpolated string replaces seven `+` operations.
    ''', '''
    **Teori.** Penanda `-999999999999` adalah bug yang tinggal menunggu waktu: list yang benar-benar berisi bilangan itu akan mencetak `-`. Memeriksa `Count == 0` menyatakan kondisi sebenarnya, dan `Max()`, `Sum()`, serta `Count(predikat)` masing-masing menamai apa yang dilakukan loop lama. `IReadOnlyList<long>` memberi tahu pemanggil bahwa method tidak akan mengubah list mereka dan menerima array maupun list.

    **Praktik.** `out long value` mendeklarasikan variabel di tempat pertama dipakai, dan satu string interpolasi menggantikan tujuh operasi `+`.
    ''')),
  T(('Orders with defaults', 'Pesanan dengan nilai bawaan'),
    ('''
    Define `record Order` with init-only properties and defaults: `Item = "unknown"`, `Qty = 1`, `Express = false`, `Note = null` (a `string?`). Each input line has `key=value` pairs separated by spaces (`item`, `qty`, `express`, `note`); start from `new Order()` and apply each valid pair with `with`. Unknown keys and bad values are ignored. Print `<qty>x <item>`, followed by ` (express)` when express is true, then ` - <note>` when a note is present.
    ''', '''
    Definisikan `record Order` dengan property init-only dan nilai bawaan: `Item = "unknown"`, `Qty = 1`, `Express = false`, `Note = null` (sebuah `string?`). Setiap baris input berisi pasangan `key=value` dipisah spasi (`item`, `qty`, `express`, `note`); mulai dari `new Order()` lalu terapkan setiap pasangan yang valid dengan `with`. Key yang tidak dikenal dan nilai yang buruk diabaikan. Cetak `<qty>x <item>`, diikuti ` (express)` jika express bernilai true, lalu ` - <note>` jika ada catatan.
    '''),
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        var order = new Order();
        @TODO@
    }

    record Order
    {
        public string Item { get; init; } = "unknown";
    }
    ''',
    '''
    string? line;
    while ((line = Console.ReadLine()) != null)
    {
        var order = new Order();
        foreach (string pair in line.Split(' ', StringSplitOptions.RemoveEmptyEntries))
        {
            string[] kv = pair.Split('=', 2);
            if (kv.Length != 2)
                continue;
            order = kv[0] switch
            {
                "item" => order with { Item = kv[1] },
                "qty" when int.TryParse(kv[1], out int q) => order with { Qty = q },
                "express" when bool.TryParse(kv[1], out bool e) => order with { Express = e },
                "note" => order with { Note = kv[1] },
                _ => order,
            };
        }
        Console.WriteLine(order);
    }

    record Order
    {
        public string Item { get; init; } = "unknown";
        public int Qty { get; init; } = 1;
        public bool Express { get; init; }
        public string? Note { get; init; }

        public override string ToString() =>
            $"{Qty}x {Item}{(Express ? " (express)" : "")}{(Note is null ? "" : $" - {Note}")}";
    }
    ''',
    ct('idioms', 1),
    ('''
    **Theory.** Property initialisers give each field its default, and `init` means a value can be set only while the object is created, so an `Order` never changes after that. `with` makes a modified copy, which is how an immutable value is "updated". A `when` guard on a switch arm both validates and parses (`int.TryParse(..., out int q)`), and a failed guard falls through to `_ => order`, ignoring the pair.

    **Practice.** Overriding `ToString()` puts the display rule next to the data, so `Console.WriteLine(order)` prints the line.
    ''', '''
    **Teori.** Inisialisasi property memberi setiap field nilai bawaannya, dan `init` berarti nilai hanya bisa diatur ketika objek dibuat, jadi sebuah `Order` tidak pernah berubah setelah itu. `with` membuat salinan yang diubah, begitulah nilai immutable "diperbarui". Penjaga `when` di cabang switch sekaligus memvalidasi dan mem-parse (`int.TryParse(..., out int q)`), dan penjaga yang gagal jatuh ke `_ => order`, sehingga pasangan itu diabaikan.

    **Praktik.** Meng-override `ToString()` menaruh aturan tampilan di samping datanya, sehingga `Console.WriteLine(order)` mencetak barisnya.
    ''')),
])
