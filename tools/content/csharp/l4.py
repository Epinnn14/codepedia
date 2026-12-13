import sys; sys.path.insert(0, 'tools/content')
from lgen import *
L = 'csharp'

lesson(L, 'errors', ('Errors and exceptions', 'Error dan exception'),
  ('try, catch and finally, catching specific exception types, throwing with throw, custom exception classes, exception filters with when, using for cleanup, and the TryParse pattern for expected failures.',
   'try, catch, dan finally, menangkap tipe exception tertentu, melempar dengan throw, class exception buatan sendiri, filter exception dengan when, using untuk pembersihan, dan pola TryParse untuk kegagalan yang bisa diduga.'),
  30, [
  M('''
  ## try, catch and finally

  Code that may fail goes in a `try` block. When an exception is thrown, .NET looks for the nearest `catch` whose type matches, skipping the rest of the `try`. List specific types first and general ones (`Exception`) last. A `finally` block runs whether or not an exception happened, which is where cleanup goes. An exception that nobody catches stops the program.
  ''', '''
  ## try, catch, dan finally

  Kode yang mungkin gagal ditaruh di blok `try`. Ketika exception dilempar, .NET mencari `catch` terdekat yang tipenya cocok, melewati sisa `try`. Tulis tipe yang spesifik lebih dulu dan yang umum (`Exception`) terakhir. Blok `finally` berjalan baik ada exception maupun tidak, dan di sanalah pembersihan ditaruh. Exception yang tidak ditangkap siapa pun menghentikan program.
  '''),
  D('exception-flow'),
  R('''
  foreach (string input in new[] { "42", "abc", "0" })
  {
      try
      {
          int n = int.Parse(input);
          Console.WriteLine($"100 / {n} = {100 / n}");
      }
      catch (FormatException)
      {
          Console.WriteLine($"\\"{input}\\" is not a number");
      }
      catch (DivideByZeroException)
      {
          Console.WriteLine("cannot divide by zero");
      }
      finally
      {
          Console.WriteLine($"  done with {input}");
      }
  }
  '''),
  M('''
  Each `catch` names the exception type it handles. Printing your own message keeps the output clear for users; log `e.Message` and the stack trace for developers.

  ## Throwing and custom exceptions

  `throw new ArgumentException("…")` reports a problem to the caller. Choose a standard type when one fits (`ArgumentException`, `InvalidOperationException`, `KeyNotFoundException`), or derive your own from `Exception` to carry extra data. `catch (X e) when (condition)` catches only when the condition holds.
  ''', '''
  Setiap `catch` menyebut tipe exception yang ditanganinya. Mencetak pesanmu sendiri menjaga output tetap jelas bagi pengguna; catat `e.Message` dan stack trace untuk developer.

  ## Melempar dan exception buatan sendiri

  `throw new ArgumentException("…")` melaporkan masalah kepada pemanggil. Pilih tipe standar ketika ada yang cocok (`ArgumentException`, `InvalidOperationException`, `KeyNotFoundException`), atau turunkan milikmu sendiri dari `Exception` untuk membawa data tambahan. `catch (X e) when (kondisi)` hanya menangkap ketika kondisinya terpenuhi.
  '''),
  R('''
  var shop = new Shop(stock: 5);
  foreach (int qty in new[] { 3, 0, 9, 2 })
  {
      try
      {
          int left = shop.Order("rice", qty);
          Console.WriteLine($"ordered {qty}, {left} left");
      }
      catch (OutOfStockException e) when (e.Left == 0)
      {
          Console.WriteLine("sold out");
      }
      catch (OutOfStockException e)
      {
          Console.WriteLine($"only {e.Left} {e.Item} left");
      }
      catch (ArgumentException e)
      {
          Console.WriteLine($"bad order: {e.Message}");
      }
  }

  class OutOfStockException(string item, int left) : Exception($"only {left} {item} left")
  {
      public string Item { get; } = item;
      public int Left { get; } = left;
  }

  class Shop(int stock)
  {
      public int Order(string item, int qty)
      {
          if (qty <= 0) throw new ArgumentException("quantity must be positive");
          if (qty > stock) throw new OutOfStockException(item, stock);
          stock -= qty;
          return stock;
      }
  }
  '''),
  M('''
  The custom exception carries `Item` and `Left`, so the handler can make decisions without parsing a message.

  ## When not to use exceptions

  Exceptions are for **unexpected** problems. When failure is a normal outcome (user typed letters, key not present), use the **Try pattern**: `int.TryParse`, `dict.TryGetValue`, or your own `bool TryX(…, out T result)`. It is faster and makes the caller handle the failure on purpose. Objects that hold resources implement `IDisposable`; `using` disposes them even when an exception passes through.
  ''', '''
  Exception buatan sendiri itu membawa `Item` dan `Left`, sehingga penangannya bisa memutuskan tanpa mem-parse pesan.

  ## Kapan tidak memakai exception

  Exception ditujukan untuk masalah yang **tidak terduga**. Ketika kegagalan adalah hasil yang wajar (pengguna mengetik huruf, kunci tidak ada), pakai **pola Try**: `int.TryParse`, `dict.TryGetValue`, atau `bool TryX(…, out T result)` milikmu sendiri. Pola ini lebih cepat dan membuat pemanggil menangani kegagalan secara sengaja. Objek yang memegang sumber daya mengimplementasikan `IDisposable`; `using` membuangnya bahkan ketika exception lewat.
  '''),
  R('''
  static bool TryParseAge(string text, out int age, out string error)
  {
      error = "";
      if (!int.TryParse(text, out age))
          error = $"\\"{text}\\" is not a number";
      else if (age is < 0 or > 150)
          error = $"{age} is out of range";
      return error == "";
  }

  foreach (string input in new[] { "42", "abc", "200" })
      Console.WriteLine(TryParseAge(input, out int age, out string error) ? $"age {age}" : $"error: {error}");

  try
  {
      using var log = new Log("job");
      Console.WriteLine("working");
      throw new InvalidOperationException("something broke");
  }
  catch (InvalidOperationException e)
  {
      Console.WriteLine($"caught: {e.Message}");
  }

  class Log(string name) : IDisposable
  {
      public void Dispose() => Console.WriteLine($"closed {name}");
  }
  '''),
  M('''
  `Dispose` ran before the `catch` block, as the exception left the `using` scope: cleanup happens on every way out.
  ''', '''
  `Dispose` berjalan sebelum blok `catch`, ketika exception meninggalkan cakupan `using`: pembersihan terjadi di setiap jalan keluar.
  '''),
], [
  Q(('Which catch block runs for a FormatException?', 'Blok catch mana yang berjalan untuk FormatException?'),
    [('The first one whose type matches', 'Yang pertama yang tipenya cocok'), ('All of them', 'Semuanya'), ('The last one', 'Yang terakhir')], 0,
    ('Put specific types before Exception.', 'Taruh tipe spesifik sebelum Exception.')),
  Q(('When does `finally` run?', 'Kapan `finally` berjalan?'),
    [('Always, after try (and catch)', 'Selalu, setelah try (dan catch)'), ('Only on errors', 'Hanya saat error'), ('Never', 'Tidak pernah')], 0,
    ('It is for cleanup.', 'Ia untuk pembersihan.')),
  Q(('What does `catch (E e) when (e.Left == 0)` do?', 'Apa yang dilakukan `catch (E e) when (e.Left == 0)`?'),
    [('Catches E only when the condition is true', 'Menangkap E hanya ketika kondisinya benar'), ('Always catches E', 'Selalu menangkap E'), ('Throws again', 'Melempar lagi')], 0,
    ('An exception filter.', 'Filter exception.')),
  Q(('When is the Try pattern better than exceptions?', 'Kapan pola Try lebih baik daripada exception?'),
    [('When failure is an expected outcome, like bad user input', 'Ketika kegagalan adalah hasil yang wajar, seperti input pengguna yang salah'), ('Never', 'Tidak pernah'), ('For bugs', 'Untuk bug')], 0,
    ('Exceptions are for the unexpected.', 'Exception untuk hal yang tidak terduga.')),
])

