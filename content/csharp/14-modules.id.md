---
title: Modul dan paket
level: intermediate
minutes: 20
summary: Namespace dan direktif using, access modifier public, internal, dan private, static class untuk fungsi bantu, proyek dan assembly, file .csproj, serta paket NuGet.
---

## Namespace dan using

**Namespace** mengelompokkan tipe yang berkaitan dan mencegah bentrokan nama: `Shop.Money` dan `Report.Money` bisa berdampingan. `using Shop;` membuatmu bisa menulis `Money` alih-alih `Shop.Money`; `using M = Shop.Money;` membuat alias. Proyek baru mengimpor namespace yang umum secara otomatis (`System`, `System.Linq`, `System.Collections.Generic`, dan beberapa lagi), itulah sebabnya sebagian besar pelajaran tidak butuh baris `using`.

Setiap **proyek** (`.csproj`) dikompilasi menjadi sebuah **assembly** (`.dll` atau `.exe`). Tipe `public` terlihat oleh assembly lain, yang `internal` hanya di dalam assembly-nya sendiri, dan member `private` hanya di dalam tipenya.

```xml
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
```

```text
$ dotnet new console -n Shop
$ dotnet add package Humanizer      # NuGet package
$ dotnet run
```

`<Nullable>enable</Nullable>` menyalakan nullable reference type, sehingga compiler memperingatkan ketika sebuah `string` mungkin `null`. **NuGet** adalah registri paket .NET; `dotnet add package` mengunduh pustaka lalu mencatatnya di file proyek. Runner di sini mengompilasi satu file tanpa paket, jadi contoh di bawah menyimpan dua namespace dalam satu file.

```csharp run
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
```
```output
Rp1.250.000
-Rp38.500
IDR 1250000
11100.00
```

`Group` bersifat `private`, jadi hanya `Money` yang bisa memanggilnya; `Tax` bersifat `internal`, bisa dipakai di mana pun dalam assembly ini tetapi tidak oleh proyek lain. `static class` menyimpan fungsi bantu dan tidak bisa dibuat objeknya.

<!-- quiz -->
1. Apa yang dilakukan `using Shop.Pricing;`?
   - [x] Membuatmu bisa memakai tipenya tanpa awalan namespace
   - [ ] Menyalin kodenya
   - [ ] Mengunduh paket
   > Itu hanya jalan pintas nama.
2. Siapa yang bisa memakai class `internal`?
   - [x] Kode di assembly (proyek) yang sama
   - [ ] Semua orang
   - [ ] Hanya class itu sendiri
   > public terlihat oleh assembly lain.
3. Bagaimana menambahkan paket NuGet ke proyek?
   - [x] `dotnet add package Nama`
   - [ ] Hanya `using Nama;`
   - [ ] Salin DLL ke folder
   > Ia memperbarui .csproj.
4. Apa yang dinyalakan `<Nullable>enable</Nullable>`?
   - [x] Warning ketika sebuah referensi mungkin null
   - [ ] Hanya int nullable
   - [ ] Garbage collection
   > string? lalu berarti "boleh null".
<!-- /quiz -->
