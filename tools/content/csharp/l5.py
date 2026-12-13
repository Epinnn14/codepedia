import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'csharp'

lesson(L, 'memory', ('Memory, references and copying', 'Memori, referensi, dan penyalinan'),
  ('Value types and reference types, what assignment copies, shallow and deep copies, records and with, the garbage collector, IDisposable for non-memory resources, and Span<T>.',
   'Tipe nilai dan tipe referensi, apa yang disalin saat assignment, salinan dangkal dan dalam, record dan with, garbage collector, IDisposable untuk sumber daya non-memori, dan Span<T>.'),
  30, [
  M('''
  ## Value types and reference types

  A **value type** (`int`, `double`, `bool`, `struct`, `enum`) holds its data directly; assigning it copies the data. A **reference type** (`class`, `record`, array, `string`, `List<T>`) lives on the heap; a variable holds a **reference** to it, and assigning copies the reference, so both variables point at the same object. `ReferenceEquals(a, b)` tells you whether two variables point at the same object.
  ''', '''
  ## Tipe nilai dan tipe referensi

  **Tipe nilai** (`int`, `double`, `bool`, `struct`, `enum`) menyimpan datanya secara langsung; memberikannya berarti menyalin data. **Tipe referensi** (`class`, `record`, array, `string`, `List<T>`) tinggal di heap; variabel menyimpan **referensi** ke sana, dan memberikannya berarti menyalin referensi, sehingga kedua variabel menunjuk ke objek yang sama. `ReferenceEquals(a, b)` memberi tahu apakah dua variabel menunjuk ke objek yang sama.
  '''),
  D('names-objects'),
  R('''
  int a = 5;
  int b = a;
  b++;
  Console.WriteLine($"{a} {b}");

  var list = new List<int> { 1, 2, 3 };
  var alias = list;           // same object
  alias.Add(4);
  Console.WriteLine($"{list.Count} {ReferenceEquals(list, alias)}");

  var copy = new List<int>(list); // a new list with the same items
  copy.Add(5);
  Console.WriteLine($"{list.Count} {copy.Count} {ReferenceEquals(list, copy)}");

  static void AddItem(List<int> items) => items.Add(99);   // the caller sees this
  static void Replace(List<int> items) => items = new List<int>(); // only the local copy of the reference
  AddItem(list);
  Replace(list);
  Console.WriteLine(string.Join(",", list));
  '''),
  M('''
  A method receives a **copy of the reference**: it can change the object the caller sees (`AddItem`), but reassigning the parameter (`Replace`) only changes its own copy.

  ## Shallow and deep copies

  Copying an object that contains references copies the references, not the objects behind them: a **shallow copy**. Both copies then share the inner list, and a change through one shows up in the other. A **deep copy** also copies the inner objects. Records with `with` make shallow copies too, so give records immutable members (or copy the collections yourself).
  ''', '''
  Method menerima **salinan referensi**: ia bisa mengubah objek yang dilihat pemanggil (`AddItem`), tetapi memberi nilai baru ke parameternya (`Replace`) hanya mengubah salinannya sendiri.

  ## Salinan dangkal dan dalam

  Menyalin objek yang berisi referensi berarti menyalin referensinya, bukan objek di baliknya: **salinan dangkal**. Kedua salinan lalu berbagi list di dalamnya, dan perubahan lewat salah satu muncul di yang lain. **Salinan dalam** juga menyalin objek di dalamnya. Record dengan `with` juga membuat salinan dangkal, jadi beri record member yang immutable (atau salin koleksinya sendiri).
  '''),
  D('shallow-copy'),
  R('''
  var mine = new Playlist("road trip", new List<string> { "Bengawan Solo" });
  var shallow = mine with { Name = "copy" };
  shallow.Songs.Add("Kopi Dangdut");
  Console.WriteLine($"{mine.Songs.Count} {shallow.Songs.Count} {ReferenceEquals(mine.Songs, shallow.Songs)}");

  var deep = mine with { Name = "deep", Songs = new List<string>(mine.Songs) };
  deep.Songs.Add("Rayuan Pulau Kelapa");
  Console.WriteLine($"{mine.Songs.Count} {deep.Songs.Count}");

  int[] numbers = { 1, 2, 3 };
  int[] cloned = (int[])numbers.Clone();
  cloned[0] = 100;
  Console.WriteLine($"{numbers[0]} {cloned[0]}");

  record Playlist(string Name, List<string> Songs);
  '''),
  M('''
  ## The garbage collector and IDisposable

  .NET frees memory automatically: the **garbage collector** reclaims objects that nothing references any more. You never call `free` or `delete`. Other resources (files, network connections, database handles) are not memory, so types that hold them implement `IDisposable`; `using` calls `Dispose` at the end of the scope. `Span<T>` is a view over part of an array without copying it, used in performance-sensitive code.
  ''', '''
  ## Garbage collector dan IDisposable

  .NET membebaskan memori secara otomatis: **garbage collector** mengambil kembali objek yang tidak dirujuk apa pun lagi. Kamu tidak pernah memanggil `free` atau `delete`. Sumber daya lain (file, koneksi jaringan, handle database) bukan memori, jadi tipe yang memegangnya mengimplementasikan `IDisposable`; `using` memanggil `Dispose` di akhir cakupan. `Span<T>` adalah tampilan atas sebagian array tanpa menyalinnya, dipakai di kode yang peka performa.
  '''),
  R('''
  using (var a = new Resource("a"))
  {
      using var b = new Resource("b");
      Console.WriteLine("using both");
  } // b, then a, are disposed here

  int[] data = { 10, 20, 30, 40 };
  Span<int> middle = data.AsSpan(1, 2); // a view, not a copy
  middle[0] = 99;
  Console.WriteLine($"{string.Join(",", data)} {middle.Length}");

  class Resource : IDisposable
  {
      private readonly string _name;
      public Resource(string name)
      {
          _name = name;
          Console.WriteLine($"open {_name}");
      }
      public void Dispose() => Console.WriteLine($"dispose {_name}");
  }
  '''),
], [
  Q(('What does `var b = a;` copy when a is a List?', 'Apa yang disalin `var b = a;` ketika a adalah List?'),
    [('The reference; both point at one list', 'Referensinya; keduanya menunjuk ke satu list'), ('The whole list', 'Seluruh list'), ('Nothing', 'Tidak ada')], 0,
    ('new List<int>(a) makes a copy.', 'new List<int>(a) membuat salinan.')),
  Q(('Can a method replace the caller\'s list by assigning to its parameter?', 'Bisakah method mengganti list milik pemanggil dengan memberi nilai ke parameternya?'),
    [('No, it only changes its own copy of the reference', 'Tidak, ia hanya mengubah salinan referensinya sendiri'), ('Yes', 'Ya'), ('Only for arrays', 'Hanya untuk array')], 0,
    ('Use ref if that is really needed.', 'Pakai ref jika memang dibutuhkan.')),
  Q(('What does `record with { … }` copy?', 'Apa yang disalin `record with { … }`?'),
    [('A shallow copy: reference members are shared', 'Salinan dangkal: member referensi dipakai bersama'), ('A deep copy', 'Salinan dalam'), ('Nothing', 'Tidak ada')], 0,
    ('Copy inner collections yourself for independence.', 'Salin koleksi di dalamnya sendiri agar mandiri.')),
  Q(('What is IDisposable for when .NET has a garbage collector?', 'Untuk apa IDisposable ketika .NET punya garbage collector?'),
    [('Releasing non-memory resources like files promptly', 'Melepas sumber daya non-memori seperti file dengan segera'), ('Freeing memory', 'Membebaskan memori'), ('Nothing', 'Tidak ada')], 0,
    ('using calls Dispose.', 'using memanggil Dispose.')),
])

