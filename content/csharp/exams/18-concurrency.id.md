---
title: Ujian: Konkurensi dan async
---

<!-- quiz -->
1. Apakah `await` memblokir thread selama menunggu?
   - [x] Tidak, method-nya berhenti sejenak dan thread-nya bebas
   - [ ] Ya
   - [ ] Hanya di thread UI
   > .Result dan .Wait() memang memblokir.
2. Mengapa memakai `Interlocked.Increment(ref count)` alih-alih `count++` dari beberapa thread?
   - [x] count++ terdiri dari baca, tambah, tulis dan pembaruan bisa hilang
   - [ ] Lebih pendek
   - [ ] count++ tidak bisa dikompilasi
   > Interlocked membuat pembaruannya atomik.
3. Apa yang dihasilkan method dengan `yield return`?
   - [x] Deret yang dihitung malas, berhenti sejenak di antara nilai
   - [ ] Sebuah thread
   - [ ] Sebuah Task
   > Variabel lokal bertahan di antara nilai.
<!-- /quiz -->

<!-- task -->
## Penjadwal round-robin

Simulasikan task kooperatif dengan iterator. Setiap baris input berisi `nama kerja`. Tulis `static IEnumerable<string> Job(string name, int work)` yang, untuk setiap potongan paling banyak 3 unit, menghasilkan `<nama> ran <unit>, <sisa> left`. Penjadwal memajukan setiap job yang belum selesai sekali per ronde, sesuai urutan input, dan mencetak apa yang dihasilkannya; ketika sebuah job tidak punya potongan lagi, cetak `<nama> finished at round <r>` di ronde yang sama (tepat setelah potongan terakhirnya). Akhiri dengan `rounds <r>`.

```csharp starter
static IEnumerable<string> Job(string name, int work)
{
    // tulis kodemu di sini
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
```

```csharp solution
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
```

```tests
in:
a 4
b 2
out:
a ran 3, 1 left
b ran 2, 0 left
b finished at round 1
a ran 1, 0 left
a finished at round 2
rounds 2
---
in:
solo 7
out:
solo ran 3, 4 left
solo ran 3, 1 left
solo ran 1, 0 left
solo finished at round 3
rounds 3
---
in:
x 3
y 3
z 1
out:
x ran 3, 0 left
x finished at round 1
y ran 3, 0 left
y finished at round 1
z ran 1, 0 left
z finished at round 1
rounds 1
```

<!-- explain -->
**Teori.** Method dengan `yield return` menjadi state machine: setiap `MoveNext()` menjalankannya sampai `yield` berikutnya, lalu ia berhenti sejenak dengan `work` tetap diingat. Memajukan beberapa iterator secara bergiliran adalah multitasking kooperatif: tanpa thread, dan setiap job yang menentukan di mana ia boleh dijeda. `async`/`await` dibangun di atas gagasan yang sama.

**Praktik.** Penjadwal melakukan loop atas `running.ToList()`, sebuah salinan, sehingga ia bisa menghapus job yang selesai dari `running` di tengah ronde.
<!-- /task -->

<!-- task -->
## Penghitung atomik

Sebuah server menghitung kunjungan dalam `int[]` dengan satu slot per halaman dari daftar tetap: `/home`, `/shop`, `/cart`, `/help`. Setiap baris input berisi sebuah path; tambah slot-nya dengan `Interlocked.Increment` lalu cetak `<path> #<n>` dengan jumlah baru halaman itu, atau `<path> 404` untuk path yang tidak dikenal. Lalu cetak setiap halaman yang jumlahnya bukan nol sebagai `<path> <jumlah>` sesuai urutan daftar, dan `total <jumlah semua>`.

```csharp starter
string[] pages = { "/home", "/shop", "/cart", "/help" };
int[] visits = new int[pages.Length];
string? line;
while ((line = Console.ReadLine()) != null)
{
    // tulis kodemu di sini
}
```

```csharp solution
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
```

```tests
in:
/home
/shop
/home
out:
/home #1
/shop #1
/home #2
/home 2
/shop 1
total 3
---
in:
/admin
out:
/admin 404
total 0
---
in:
/help
/cart
/x
/help
out:
/help #1
/cart #1
/x 404
/help #2
/cart 1
/help 2
total 3
```

<!-- explain -->
**Teori.** `Interlocked.Increment(ref visits[i])` menambah satu sebagai satu langkah atomik dan mengembalikan nilai **baru**, jadi dua permintaan di thread berbeda tidak akan sama-sama membaca 1 lalu menulis 2. Memakai nilai yang dikembalikan, alih-alih membaca `visits[i]` lagi, memberi setiap permintaan nomornya sendiri bahkan ketika berebut. `ref` ke elemen array menunjuk ke slot itu.

**Praktik.** `Array.IndexOf` mengembalikan `-1` untuk path yang tidak dikenal, sehingga kasus 404 cukup satu perbandingan.
<!-- /task -->
