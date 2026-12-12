---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Blok mana yang berjalan baik ada exception maupun tidak?
   - [x] finally
   - [ ] catch
   - [ ] else
   > using adalah singkatan try/finally dengan Dispose.
2. Mengapa `catch (Exception)` di sekitar seluruh program biasanya ide buruk?
   - [x] Ia menyembunyikan bug yang tidak kamu duga
   - [ ] Tidak bisa dikompilasi
   - [ ] Lambat
   > Tangkap exception spesifik yang bisa kamu tangani.
3. Apa yang dilakukan `throw;` di dalam blok catch?
   - [x] Melempar ulang exception yang sama dan mempertahankan stack trace-nya
   - [ ] Melempar exception kosong yang baru
   - [ ] Mengakhiri program
   > throw e; mengatur ulang stack trace.
<!-- /quiz -->

<!-- task -->
## Validator konfigurasi

Setiap baris berisi `key=value`. Tulis `static (string Key, int Value) ParseLine(string line)` yang melempar `ConfigException` buatan sendiri dengan pesan `missing '='`, `empty key`, atau `bad number` (nilainya harus bilangan bulat dari 0 sampai 65535). Pangkas spasi di sekitar key dan value. Tangkap exception-nya per baris lalu cetak `<key> = <value>` atau `line <n>: <pesan>`.

```csharp starter
static (string Key, int Value) ParseLine(string line)
{
    // tulis kodemu di sini
    return ("", 0);
}

int n = 0;
string? line;
while ((line = Console.ReadLine()) != null)
{
    n++;
}

class ConfigException(string message) : Exception(message);
```

```csharp solution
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
```

```tests
in:
port=8080
retries = 3
out:
port = 8080
retries = 3
---
in:
timeout
=5
port=70000
out:
line 1: missing '='
line 2: empty key
line 3: bad number
---
in:
a=1
b=x
c=-1
out:
a = 1
line 2: bad number
line 3: bad number
```

<!-- explain -->
**Teori.** Class exception buatan sendiri (`ConfigException : Exception`) membuat pemanggil bisa menangkap tepat error yang dilaporkan parser ini, sementara exception lain, yang berarti bug, tetap muncul. Pesannya dikirim ke constructor induk lalu dibaca kembali lewat `e.Message`. `try` berada di dalam loop, jadi satu baris yang buruk tidak menghentikan baris lainnya.

**Praktik.** Method yang mengembalikan tuple `(string Key, int Value)` bisa diurai di tempat pemanggilan dengan `var (key, value) = …`.
<!-- /task -->

<!-- task -->
## Rantai pembagian aman

Setiap baris berisi bilangan awal diikuti para pembagi (bilangan bulat). Bagi bilangan awal dengan setiap pembagi secara berurutan memakai pembagian bilangan bulat. Parse dengan `long.Parse` dan biarkan exception yang memberi tahu kesalahannya: cetak hasilnya, `invalid` jika ada kata di baris itu yang bukan bilangan (`FormatException`), atau `undefined` untuk pembagi nol (`DivideByZeroException`).

```csharp starter
static long Chain(List<long> nums)
{
    // tulis kodemu di sini
    return 0;
}

string? line;
while ((line = Console.ReadLine()) != null)
{
    Console.WriteLine(line);
}
```

```csharp solution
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
```

```tests
in:
100 2 5
out:
10
---
in:
7 0 3
-9 2
out:
undefined
-4
---
in:
8 two
42
out:
invalid
42
```

<!-- explain -->
**Teori.** Pembagian bilangan bulat dengan nol melempar `DivideByZeroException` di C#; `long.Parse` melempar `FormatException` untuk teks yang bukan bilangan. Beberapa blok `catch` setelah satu `try` menangani setiap jenis secara berbeda. `ToList()` mem-parse setiap kata sebelum pembagian apa pun, jadi kata yang buruk tetap dilaporkan walaupun ada nol lebih dulu.

**Praktik.** `Chain` tetap sederhana karena ia tidak menangani error sendiri; pemanggilnya, yang tahu apa yang harus dicetak, yang menangkapnya.
<!-- /task -->