lesson(L, 'concurrency', ('Concurrency and async', 'Konkurensi dan async'),
  ('Tasks and Task.Run, async and await, Task.WhenAll, locks and Interlocked for shared data, cancellation tokens, and iterators as cooperative tasks.',
   'Task dan Task.Run, async dan await, Task.WhenAll, lock dan Interlocked untuk data bersama, cancellation token, dan iterator sebagai task kooperatif.'),
  30, [
  M('''
  ## Tasks, async and await

  A `Task` represents work that finishes later; `Task<T>` also carries a result. `Task.Run` runs code on a thread-pool thread. An `async` method can `await` a task: the method pauses without blocking a thread and continues when the task completes, which is how ASP.NET Core serves thousands of requests with a few threads. `Task.WhenAll` awaits several tasks at once.

  This page runs .NET in the browser on **one thread**, and `await` is not available in this build, so the async example is code to read. The runnable examples use what works on one thread.
  ''', '''
  ## Task, async, dan await

  `Task` mewakili pekerjaan yang selesai kemudian; `Task<T>` juga membawa hasil. `Task.Run` menjalankan kode di thread dari thread pool. Method `async` bisa melakukan `await` pada sebuah task: method-nya berhenti sejenak tanpa memblokir thread dan berlanjut ketika task selesai, begitulah ASP.NET Core melayani ribuan permintaan dengan sedikit thread. `Task.WhenAll` menunggu beberapa task sekaligus.

  Halaman ini menjalankan .NET di browser dengan **satu thread**, dan `await` tidak tersedia di build ini, jadi contoh async adalah kode untuk dibaca. Contoh yang bisa dijalankan memakai apa yang bekerja di satu thread.
  '''),
  S('''
  static async Task<string> FetchAsync(string name, int ms)
  {
      await Task.Delay(ms);          // waits without blocking a thread
      return $"{name} done";
  }

  var stopwatch = System.Diagnostics.Stopwatch.StartNew();
  string[] results = await Task.WhenAll(FetchAsync("a", 300), FetchAsync("b", 300));
  Console.WriteLine(string.Join(", ", results));       // a done, b done
  Console.WriteLine(stopwatch.ElapsedMilliseconds < 500); // True: both waited at the same time
  '''),
  M('''
  ## Shared data: lock and Interlocked

  When several threads change the same data, updates can be lost. `lock (obj) { … }` lets one thread at a time into the block; `Interlocked.Increment` and `Interlocked.Add` update a single number atomically. Concurrent collections (`ConcurrentDictionary`, `ConcurrentQueue`) do the locking internally.
  ''', '''
  ## Data bersama: lock dan Interlocked

  Ketika beberapa thread mengubah data yang sama, pembaruan bisa hilang. `lock (obj) { … }` membiarkan satu thread saja masuk ke blok itu pada satu waktu; `Interlocked.Increment` dan `Interlocked.Add` memperbarui satu angka secara atomik. Koleksi konkuren (`ConcurrentDictionary`, `ConcurrentQueue`) melakukan penguncian di dalamnya.
  '''),
  R('''
  int visits = 0;
  object gate = new();
  var log = new List<string>();

  void Handle(string path)
  {
      int n = Interlocked.Increment(ref visits);
      lock (gate)
      {
          log.Add($"{path} #{n}");
      }
  }

  var tasks = new List<Task>();
  foreach (string path in new[] { "/home", "/shop", "/cart" })
      tasks.Add(Task.Run(() => Handle(path)));
  foreach (var t in tasks)
      t.Wait();
  Console.WriteLine($"{visits} visits: {string.Join(", ", log)}");

  var squares = Enumerable.Range(1, 4).Select(i => Task.Run(() => i * i)).ToList();
  int sum = 0;
  foreach (var t in squares)
      sum += t.Result; // Result waits for the task
  Console.WriteLine(sum);

  var cts = new CancellationTokenSource();
  cts.Cancel();
  Console.WriteLine($"cancelled: {cts.Token.IsCancellationRequested}");
  '''),
  M('''
  On a real multi-core machine the three handlers could run at the same time and the order in `log` could vary; the lock and `Interlocked` keep the data correct either way. A `CancellationToken` is passed into long-running work, which checks it and stops early when cancellation is requested.

  ## Iterators as cooperative tasks

  A method with `yield return` produces values one at a time and **pauses** between them, keeping its local variables. That makes it a simple cooperative task: a loop can advance several iterators in turn, the same idea an `async` state machine uses under the hood.
  ''', '''
  Di mesin multi-core sungguhan ketiga penangan itu bisa berjalan bersamaan dan urutan di `log` bisa berbeda; lock dan `Interlocked` menjaga datanya tetap benar dalam keadaan apa pun. `CancellationToken` dikirim ke pekerjaan yang berjalan lama, yang memeriksanya dan berhenti lebih awal ketika pembatalan diminta.

  ## Iterator sebagai task kooperatif

  Method dengan `yield return` menghasilkan nilai satu per satu dan **berhenti sejenak** di antaranya, sambil mempertahankan variabel lokalnya. Itu menjadikannya task kooperatif yang sederhana: sebuah loop bisa memajukan beberapa iterator secara bergiliran, gagasan yang sama dengan yang dipakai state machine `async` di baliknya.
  '''),
  D('event-loop'),
  R('''
  static IEnumerable<string> Job(string name, int steps)
  {
      for (int i = 1; i <= steps; i++)
          yield return $"{name} step {i}/{steps}"; // pause here
  }

  var jobs = new List<IEnumerator<string>>
  {
      Job("download", 3).GetEnumerator(),
      Job("resize", 2).GetEnumerator(),
      Job("email", 1).GetEnumerator(),
  };
  int tick = 0;
  while (jobs.Count > 0)
  {
      tick++;
      foreach (var job in jobs.ToList())
      {
          if (job.MoveNext())
              Console.WriteLine($"tick {tick}: {job.Current}");
          else
              jobs.Remove(job);
      }
  }
  '''),
], [
  Q(('What does `await` do in an async method?', 'Apa yang dilakukan `await` di method async?'),
    [('Pauses the method without blocking the thread until the task completes', 'Menghentikan method sejenak tanpa memblokir thread sampai task selesai'), ('Blocks the thread', 'Memblokir thread'), ('Starts a new process', 'Memulai proses baru')], 0,
    ('The thread can do other work meanwhile.', 'Thread-nya bisa mengerjakan hal lain sementara itu.')),
  Q(('What does `lock (gate) { … }` guarantee?', 'Apa yang dijamin `lock (gate) { … }`?'),
    [('Only one thread at a time runs the block', 'Hanya satu thread pada satu waktu yang menjalankan blok itu'), ('The block runs faster', 'Bloknya berjalan lebih cepat'), ('Nothing', 'Tidak ada')], 0,
    ('Everyone must lock the same object.', 'Semua harus mengunci objek yang sama.')),
  Q(('What does `Interlocked.Increment(ref n)` return?', 'Apa yang dikembalikan `Interlocked.Increment(ref n)`?'),
    [('The new value', 'Nilai baru'), ('The old value', 'Nilai lama'), ('void', 'void')], 0,
    ('C++ fetch_add returns the old one.', 'fetch_add di C++ mengembalikan yang lama.')),
  Q(('What does `yield return` do?', 'Apa yang dilakukan `yield return`?'),
    [('Hands out one value and pauses until the next is requested', 'Menyerahkan satu nilai lalu berhenti sejenak sampai nilai berikutnya diminta'), ('Ends the method', 'Mengakhiri method'), ('Starts a thread', 'Memulai thread')], 0,
    ('Locals survive between values.', 'Variabel lokal bertahan di antara nilai.')),
])

