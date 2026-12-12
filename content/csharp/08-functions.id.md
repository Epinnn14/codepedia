---
title: Fungsi
level: beginner
minutes: 25
summary: Method dengan parameter dan nilai kembalian, member berbadan ekspresi, argumen opsional dan bernama, parameter ref dan out, mengembalikan tuple, array params, overloading, rekursi, dan call stack.
---

## Method

Di C# setiap fungsi adalah **method** milik sebuah tipe; dengan top-level statement kamu juga bisa menulis **fungsi lokal** yang ditaruh compiler di class `Program` yang tersembunyi. Method punya tipe kembalian (atau `void`), nama, dan parameter bertipe. Method satu baris bisa memakai **badan ekspresi**: `static int Square(int x) => x * x;`.

Parameter boleh punya **nilai bawaan**, dan pemanggil boleh mengirim argumen **berdasarkan nama** (`Line("tea", fill: '-')`), yang menjaga pemanggilan dengan banyak pilihan tetap mudah dibaca.

<!-- diagram: call-stack -->

```csharp run
static decimal WithTax(decimal price, decimal rate = 0.11m) => price * (1 + rate);

static string Line(string label, int width = 10, char fill = '.')
{
    return label.PadRight(width, fill) + "|";
}

Console.WriteLine($"{WithTax(5000m)} {WithTax(5000m, 0.05m)}");
Console.WriteLine(Line("tea"));
Console.WriteLine(Line("rice", 6));
Console.WriteLine(Line("cake", fill: '-'));
```
```output
5550.00 5250.00
tea.......|
rice..|
cake------|
```

## Mengirim argumen

Argumen bertipe nilai **disalin**. `ref` mengirim variabel milik pemanggil itu sendiri, sehingga method bisa mengubahnya; `out` adalah `ref` yang wajib diberi nilai oleh method, dipakai oleh `TryParse`. Untuk beberapa hasil, mengembalikan **tuple** seperti `(int Min, int Max)` biasanya lebih bersih daripada parameter `out`. `params int[] values` membuat pemanggil bisa mengirim berapa pun argumen.

```csharp run
static void TryReset(int n) => n = 0;   // changes the copy
static void Reset(ref int n) => n = 0;  // changes the caller's variable

static (int Min, int Max) MinMax(params int[] values)
{
    int lo = values[0], hi = values[0];
    foreach (int v in values)
    {
        lo = Math.Min(lo, v);
        hi = Math.Max(hi, v);
    }
    return (lo, hi);
}

static bool TryHalve(int n, out int half)
{
    half = n / 2;
    return n % 2 == 0;
}

int score = 42;
TryReset(score);
Console.Write($"{score} ");
Reset(ref score);
Console.WriteLine(score);

var (lo, hi) = MinMax(7, 3, 9, 4);
var range = MinMax(5, 1);
Console.WriteLine($"{lo} {hi} {range.Min} {range.Max}");
Console.WriteLine(TryHalve(10, out int h) ? $"half {h}" : "odd");
Console.WriteLine(TryHalve(7, out _) ? "even" : "odd");
```
```output
42 0
3 9 1 5
half 5
odd
```

`out _` membuang hasil yang tidak kamu butuhkan. `range.Min` bisa dipakai karena elemen tuple-nya diberi nama di tipe kembalian.

## Overloading dan rekursi

Beberapa method dalam sebuah class boleh berbagi nama jika daftar parameternya berbeda (**overloading**); fungsi lokal tidak bisa di-overload, jadi contohnya menaruh method-method itu di sebuah `static class`. Method boleh memanggil dirinya sendiri (**rekursi**); setiap pemanggilan mendapat frame sendiri di call stack, dan **kasus dasar** menghentikannya. Rekursi yang sangat dalam melempar `StackOverflowException`, yang tidak bisa ditangkap, jadi utamakan loop untuk rantai yang panjang.

```csharp run
Console.WriteLine($"{Fmt.Show(3)}, {Fmt.Show(2.5)}, {Fmt.Show("hi")}");
Console.WriteLine($"{Fmt.Factorial(5)} {Fmt.Factorial(20)} {Fmt.Gcd(84, 36)}");
Fmt.Countdown(3);

static class Fmt
{
    // overloads: same name, different parameter types
    public static string Show(int n) => $"int {n}";
    public static string Show(double d) => $"double {d:F2}";
    public static string Show(string s) => $"string \"{s}\"";

    public static long Factorial(int n) => n <= 1 ? 1 : n * Factorial(n - 1);
    public static int Gcd(int a, int b) => b == 0 ? a : Gcd(b, a % b);

    public static void Countdown(int n, string indent = "")
    {
        if (n == 0)
        {
            Console.WriteLine(indent + "liftoff");
            return;
        }
        Console.WriteLine(indent + n);
        Countdown(n - 1, indent + "  ");
    }
}
```
```output
int 3, double 2.50, string "hi"
120 2432902008176640000 12
3
  2
    1
      liftoff
```

<!-- quiz -->
1. Apa yang bisa dilakukan method dengan `ref int n`?
   - [x] Mengubah variabel milik pemanggil
   - [ ] Tidak ada yang istimewa
   - [ ] Mengembalikan dua nilai
   > Tanpa ref, int-nya disalin.
2. Apa yang harus dilakukan method dengan parameter `out`?
   - [x] Memberinya nilai sebelum kembali
   - [ ] Membacanya dulu
   - [ ] Tidak ada
   > TryParse memakai out untuk hasilnya.
3. Apa cara yang bersih untuk mengembalikan min dan max bersamaan?
   - [x] Kembalikan tuple seperti (int Min, int Max)
   - [ ] Dua pernyataan return
   - [ ] Variabel global
   > Bongkar dengan var (lo, hi) = ...
4. Apa yang diizinkan argumen bernama seperti `fill: '-'`?
   - [x] Mengirim argumen berdasarkan nama, melewati argumen opsional sebelumnya
   - [ ] Mengganti nama parameter
   - [ ] Tidak ada
   > Pemanggilan tetap mudah dibaca.
<!-- /quiz -->