lesson(L, 'modules', ('Modules and packages', 'Modul dan paket'),
  ('Namespaces and using directives, access modifiers public, internal and private, static classes for helpers, projects and assemblies, the .csproj file, and NuGet packages.',
   'Namespace dan direktif using, access modifier public, internal, dan private, static class untuk fungsi bantu, proyek dan assembly, file .csproj, serta paket NuGet.'),
  20, [
  M('''
  ## Namespaces and using

  A **namespace** groups related types and keeps names from clashing: `Shop.Money` and `Report.Money` can coexist. `using Shop;` lets you write `Money` instead of `Shop.Money`; `using M = Shop.Money;` creates an alias. New projects import common namespaces automatically (`System`, `System.Linq`, `System.Collections.Generic` and a few more), which is why most lessons need no `using` lines.

  Each **project** (`.csproj`) compiles into an **assembly** (`.dll` or `.exe`). `public` types are visible to other assemblies, `internal` ones only inside their own, and `private` members only inside their type.
  ''', '''
  ## Namespace dan using

  **Namespace** mengelompokkan tipe yang berkaitan dan mencegah bentrokan nama: `Shop.Money` dan `Report.Money` bisa berdampingan. `using Shop;` membuatmu bisa menulis `Money` alih-alih `Shop.Money`; `using M = Shop.Money;` membuat alias. Proyek baru mengimpor namespace yang umum secara otomatis (`System`, `System.Linq`, `System.Collections.Generic`, dan beberapa lagi), itulah sebabnya sebagian besar pelajaran tidak butuh baris `using`.

  Setiap **proyek** (`.csproj`) dikompilasi menjadi sebuah **assembly** (`.dll` atau `.exe`). Tipe `public` terlihat oleh assembly lain, yang `internal` hanya di dalam assembly-nya sendiri, dan member `private` hanya di dalam tipenya.
  '''),
  S('''
  <!-- Shop.csproj -->
  <Project Sdk="Microsoft.NET.Sdk">
    <PropertyGroup>
      <OutputType>Exe</OutputType>
      <TargetFramework>net10.0</TargetFramework>
      <ImplicitUsings>enable</ImplicitUsings>
      <Nullable>enable</Nullable>
    </PropertyGroup>
    <ItemGroup>
      <PackageReference Include="Humanizer" Version="2.14.1" />
    </ItemGroup>
  </Project>
  ''', 'xml'),
  S('''
  $ dotnet new console -n Shop
  $ dotnet add package Humanizer      # NuGet package
  $ dotnet run
  ''', 'text'),
  M('''
  `<Nullable>enable</Nullable>` turns on nullable reference types, so the compiler warns when a `string` might be `null`. **NuGet** is .NET's package registry; `dotnet add package` downloads a library and records it in the project file. The runner here compiles a single file without packages, so the example below keeps two namespaces in one file.
  ''', '''
  `<Nullable>enable</Nullable>` menyalakan nullable reference type, sehingga compiler memperingatkan ketika sebuah `string` mungkin `null`. **NuGet** adalah registri paket .NET; `dotnet add package` mengunduh pustaka lalu mencatatnya di file proyek. Runner di sini mengompilasi satu file tanpa paket, jadi contoh di bawah menyimpan dua namespace dalam satu file.
  '''),
  R('''
  using Shop.Pricing;
  using Fmt = Shop.Pricing.Money;

  Console.WriteLine(Fmt.Rupiah(1_250_000));
  Console.WriteLine(Fmt.Rupiah(-38_500));
  Console.WriteLine(Report.Money.Rupiah(1_250_000));
  Console.WriteLine(Tax.Add(10_000m));

  namespace Shop.Pricing
  {
      public static class Money
      {
          public static string Rupiah(long amount) =>
              (amount < 0 ? "-" : "") + "Rp" + Group(Math.Abs(amount));

          private static string Group(long n) => n.ToString("N0").Replace(',', '.');
      }

      internal static class Tax
      {
          internal const decimal Rate = 0.11m;
          public static decimal Add(decimal price) => price * (1 + Rate);
      }
  }

  namespace Report
  {
      public static class Money
      {
          public static string Rupiah(long amount) => $"IDR {amount}";
      }
  }
  '''),
  M('''
  `Group` is `private`, so only `Money` can call it; `Tax` is `internal`, usable anywhere in this assembly but not by other projects. A `static class` holds helpers and cannot be instantiated.
  ''', '''
  `Group` bersifat `private`, jadi hanya `Money` yang bisa memanggilnya; `Tax` bersifat `internal`, bisa dipakai di mana pun dalam assembly ini tetapi tidak oleh proyek lain. `static class` menyimpan fungsi bantu dan tidak bisa dibuat objeknya.
  '''),
], [
  Q(('What does `using Shop.Pricing;` do?', 'Apa yang dilakukan `using Shop.Pricing;`?'),
    [('Lets you use its types without the namespace prefix', 'Membuatmu bisa memakai tipenya tanpa awalan namespace'), ('Copies the code', 'Menyalin kodenya'), ('Downloads a package', 'Mengunduh paket')], 0,
    ('It is only a name shortcut.', 'Itu hanya jalan pintas nama.')),
  Q(('Who can use an `internal` class?', 'Siapa yang bisa memakai class `internal`?'),
    [('Code in the same assembly (project)', 'Kode di assembly (proyek) yang sama'), ('Everyone', 'Semua orang'), ('Only the class itself', 'Hanya class itu sendiri')], 0,
    ('public is visible to other assemblies.', 'public terlihat oleh assembly lain.')),
  Q(('How do you add a NuGet package to a project?', 'Bagaimana menambahkan paket NuGet ke proyek?'),
    [('`dotnet add package Name`', '`dotnet add package Nama`'), ('`using Name;` only', 'Hanya `using Nama;`'), ('Copy the DLL into the folder', 'Salin DLL ke folder')], 0,
    ('It updates the .csproj.', 'Ia memperbarui .csproj.')),
  Q(('What does `<Nullable>enable</Nullable>` turn on?', 'Apa yang dinyalakan `<Nullable>enable</Nullable>`?'),
    [('Warnings when a reference might be null', 'Warning ketika sebuah referensi mungkin null'), ('Nullable ints only', 'Hanya int nullable'), ('Garbage collection', 'Garbage collection')], 0,
    ('string? then means "may be null".', 'string? lalu berarti "boleh null".')),
])

