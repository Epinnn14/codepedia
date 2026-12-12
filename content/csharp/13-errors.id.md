---
title: Error dan exception
level: intermediate
minutes: 30
summary: try, catch, dan finally, menangkap tipe exception tertentu, melempar dengan throw, class exception buatan sendiri, filter exception dengan when, using untuk pembersihan, dan pola TryParse untuk kegagalan yang bisa diduga.
---

## try, catch, dan finally

Kode yang mungkin gagal ditaruh di blok `try`. Ketika exception dilempar, .NET mencari `catch` terdekat yang tipenya cocok, melewati sisa `try`. Tulis tipe yang spesifik lebih dulu dan yang umum (`Exception`) terakhir. Blok `finally` berjalan baik ada exception maupun tidak, dan di sanalah pembersihan ditaruh. Exception yang tidak ditangkap siapa pun menghentikan program.

<!-- diagram: exception-flow -->

```csharp run
foreach (string input in new[] { "42", "abc", "0" })
{
    try
    {
        int n = int.Parse(input);
        Console.WriteLine($"100 / {n} = {100 / n}");
    }
    catch (FormatException)
    {
        Console.WriteLine($"\"{input}\" is not a number");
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
```
```output
100 / 42 = 2
  done with 42
"abc" is not a number
  done with abc
cannot divide by zero
  done with 0
```

Setiap `catch` menyebut tipe exception yang ditanganinya. Mencetak pesanmu sendiri menjaga output tetap jelas bagi pengguna; catat `e.Message` dan stack trace untuk developer.

## Melempar dan exception buatan sendiri

`throw new ArgumentException("…")` melaporkan masalah kepada pemanggil. Pilih tipe standar ketika ada yang cocok (`ArgumentException`, `InvalidOperationException`, `KeyNotFoundException`), atau turunkan milikmu sendiri dari `Exception` untuk membawa data tambahan. `catch (X e) when (kondisi)` hanya menangkap ketika kondisinya terpenuhi.

```csharp run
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
```
```output
ordered 3, 2 left
bad order: quantity must be positive
only 2 rice left
ordered 2, 0 left
```

Exception buatan sendiri itu membawa `Item` dan `Left`, sehingga penangannya bisa memutuskan tanpa mem-parse pesan.

## Kapan tidak memakai exception

Exception ditujukan untuk masalah yang **tidak terduga**. Ketika kegagalan adalah hasil yang wajar (pengguna mengetik huruf, kunci tidak ada), pakai **pola Try**: `int.TryParse`, `dict.TryGetValue`, atau `bool TryX(…, out T result)` milikmu sendiri. Pola ini lebih cepat dan membuat pemanggil menangani kegagalan secara sengaja. Objek yang memegang sumber daya mengimplementasikan `IDisposable`; `using` membuangnya bahkan ketika exception lewat.

```csharp run
static bool TryParseAge(string text, out int age, out string error)
{
    error = "";
    if (!int.TryParse(text, out age))
        error = $"\"{text}\" is not a number";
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
```
```output
age 42
error: "abc" is not a number
error: 200 is out of range
working
closed job
caught: something broke
```

`Dispose` berjalan sebelum blok `catch`, ketika exception meninggalkan cakupan `using`: pembersihan terjadi di setiap jalan keluar.

<!-- quiz -->
1. Blok catch mana yang berjalan untuk FormatException?
   - [x] Yang pertama yang tipenya cocok
   - [ ] Semuanya
   - [ ] Yang terakhir
   > Taruh tipe spesifik sebelum Exception.
2. Kapan `finally` berjalan?
   - [x] Selalu, setelah try (dan catch)
   - [ ] Hanya saat error
   - [ ] Tidak pernah
   > Ia untuk pembersihan.
3. Apa yang dilakukan `catch (E e) when (e.Left == 0)`?
   - [x] Menangkap E hanya ketika kondisinya benar
   - [ ] Selalu menangkap E
   - [ ] Melempar lagi
   > Filter exception.
4. Kapan pola Try lebih baik daripada exception?
   - [x] Ketika kegagalan adalah hasil yang wajar, seperti input pengguna yang salah
   - [ ] Tidak pernah
   - [ ] Untuk bug
   > Exception untuk hal yang tidak terduga.
<!-- /quiz -->