lesson(L, 'testing', ('Testing and debugging', 'Testing dan debugging'),
  ('Unit tests with xUnit, Assert.Equal and theories with InlineData, testing exceptions with Assert.Throws, a small check helper with caller information attributes, and debugging tools.',
   'Unit test dengan xUnit, Assert.Equal dan theory dengan InlineData, menguji exception dengan Assert.Throws, fungsi bantu pemeriksa kecil dengan atribut informasi pemanggil, dan perkakas debugging.'),
  25, [
  M('''
  ## Unit tests with xUnit

  .NET projects test with **xUnit**, NUnit or MSTest, run by `dotnet test`. A test is a method marked `[Fact]`; a `[Theory]` with several `[InlineData]` rows runs the same test with different inputs. `Assert.Equal(expected, actual)` prints both values on failure, and `Assert.Throws<T>(() => …)` checks that code throws. Tests usually live in a separate project that references the code under test.
  ''', '''
  ## Unit test dengan xUnit

  Proyek .NET menguji dengan **xUnit**, NUnit, atau MSTest, yang dijalankan `dotnet test`. Sebuah tes adalah method bertanda `[Fact]`; `[Theory]` dengan beberapa baris `[InlineData]` menjalankan tes yang sama dengan input berbeda. `Assert.Equal(harapan, hasil)` mencetak kedua nilai saat gagal, dan `Assert.Throws<T>(() => …)` memeriksa bahwa kodenya melempar exception. Tes biasanya tinggal di proyek terpisah yang mereferensikan kode yang diuji.
  '''),
  S('''
  using Xunit;

  public class DiscountTests
  {
      [Fact]
      public void TenPercent() => Assert.Equal(45_000m, Prices.Discount(50_000m, 10));

      [Theory]
      [InlineData(1000, 0, 1000)]
      [InlineData(999, 50, 499.5)]
      public void Discounts(decimal price, int percent, decimal expected) =>
          Assert.Equal(expected, Prices.Discount(price, percent));

      [Fact]
      public void NegativePercentThrows() =>
          Assert.Throws<ArgumentOutOfRangeException>(() => Prices.Discount(100m, -5));
  }
  '''),
  S('''
  $ dotnet test
  Passed!  - Failed: 0, Passed: 4, Skipped: 0, Total: 4
  ''', 'text'),
  M('''
  ## A check helper with caller information

  Without a framework, a few lines do the core job. The `[CallerLineNumber]` and `[CallerArgumentExpression]` attributes let the compiler fill in the line and the source text of the argument, so a failing check can say exactly which expression failed.
  ''', '''
  ## Fungsi bantu pemeriksa dengan informasi pemanggil

  Tanpa framework, beberapa baris saja sudah mengerjakan tugas intinya. Atribut `[CallerLineNumber]` dan `[CallerArgumentExpression]` membuat compiler mengisi nomor baris dan teks sumber argumennya, sehingga pemeriksaan yang gagal bisa menyebut persis ekspresi mana yang gagal.
  '''),
  R('''
  using System.Runtime.CompilerServices;

  int run = 0, failed = 0;

  void CheckEqual<T>(T actual, T expected,
                     [CallerArgumentExpression("actual")] string expr = "",
                     [CallerLineNumber] int line = 0)
  {
      run++;
      if (!EqualityComparer<T>.Default.Equals(actual, expected))
      {
          failed++;
          Console.WriteLine($"FAIL line {line}: {expr} is {actual}, expected {expected}");
      }
  }

  static decimal Discount(decimal price, int percent) => price - price * percent / 100;

  static string Initials(string name) =>
      string.Concat(name.Split(' ', StringSplitOptions.RemoveEmptyEntries).Select(w => w[0] + "."));

  CheckEqual(Discount(50_000m, 10), 45_000m);
  CheckEqual(Discount(999m, 50), 499m);
  CheckEqual(Initials("budi santoso"), "B.S.");
  CheckEqual(Initials("Ana"), "A.");
  Console.WriteLine($"{run} run, {failed} failed");
  '''),
  M('''
  Two checks fail for different reasons. `Discount(999, 50)` is `499.5` because `decimal` keeps the fraction, so the **expectation** was wrong. `Initials("budi santoso")` copies the letters as they are, so the **code** needs `char.ToUpper`. Printing the expression and both values tells you which one to fix.

  ## Debugging

  - Set breakpoints in Visual Studio, Rider or VS Code and inspect variables while the program is paused.
  - `Debug.WriteLine` and `Debug.Assert` (in `System.Diagnostics`) run only in debug builds.
  - Read exceptions from the top: the type and message, then the first stack frame in your own code.
  - Turn on nullable reference types and treat warnings as errors (`<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`) to catch null bugs before they run.
  ''', '''
  Dua pemeriksaan gagal dengan alasan berbeda. `Discount(999, 50)` bernilai `499.5` karena `decimal` mempertahankan pecahannya, jadi **harapannya** yang salah. `Initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `char.ToUpper`. Mencetak ekspresi dan kedua nilai memberi tahu mana yang harus diperbaiki.

  ## Debugging

  - Pasang breakpoint di Visual Studio, Rider, atau VS Code lalu periksa variabel ketika program berhenti sejenak.
  - `Debug.WriteLine` dan `Debug.Assert` (di `System.Diagnostics`) hanya berjalan di build debug.
  - Baca exception dari atas: tipe dan pesannya, lalu frame stack pertama yang ada di kodemu sendiri.
  - Nyalakan nullable reference type dan perlakukan warning sebagai error (`<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`) untuk menangkap bug null sebelum berjalan.
  '''),
], [
  Q(('Which attribute marks a single xUnit test?', 'Atribut mana yang menandai satu tes xUnit?'),
    [('`[Fact]`', '`[Fact]`'), ('`[Test]`', '`[Test]`'), ('`[Theory]` only', 'Hanya `[Theory]`')], 0,
    ('[Theory] with [InlineData] runs several cases.', '[Theory] dengan [InlineData] menjalankan beberapa kasus.')),
  Q(('How do you test that code throws?', 'Bagaimana menguji bahwa kode melempar exception?'),
    [('`Assert.Throws<T>(() => …)`', '`Assert.Throws<T>(() => …)`'), ('try/catch in every test', 'try/catch di setiap tes'), ('You cannot', 'Tidak bisa')], 0,
    ('It also returns the exception for more checks.', 'Ia juga mengembalikan exception-nya untuk pemeriksaan lanjutan.')),
  Q(('What does `[CallerArgumentExpression("actual")]` fill in?', 'Apa yang diisi `[CallerArgumentExpression("actual")]`?'),
    [('The source text of the actual argument', 'Teks sumber dari argumen actual'), ('Its value', 'Nilainya'), ('The line number', 'Nomor barisnya')], 0,
    ('CallerLineNumber gives the line.', 'CallerLineNumber memberi nomor baris.')),
  Q(('A test fails. What can be wrong?', 'Sebuah tes gagal. Apa yang mungkin salah?'),
    [('The code or the test\'s expectation', 'Kodenya atau harapan tesnya'), ('Only the code', 'Hanya kodenya'), ('Only the test runner', 'Hanya test runner-nya')], 0,
    ('Read both values to decide.', 'Baca kedua nilai untuk memutuskan.')),
])