lesson(L, 'files', ('Files and data formats', 'File dan format data'),
  ('Writing and reading whole files with File, appending, reading line by line with StreamReader, using for disposal, handling FileNotFoundException, parsing CSV, and JSON with System.Text.Json.',
   'Menulis dan membaca file utuh dengan File, menambahkan di akhir, membaca baris demi baris dengan StreamReader, using untuk membuang sumber daya, menangani FileNotFoundException, mem-parse CSV, dan JSON dengan System.Text.Json.'),
  25, [
  M('''
  ## The File class

  `File.WriteAllText(path, text)` creates or replaces a file, `File.AppendAllText` adds to its end, `File.ReadAllText` and `File.ReadAllLines` read it back, and `File.Exists` checks for it. They open and close the file for you. A missing file throws `FileNotFoundException`, so check first or catch it.
  ''', '''
  ## Class File

  `File.WriteAllText(path, teks)` membuat atau mengganti file, `File.AppendAllText` menambahkan ke akhirnya, `File.ReadAllText` dan `File.ReadAllLines` membacanya kembali, dan `File.Exists` memeriksa keberadaannya. Semuanya membuka dan menutup file untukmu. File yang tidak ada melempar `FileNotFoundException`, jadi periksa dulu atau tangkap exception-nya.
  '''),
  R('''
  File.WriteAllText("notes.txt", "buy rice\\ncall Budi\\n");
  File.AppendAllText("notes.txt", "pay electricity bill\\n");
  string[] lines = File.ReadAllLines("notes.txt");
  for (int i = 0; i < lines.Length; i++)
      Console.WriteLine($"{i + 1}: {lines[i]}");
  Console.WriteLine($"{File.Exists("notes.txt")} {File.Exists("missing.txt")}");

  try
  {
      File.ReadAllText("missing.txt");
  }
  catch (FileNotFoundException)
  {
      Console.WriteLine("missing.txt was not found, using defaults");
  }
  File.Delete("notes.txt");
  Console.WriteLine(File.Exists("notes.txt"));
  '''),
  M('''
  ## Streams and using

  For large files, read one line at a time with a `StreamReader` (`File.OpenText`) and write with a `StreamWriter` (`File.CreateText` or `File.AppendText`). Streams hold an open file, so declare them with `using`: the file is flushed and closed when the variable goes out of scope, even if an exception happens.
  ''', '''
  ## Stream dan using

  Untuk file besar, baca satu baris sekaligus dengan `StreamReader` (`File.OpenText`) dan tulis dengan `StreamWriter` (`File.CreateText` atau `File.AppendText`). Stream memegang file yang terbuka, jadi deklarasikan dengan `using`: file dikirim isinya dan ditutup ketika variabelnya keluar dari cakupan, bahkan jika terjadi exception.
  '''),
  R('''
  using (StreamWriter writer = File.CreateText("log.txt"))
  {
      for (int i = 1; i <= 3; i++)
          writer.WriteLine($"event {i}");
  } // closed here

  using (StreamWriter more = File.AppendText("log.txt"))
      more.WriteLine("event 4");

  using StreamReader reader = File.OpenText("log.txt");
  string? line;
  int count = 0;
  while ((line = reader.ReadLine()) != null)
  {
      count++;
      Console.WriteLine($"[{count}] {line}");
  }
  '''),
  M('''
  `using StreamReader reader = …;` (without braces) disposes at the end of the enclosing scope.

  ## Parsing CSV and JSON

  Simple CSV can be parsed with `Split(',')` and `TryParse`, counting lines that do not fit. Real CSV with quoted fields needs a library such as CsvHelper. For JSON, .NET includes `System.Text.Json`: `JsonSerializer.Serialize(obj)` and `JsonSerializer.Deserialize<T>(text)` convert between objects and JSON text (it relies on reflection, which this browser build does not provide, so it is shown as code to read).
  ''', '''
  `using StreamReader reader = …;` (tanpa kurung kurawal) membuang sumber dayanya di akhir cakupan yang melingkupinya.

  ## Mem-parse CSV dan JSON

  CSV sederhana bisa di-parse dengan `Split(',')` dan `TryParse`, sambil menghitung baris yang tidak cocok. CSV sungguhan dengan field bertanda kutip butuh pustaka seperti CsvHelper. Untuk JSON, .NET menyertakan `System.Text.Json`: `JsonSerializer.Serialize(obj)` dan `JsonSerializer.Deserialize<T>(teks)` mengubah antara objek dan teks JSON (ia bergantung pada reflection, yang tidak disediakan build browser ini, jadi ditampilkan sebagai kode untuk dibaca).
  '''),
  R('''
  File.WriteAllText("sales.csv", "item,qty,price\\ntea,2,5000\\ncake,1,18000\\nbroken line\\nrice,3,12000\\n");

  var sales = new List<Sale>();
  string[] rows = File.ReadAllLines("sales.csv");
  for (int i = 1; i < rows.Length; i++) // skip the header
  {
      string[] f = rows[i].Split(',');
      if (f.Length == 3 && int.TryParse(f[1], out int qty) && decimal.TryParse(f[2], out decimal price))
          sales.Add(new Sale(f[0], qty, price));
      else
          Console.WriteLine($"line {i + 1} skipped");
  }
  foreach (var s in sales)
      Console.WriteLine($"{s.Item,-5}{s.Qty,3} x {s.Price,6}");
  Console.WriteLine($"total {sales.Sum(s => s.Qty * s.Price)}");

  record Sale(string Item, int Qty, decimal Price);
  '''),
  S('''
  using System.Text.Json;

  var profile = new Profile("Sari", new[] { "a", "b" }, true);
  string json = JsonSerializer.Serialize(profile);
  Console.WriteLine(json); // {"Name":"Sari","Tags":["a","b"],"Active":true}
  Profile back = JsonSerializer.Deserialize<Profile>(json)!;
  Console.WriteLine(back.Tags[1]); // b

  record Profile(string Name, string[] Tags, bool Active);
  '''),
], [
  Q(('What does `File.WriteAllText` do to an existing file?', 'Apa yang dilakukan `File.WriteAllText` pada file yang sudah ada?'),
    [('Replaces its contents', 'Mengganti isinya'), ('Appends', 'Menambahkan di akhir'), ('Throws', 'Melempar exception')], 0,
    ('Use AppendAllText to add.', 'Pakai AppendAllText untuk menambahkan.')),
  Q(('Why declare a StreamWriter with `using`?', 'Mengapa StreamWriter dideklarasikan dengan `using`?'),
    [('It is flushed and closed automatically, even on exceptions', 'Ia dikirim isinya dan ditutup otomatis, bahkan saat ada exception'), ('It is faster', 'Lebih cepat'), ('It is required to compile', 'Diwajibkan agar bisa dikompilasi')], 0,
    ('IDisposable plus using.', 'IDisposable ditambah using.')),
  Q(('What does reading a missing file with File.ReadAllText throw?', 'Apa yang dilempar ketika membaca file yang tidak ada dengan File.ReadAllText?'),
    [('FileNotFoundException', 'FileNotFoundException'), ('NullReferenceException', 'NullReferenceException'), ('Nothing', 'Tidak ada')], 0,
    ('Check File.Exists or catch it.', 'Periksa File.Exists atau tangkap exception-nya.')),
  Q(('Which namespace converts objects to and from JSON in .NET?', 'Namespace mana yang mengubah objek ke dan dari JSON di .NET?'),
    [('`System.Text.Json`', '`System.Text.Json`'), ('`System.IO`', '`System.IO`'), ('`System.Linq`', '`System.Linq`')], 0,
    ('JsonSerializer.Serialize and Deserialize.', 'JsonSerializer.Serialize dan Deserialize.')),
])

