---
title: Testing dan debugging
level: advanced
minutes: 25
summary: Unit test dengan xUnit, Assert.Equal dan theory dengan InlineData, menguji exception dengan Assert.Throws, fungsi bantu pemeriksa kecil dengan atribut informasi pemanggil, dan perkakas debugging.
---

## Unit test dengan xUnit

Proyek .NET menguji dengan **xUnit**, NUnit, atau MSTest, yang dijalankan `dotnet test`. Sebuah tes adalah method bertanda `[Fact]`; `[Theory]` dengan beberapa baris `[InlineData]` menjalankan tes yang sama dengan input berbeda. `Assert.Equal(harapan, hasil)` mencetak kedua nilai saat gagal, dan `Assert.Throws<T>(() => …)` memeriksa bahwa kodenya melempar exception. Tes biasanya tinggal di proyek terpisah yang mereferensikan kode yang diuji.

```csharp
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
```

```text
$ dotnet test
Passed!  - Failed: 0, Passed: 4, Skipped: 0, Total: 4
```

## Fungsi bantu pemeriksa dengan informasi pemanggil

Tanpa framework, beberapa baris saja sudah mengerjakan tugas intinya. Atribut `[CallerLineNumber]` dan `[CallerArgumentExpression]` membuat compiler mengisi nomor baris dan teks sumber argumennya, sehingga pemeriksaan yang gagal bisa menyebut persis ekspresi mana yang gagal.

```csharp run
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
```
```output
FAIL line 23: Discount(999m, 50) is 499.5, expected 499
FAIL line 24: Initials("budi santoso") is b.s., expected B.S.
4 run, 2 failed
```

Dua pemeriksaan gagal dengan alasan berbeda. `Discount(999, 50)` bernilai `499.5` karena `decimal` mempertahankan pecahannya, jadi **harapannya** yang salah. `Initials("budi santoso")` menyalin huruf apa adanya, jadi **kodenya** butuh `char.ToUpper`. Mencetak ekspresi dan kedua nilai memberi tahu mana yang harus diperbaiki.

## Debugging

- Pasang breakpoint di Visual Studio, Rider, atau VS Code lalu periksa variabel ketika program berhenti sejenak.
- `Debug.WriteLine` dan `Debug.Assert` (di `System.Diagnostics`) hanya berjalan di build debug.
- Baca exception dari atas: tipe dan pesannya, lalu frame stack pertama yang ada di kodemu sendiri.
- Nyalakan nullable reference type dan perlakukan warning sebagai error (`<TreatWarningsAsErrors>true</TreatWarningsAsErrors>`) untuk menangkap bug null sebelum berjalan.

<!-- quiz -->
1. Atribut mana yang menandai satu tes xUnit?
   - [x] `[Fact]`
   - [ ] `[Test]`
   - [ ] Hanya `[Theory]`
   > [Theory] dengan [InlineData] menjalankan beberapa kasus.
2. Bagaimana menguji bahwa kode melempar exception?
   - [x] `Assert.Throws<T>(() => …)`
   - [ ] try/catch di setiap tes
   - [ ] Tidak bisa
   > Ia juga mengembalikan exception-nya untuk pemeriksaan lanjutan.
3. Apa yang diisi `[CallerArgumentExpression("actual")]`?
   - [x] Teks sumber dari argumen actual
   - [ ] Nilainya
   - [ ] Nomor barisnya
   > CallerLineNumber memberi nomor baris.
4. Sebuah tes gagal. Apa yang mungkin salah?
   - [x] Kodenya atau harapan tesnya
   - [ ] Hanya kodenya
   - [ ] Hanya test runner-nya
   > Baca kedua nilai untuk memutuskan.
<!-- /quiz -->
