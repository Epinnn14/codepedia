---
title: Idiom dan gaya
level: advanced
minutes: 25
summary: var ketika tipenya jelas, member berbadan ekspresi, record dan property init-only, pattern matching, penanganan null dengan ?. dan ??, LINQ alih-alih loop, interpolasi string, konvensi penamaan, dan perkakas pemformat.
---

## C# modern dalam beberapa aturan

- `var` ketika tipenya jelas dari sisi kanan; tulis tipenya ketika itu menambah informasi.
- Record untuk data, class untuk perilaku; property `init` untuk nilai yang diatur sekali.
- Pattern matching (switch expression, `is`) alih-alih rantai cast dan `if`.
- `?.`, `??`, dan `??=` untuk null, dengan nullable reference type menyala.
- LINQ ketika ia menamai apa yang dilakukan sebuah loop; loop biasa ketika itu lebih jelas.

```csharp run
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
```
```output
3 lines, total 40,000, biggest cake
Large 32,000 20,000
note length 0
leave at the door
```

`new("rice", Price: 12_000m)` memakai `new` **bertarget tipe** dan argumen bernama untuk melewati `Qty`, yang mempertahankan nilai bawaannya. Property `init` bisa diatur di object initializer dan tidak pernah lagi. Switch expression boleh melempar (`throw`) untuk nilai yang mustahil, dan `nameof(Size)` menjaga nama tetap benar jika property-nya diganti namanya.

## Penamaan dan perkakas

- `PascalCase` untuk tipe, method, property, dan konstanta; `camelCase` untuk variabel lokal dan parameter; `_camelCase` untuk field privat; awalan `I` untuk interface; akhiran `Async` untuk method async.
- Biarkan `dotnet format` dan file `.editorconfig` menyelesaikan urusan format, dan nyalakan analyzer (`<AnalysisLevel>latest</AnalysisLevel>`) untuk warning praktik terbaik.
- Utamakan method kecil dan data immutable; kirim koleksi sebagai `IReadOnlyList<T>` atau `IEnumerable<T>` ketika method hanya membacanya.

```csharp run
static string Describe(object? value) => value switch
{
    null => "nothing",
    int n and > 0 => $"positive int {n}",
    int n => $"int {n}",
    string { Length: 0 } => "empty string",
    string s => $"\"{s}\"",
    IEnumerable<int> xs => $"{xs.Count()} numbers",
    _ => value.ToString() ?? "",
};

static decimal Average(IReadOnlyList<decimal> values) =>
    values.Count == 0 ? 0 : values.Sum() / values.Count;

foreach (object? v in new object?[] { 5, -2, "", "hi", new List<int> { 1, 2 }, null, 2.5 })
    Console.WriteLine(Describe(v));
Console.WriteLine(Average(new[] { 10m, 20m, 25m }));
Console.WriteLine(Average(Array.Empty<decimal>()));
```
```output
positive int 5
int -2
empty string
"hi"
2 numbers
nothing
2.5
18.333333333333333333333333333
0
```

<!-- quiz -->
1. Apa yang diizinkan property `init`?
   - [x] Mengaturnya di object initializer, lalu tidak pernah lagi
   - [ ] Mengubahnya kapan saja
   - [ ] Tidak ada
   > Cocok untuk data immutable.
2. Apa hasil `note?.Length ?? 0` ketika note bernilai null?
   - [x] 0
   - [ ] null
   - [ ] Exception
   > ?. berhenti dengan null, ?? memberi 0.
3. Penamaan mana yang dipakai C# untuk method dan property?
   - [x] PascalCase
   - [ ] snake_case
   - [ ] camelCase
   > Variabel lokal dan parameter memakai camelCase.
4. Mengapa menerima `IReadOnlyList<T>` alih-alih `List<T>` di method yang hanya membaca?
   - [x] Ia mendokumentasikan bahwa method tidak akan mengubahnya, dan juga menerima array
   - [ ] Lebih cepat
   - [ ] List sudah usang
   > Bergantung pada interface terkecil yang kamu butuhkan.
<!-- /quiz -->