lesson(L, 'functional', ('Functional programming', 'Pemrograman fungsional'),
  ('Lambdas, Func and Action delegates, closures, LINQ method syntax with Where, Select, OrderBy, GroupBy and Aggregate, deferred execution, and query syntax.',
   'Lambda, delegate Func dan Action, closure, sintaks method LINQ dengan Where, Select, OrderBy, GroupBy, dan Aggregate, eksekusi tertunda, dan sintaks query.'),
  30, [
  M('''
  ## Lambdas and delegates

  A **lambda** `x => x * 2` is an inline function. Its type is a **delegate**: `Func<int, int>` takes an int and returns an int, `Action<string>` takes a string and returns nothing, `Predicate<T>` returns `bool`. A lambda can **capture** variables from where it is written (a closure); it captures the variable itself, so later changes are visible to it.
  ''', '''
  ## Lambda dan delegate

  **Lambda** `x => x * 2` adalah fungsi sebaris. Tipenya adalah **delegate**: `Func<int, int>` menerima int dan mengembalikan int, `Action<string>` menerima string dan tidak mengembalikan apa pun, `Predicate<T>` mengembalikan `bool`. Lambda bisa **menangkap** variabel dari tempat ia ditulis (closure); yang ditangkap adalah variabelnya sendiri, jadi perubahan kemudian terlihat olehnya.
  '''),
  R('''
  Func<int, int> square = x => x * x;
  Func<decimal, decimal, decimal> withTax = (price, rate) => price * (1 + rate);
  Action<string> shout = s => Console.WriteLine(s.ToUpper() + "!");
  Console.WriteLine($"{square(5)} {withTax(10_000m, 0.11m)}");
  shout("halo");

  static int ApplyTwice(Func<int, int> f, int x) => f(f(x));
  static Func<int, int> MakeAdder(int n) => x => x + n;
  Console.WriteLine($"{ApplyTwice(x => x * 3, 2)} {ApplyTwice(MakeAdder(5), 1)}");

  int calls = 0;
  Func<int, int> counted = x => { calls++; return x * 2; };
  counted(1);
  counted(2);
  Console.WriteLine($"calls {calls}");

  var steps = new List<Func<string, string>> { s => s.Trim(), s => s.ToUpper(), s => s + "!" };
  string text = "  hello ";
  foreach (var step in steps)
      text = step(text);
  Console.WriteLine(text);
  '''),
  M('''
  ## LINQ

  **LINQ** (Language-Integrated Query) is a set of methods on any `IEnumerable<T>`: `Where` filters, `Select` maps, `OrderBy`/`ThenBy` sort, `GroupBy` groups, `Sum`, `Count`, `Average`, `Max` and `Aggregate` reduce, `Any`/`All` test, `First`, `Take` and `Skip` slice. Chained together they read like a sentence describing the result.
  ''', '''
  ## LINQ

  **LINQ** (Language-Integrated Query) adalah sekumpulan method pada `IEnumerable<T>` apa pun: `Where` menyaring, `Select` memetakan, `OrderBy`/`ThenBy` mengurutkan, `GroupBy` mengelompokkan, `Sum`, `Count`, `Average`, `Max`, dan `Aggregate` mereduksi, `Any`/`All` menguji, `First`, `Take`, dan `Skip` memotong. Ketika dirangkai, semuanya terbaca seperti kalimat yang menggambarkan hasilnya.
  '''),
  D('pipeline'),
  R('''
  var orders = new List<Order>
  {
      new("ana", 50_000m, "paid"), new("budi", 20_000m, "cancelled"),
      new("ana", 75_000m, "paid"), new("cici", 75_000m, "paid"),
  };
  var paid = orders.Where(o => o.Status == "paid").ToList();
  Console.WriteLine($"paid total {paid.Sum(o => o.Amount):N0}");
  Console.WriteLine($"customers {string.Join(",", paid.Select(o => o.Customer).Distinct().OrderBy(c => c))}");
  Console.WriteLine($"any over 70k? {orders.Any(o => o.Amount > 70_000m)} all paid? {orders.All(o => o.Status == "paid")}");

  var perCustomer = paid.GroupBy(o => o.Customer)
                        .Select(g => new { Customer = g.Key, Total = g.Sum(o => o.Amount), Count = g.Count() })
                        .OrderByDescending(x => x.Total);
  foreach (var c in perCustomer)
      Console.WriteLine($"{c.Customer}: {c.Count} order(s), {c.Total:N0}");
  int product = Enumerable.Range(1, 5).Aggregate(1, (acc, n) => acc * n);
  Console.WriteLine(product);

  record Order(string Customer, decimal Amount, string Status);
  '''),
  M('''
  `new { Customer = …, Total = … }` creates an **anonymous type**, handy inside a query.

  ## Deferred execution

  Most LINQ methods do not run when you call them: they build a pipeline that runs when you loop over it or call something like `ToList`, `Count` or `Sum`. That makes them efficient (no intermediate lists) but means a query runs **again** each time it is enumerated and sees the data as it is at that moment. Call `ToList()` to take a snapshot.
  ''', '''
  `new { Customer = …, Total = … }` membuat **anonymous type**, praktis di dalam query.

  ## Eksekusi tertunda

  Sebagian besar method LINQ tidak berjalan ketika dipanggil: mereka membangun pipeline yang berjalan ketika kamu menelusurinya atau memanggil sesuatu seperti `ToList`, `Count`, atau `Sum`. Ini membuatnya efisien (tanpa list perantara) tetapi berarti query berjalan **lagi** setiap kali ditelusuri dan melihat data sebagaimana keadaannya saat itu. Panggil `ToList()` untuk mengambil potret.
  '''),
  R('''
  var numbers = new List<int> { 1, 2, 3 };
  int evaluated = 0;
  var doubled = numbers.Select(n => { evaluated++; return n * 2; });
  Console.WriteLine($"after Select: {evaluated} evaluated");

  numbers.Add(4);
  Console.WriteLine($"{string.Join(",", doubled)} ({evaluated} evaluated)");
  var snapshot = doubled.ToList();
  numbers.Add(5);
  Console.WriteLine($"query {string.Join(",", doubled)} vs snapshot {string.Join(",", snapshot)}");

  var firstBig = Enumerable.Range(1, 1_000_000).Select(n => n * n).First(n => n > 50);
  Console.WriteLine(firstBig);

  var query = from n in numbers
              where n % 2 == 1
              orderby n descending
              select n * 10;
  Console.WriteLine(string.Join(",", query));
  '''),
  M('''
  `First(n => n > 50)` stops after the eighth square, so the million-element range is never fully built. The last query uses **query syntax** (`from … where … select`), which the compiler turns into the same method calls.
  ''', '''
  `First(n => n > 50)` berhenti setelah kuadrat kedelapan, jadi rentang sejuta elemen itu tidak pernah dibangun seluruhnya. Query terakhir memakai **sintaks query** (`from … where … select`), yang diubah compiler menjadi pemanggilan method yang sama.
  '''),
], [
  Q(('What type is `x => x * 2` when assigned to `Func<int, int>`?', 'Tipe apa `x => x * 2` ketika diberikan ke `Func<int, int>`?'),
    [('A delegate taking an int and returning an int', 'Delegate yang menerima int dan mengembalikan int'), ('An int', 'Sebuah int'), ('A class', 'Sebuah class')], 0,
    ('Action returns nothing.', 'Action tidak mengembalikan apa pun.')),
  Q(('When does `list.Select(f)` call f?', 'Kapan `list.Select(f)` memanggil f?'),
    [('When the result is enumerated', 'Ketika hasilnya ditelusuri'), ('Immediately', 'Segera'), ('Never', 'Tidak pernah')], 0,
    ('Deferred execution.', 'Eksekusi tertunda.')),
  Q(('Why call ToList() on a query?', 'Mengapa memanggil ToList() pada sebuah query?'),
    [('To run it once and keep a snapshot of the results', 'Untuk menjalankannya sekali dan menyimpan potret hasilnya'), ('To sort it', 'Untuk mengurutkannya'), ('It is required', 'Diwajibkan')], 0,
    ('Otherwise it reruns each time.', 'Jika tidak, ia berjalan ulang setiap kali.')),
  Q(('What does a lambda capture from outside?', 'Apa yang ditangkap lambda dari luar?'),
    [('The variable itself, so later changes are visible', 'Variabelnya sendiri, jadi perubahan kemudian terlihat'), ('A copy at creation time', 'Salinan saat dibuat'), ('Nothing', 'Tidak ada')], 0,
    ('That is a closure.', 'Itulah closure.')),
])