lesson(L, 'idioms', ('Idioms and style', 'Idiom dan gaya'),
  ('var where the type is obvious, expression-bodied members, records and init-only properties, pattern matching, null handling with ?. and ??, LINQ over loops, string interpolation, naming conventions, and formatting tools.',
   'var ketika tipenya jelas, member berbadan ekspresi, record dan property init-only, pattern matching, penanganan null dengan ?. dan ??, LINQ alih-alih loop, interpolasi string, konvensi penamaan, dan perkakas pemformat.'),
  25, [
  M('''
  ## Modern C# in a few rules

  - `var` when the type is obvious from the right-hand side; spell the type when it adds information.
  - Records for data, classes for behaviour; `init` properties for values that are set once.
  - Pattern matching (`switch` expressions, `is`) instead of chains of casts and `if`s.
  - `?.`, `??` and `??=` for nulls, with nullable reference types enabled.
  - LINQ when it names what a loop does; a plain loop when it is clearer.
  ''', '''
  ## C# modern dalam beberapa aturan

  - `var` ketika tipenya jelas dari sisi kanan; tulis tipenya ketika itu menambah informasi.
  - Record untuk data, class untuk perilaku; property `init` untuk nilai yang diatur sekali.
  - Pattern matching (switch expression, `is`) alih-alih rantai cast dan `if`.
  - `?.`, `??`, dan `??=` untuk null, dengan nullable reference type menyala.
  - LINQ ketika ia menamai apa yang dilakukan sebuah loop; loop biasa ketika itu lebih jelas.
  '''),
  R('''
  var cart = new List<Line>
  {
      new("tea", 2, 5_000m),
      new("cake", 1, 18_000m),
      new("rice", Price: 12_000m),
  };
  decimal total = cart.Sum(l => l.Total);
  Line biggest = cart.MaxBy(l => l.Total)!;
  Console.WriteLine($"{cart.Count} lines, total {total:N0}, biggest {biggest.Item}");

  var coffee = new Coffee { Size = CupSize.Large, ExtraShot = true };
  Console.WriteLine($"{coffee.Size} {coffee.Price:N0} {new Coffee().Price:N0}");
  // coffee.Size = CupSize.Small; // error: init-only property

  string? note = null;
  Console.WriteLine($"note length {note?.Length ?? 0}");
  note ??= "leave at the door";
  Console.WriteLine(note);

  record Line(string Item, int Qty = 1, decimal Price = 0)
  {
      public decimal Total => Qty * Price;
  }

  enum CupSize { Small, Medium, Large }

  class Coffee
  {
      public CupSize Size { get; init; } = CupSize.Medium;
      public bool ExtraShot { get; init; }
      public decimal Price => Size switch
      {
          CupSize.Small => 15_000m,
          CupSize.Medium => 20_000m,
          CupSize.Large => 26_000m,
          _ => throw new ArgumentOutOfRangeException(nameof(Size)),
      } + (ExtraShot ? 6_000m : 0m);
  }
  '''),
  M('''
  `new("rice", Price: 12_000m)` uses a **target-typed** `new` and a named argument to skip `Qty`, which keeps its default. `init` properties can be set in an object initialiser and never again. A `switch` expression can `throw` for impossible values, and `nameof(Size)` keeps the name correct if the property is renamed.

  ## Naming and tools

  - `PascalCase` for types, methods, properties and constants; `camelCase` for locals and parameters; `_camelCase` for private fields; `I` prefix for interfaces; `Async` suffix for async methods.
  - Let `dotnet format` and an `.editorconfig` file settle formatting, and turn on analyzers (`<AnalysisLevel>latest</AnalysisLevel>`) for best-practice warnings.
  - Prefer small methods and immutable data; pass collections as `IReadOnlyList<T>` or `IEnumerable<T>` when the method only reads them.
  ''', '''
  `new("rice", Price: 12_000m)` memakai `new` **bertarget tipe** dan argumen bernama untuk melewati `Qty`, yang mempertahankan nilai bawaannya. Property `init` bisa diatur di object initializer dan tidak pernah lagi. Switch expression boleh melempar (`throw`) untuk nilai yang mustahil, dan `nameof(Size)` menjaga nama tetap benar jika property-nya diganti namanya.

  ## Penamaan dan perkakas

  - `PascalCase` untuk tipe, method, property, dan konstanta; `camelCase` untuk variabel lokal dan parameter; `_camelCase` untuk field privat; awalan `I` untuk interface; akhiran `Async` untuk method async.
  - Biarkan `dotnet format` dan file `.editorconfig` menyelesaikan urusan format, dan nyalakan analyzer (`<AnalysisLevel>latest</AnalysisLevel>`) untuk warning praktik terbaik.
  - Utamakan method kecil dan data immutable; kirim koleksi sebagai `IReadOnlyList<T>` atau `IEnumerable<T>` ketika method hanya membacanya.
  '''),
  R('''
  static string Describe(object? value) => value switch
  {
      null => "nothing",
      int n and > 0 => $"positive int {n}",
      int n => $"int {n}",
      string { Length: 0 } => "empty string",
      string s => $"\\"{s}\\"",
      IEnumerable<int> xs => $"{xs.Count()} numbers",
      _ => value.ToString() ?? "",
  };

  static decimal Average(IReadOnlyList<decimal> values) =>
      values.Count == 0 ? 0 : values.Sum() / values.Count;

  foreach (object? v in new object?[] { 5, -2, "", "hi", new List<int> { 1, 2 }, null, 2.5 })
      Console.WriteLine(Describe(v));
  Console.WriteLine(Average(new[] { 10m, 20m, 25m }));
  Console.WriteLine(Average(Array.Empty<decimal>()));
  '''),
], [
  Q(('What does an `init` property allow?', 'Apa yang diizinkan property `init`?'),
    [('Setting it in an object initialiser, then never again', 'Mengaturnya di object initializer, lalu tidak pernah lagi'), ('Changing it anytime', 'Mengubahnya kapan saja'), ('Nothing', 'Tidak ada')], 0,
    ('Good for immutable data.', 'Cocok untuk data immutable.')),
  Q(('What does `note?.Length ?? 0` give when note is null?', 'Apa hasil `note?.Length ?? 0` ketika note bernilai null?'),
    [('0', '0'), ('null', 'null'), ('An exception', 'Exception')], 0,
    ('?. short-circuits to null, ?? supplies 0.', '?. berhenti dengan null, ?? memberi 0.')),
  Q(('Which naming does C# use for methods and properties?', 'Penamaan mana yang dipakai C# untuk method dan property?'),
    [('PascalCase', 'PascalCase'), ('snake_case', 'snake_case'), ('camelCase', 'camelCase')], 0,
    ('Locals and parameters use camelCase.', 'Variabel lokal dan parameter memakai camelCase.')),
  Q(('Why accept `IReadOnlyList<T>` instead of `List<T>` in a method that only reads?', 'Mengapa menerima `IReadOnlyList<T>` alih-alih `List<T>` di method yang hanya membaca?'),
    [('It documents that the method will not change it, and accepts arrays too', 'Ia mendokumentasikan bahwa method tidak akan mengubahnya, dan juga menerima array'), ('It is faster', 'Lebih cepat'), ('List is deprecated', 'List sudah usang')], 0,
    ('Depend on the smallest interface you need.', 'Bergantung pada interface terkecil yang kamu butuhkan.')),
])
