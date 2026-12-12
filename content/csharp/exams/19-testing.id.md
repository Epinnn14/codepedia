---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Di xUnit, bagaimana urutan argumen `Assert.Equal`?
   - [x] Harapan dulu, lalu hasil
   - [ ] Hasil dulu
   - [ ] Tidak berpengaruh pada pesannya
   > Menukarnya membuat pesan kegagalan menyesatkan.
2. Apa yang dilakukan `[Theory]` dengan baris `[InlineData(...)]`?
   - [x] Menjalankan satu method tes sekali per baris data
   - [ ] Melewati tesnya
   - [ ] Hanya menjalankan tes secara paralel
   > [Fact] berjalan sekali tanpa data.
3. Sebuah tes memeriksa `Discount(999, 50) == 499` padahal method-nya sengaja mengembalikan 499.5. Apa yang harus diubah?
   - [x] Harapan di tesnya
   - [ ] Method-nya
   - [ ] Test runner-nya
   > Putuskan dari spesifikasinya, bukan dari sisi mana yang lebih mudah diubah.
<!-- /quiz -->

<!-- task -->
## Perbaiki pembagi tagihan

`SplitBill(total, people)` seharusnya mengembalikan bagian setiap orang sebagai `long[]`, dengan `total % people` orang pertama membayar satu lebih banyak agar jumlah semua bagian sama dengan total, atau `null` untuk 0 orang. Starter berisi versi yang salah dan test runner yang mencetak `tests <lulus>/<dijalankan>`. Perbaiki method-nya agar semua tes lulus. Lalu, untuk setiap baris input `total orang`, cetak bagian-bagiannya dipisah spasi atau `error: no people`. Baris dari runner harus tetap paling awal.

```csharp starter
static long[]? SplitBill(long total, int people)
{
    // tulis kodemu di sini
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
```

```csharp solution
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
```

```tests
in:
100 3
out:
tests 3/3
34 33 33
---
in:
7 0
9 9
out:
tests 3/3
error: no people
1 1 1 1 1 1 1 1 1
---
in:
2 5
out:
tests 3/3
1 1 0 0 0
```

<!-- explain -->
**Teori.** Starter lulus 2 dari 3 tes: kasus yang gagal `SplitBill(10, 3)` menunjukkan bahwa sisanya hilang (3 + 3 + 3 = 9). Membagikan `total % people` unit tambahan ke orang-orang pertama membuat jumlah semua bagian pas. Menjalankan tes sebelum membaca input berarti method yang rusak ketahuan lebih dulu.

**Praktik.** Array dibandingkan berdasarkan referensi dengan `==`, jadi runner memakai `SequenceEqual` untuk membandingkan isinya.
<!-- /task -->

<!-- task -->
## Fungsi bantu pemeriksa

Tulis fungsi generik `Check<T>(string name, T got, T want)` yang mencetak `ok <nama>` ketika nilainya sama, atau `FAIL <nama>: got <hasil>, want <harapan>`, dan memperbarui penghitung lulus dan gagal. Setiap baris input berisi `nama ekspresi harapan`, dengan ekspresi berupa `a+b`, `a-b`, atau `a*b` berisi bilangan bulat (yang pertama boleh negatif). Hitung dengan `long`, panggil `Check`, lalu akhiri dengan `<lulus> passed, <gagal> failed`.

```csharp starter
int passed = 0, failed = 0;

void Check<T>(string name, T got, T want)
{
    // tulis kodemu di sini
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}
Console.WriteLine($"{passed} passed, {failed} failed");
```

```csharp solution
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
```

```tests
in:
add 2+3 5
mul 4*5 21
out:
ok add
FAIL mul: got 20, want 21
1 passed, 1 failed
---
in:
neg -3+1 -2
sub 10-15 -5
out:
ok neg
ok sub
2 passed, 0 failed
---
in:
big 100000*100000 10000000000
out:
ok big
1 passed, 0 failed
```

<!-- explain -->
**Teori.** `EqualityComparer<T>.Default.Equals` membandingkan `T` apa pun dengan benar: berdasarkan nilai untuk bilangan, string, dan record, dan lewat `Equals` untuk tipe lain, sedangkan `==` tidak tersedia untuk `T` tanpa constraint. Mencetak kedua nilai saat gagal itulah yang membuat tes berguna. Fungsi lokal `Check` menangkap `passed` dan `failed`, sehingga bisa memperbaruinya.

**Praktik.** Mencari operator mulai dari indeks 1 (`IndexOfAny(..., 1)`) melewati tanda minus di depan yang milik bilangan pertama.
<!-- /task -->
