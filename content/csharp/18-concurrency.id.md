---
title: Konkurensi dan async
level: advanced
minutes: 30
summary: Task dan Task.Run, async dan await, Task.WhenAll, lock dan Interlocked untuk data bersama, cancellation token, dan iterator sebagai task kooperatif.
---

## Task, async, dan await

`Task` mewakili pekerjaan yang selesai kemudian; `Task<T>` juga membawa hasil. `Task.Run` menjalankan kode di thread dari thread pool. Method `async` bisa melakukan `await` pada sebuah task: method-nya berhenti sejenak tanpa memblokir thread dan berlanjut ketika task selesai, begitulah ASP.NET Core melayani ribuan permintaan dengan sedikit thread. `Task.WhenAll` menunggu beberapa task sekaligus.

Halaman ini menjalankan .NET di browser dengan **satu thread**, dan `await` tidak tersedia di build ini, jadi contoh async adalah kode untuk dibaca. Contoh yang bisa dijalankan memakai apa yang bekerja di satu thread.

```csharp
static async Task<string> FetchAsync(string name, int ms)
{
    await Task.Delay(ms);          // waits without blocking a thread
    return $"{name} done";
}

var stopwatch = System.Diagnostics.Stopwatch.StartNew();
string[] results = await Task.WhenAll(FetchAsync("a", 300), FetchAsync("b", 300));
Console.WriteLine(string.Join(", ", results));       // a done, b done
Console.WriteLine(stopwatch.ElapsedMilliseconds < 500); // True: both waited at the same time
```

## Data bersama: lock dan Interlocked

Ketika beberapa thread mengubah data yang sama, pembaruan bisa hilang. `lock (obj) { … }` membiarkan satu thread saja masuk ke blok itu pada satu waktu; `Interlocked.Increment` dan `Interlocked.Add` memperbarui satu angka secara atomik. Koleksi konkuren (`ConcurrentDictionary`, `ConcurrentQueue`) melakukan penguncian di dalamnya.

```csharp run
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
```
```output
3 visits: /home #1, /shop #2, /cart #3
30
cancelled: True
```

Di mesin multi-core sungguhan ketiga penangan itu bisa berjalan bersamaan dan urutan di `log` bisa berbeda; lock dan `Interlocked` menjaga datanya tetap benar dalam keadaan apa pun. `CancellationToken` dikirim ke pekerjaan yang berjalan lama, yang memeriksanya dan berhenti lebih awal ketika pembatalan diminta.

## Iterator sebagai task kooperatif

Method dengan `yield return` menghasilkan nilai satu per satu dan **berhenti sejenak** di antaranya, sambil mempertahankan variabel lokalnya. Itu menjadikannya task kooperatif yang sederhana: sebuah loop bisa memajukan beberapa iterator secara bergiliran, gagasan yang sama dengan yang dipakai state machine `async` di baliknya.

<!-- diagram: event-loop -->

```csharp run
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
```
```output
tick 1: download step 1/3
tick 1: resize step 1/2
tick 1: email step 1/1
tick 2: download step 2/3
tick 2: resize step 2/2
tick 3: download step 3/3
```

<!-- quiz -->
1. Apa yang dilakukan `await` di method async?
   - [x] Menghentikan method sejenak tanpa memblokir thread sampai task selesai
   - [ ] Memblokir thread
   - [ ] Memulai proses baru
   > Thread-nya bisa mengerjakan hal lain sementara itu.
2. Apa yang dijamin `lock (gate) { … }`?
   - [x] Hanya satu thread pada satu waktu yang menjalankan blok itu
   - [ ] Bloknya berjalan lebih cepat
   - [ ] Tidak ada
   > Semua harus mengunci objek yang sama.
3. Apa yang dikembalikan `Interlocked.Increment(ref n)`?
   - [x] Nilai baru
   - [ ] Nilai lama
   - [ ] void
   > fetch_add di C++ mengembalikan yang lama.
4. Apa yang dilakukan `yield return`?
   - [x] Menyerahkan satu nilai lalu berhenti sejenak sampai nilai berikutnya diminta
   - [ ] Mengakhiri method
   - [ ] Memulai thread
   > Variabel lokal bertahan di antara nilai.
<!-- /quiz -->
