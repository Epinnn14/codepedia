---
title: Files and data formats
level: intermediate
minutes: 25
summary: Writing and reading whole files with File, appending, reading line by line with StreamReader, using for disposal, handling FileNotFoundException, parsing CSV, and JSON with System.Text.Json.
---

## The File class

`File.WriteAllText(path, text)` creates or replaces a file, `File.AppendAllText` adds to its end, `File.ReadAllText` and `File.ReadAllLines` read it back, and `File.Exists` checks for it. They open and close the file for you. A missing file throws `FileNotFoundException`, so check first or catch it.

```csharp run
File.WriteAllText("notes.txt", "buy rice\ncall Budi\n");
File.AppendAllText("notes.txt", "pay electricity bill\n");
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
```
```output
1: buy rice
2: call Budi
3: pay electricity bill
True False
missing.txt was not found, using defaults
False
```

## Streams and using

For large files, read one line at a time with a `StreamReader` (`File.OpenText`) and write with a `StreamWriter` (`File.CreateText` or `File.AppendText`). Streams hold an open file, so declare them with `using`: the file is flushed and closed when the variable goes out of scope, even if an exception happens.

```csharp run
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
```
```output
[1] event 1
[2] event 2
[3] event 3
[4] event 4
```

`using StreamReader reader = …;` (without braces) disposes at the end of the enclosing scope.

## Parsing CSV and JSON

Simple CSV can be parsed with `Split(',')` and `TryParse`, counting lines that do not fit. Real CSV with quoted fields needs a library such as CsvHelper. For JSON, .NET includes `System.Text.Json`: `JsonSerializer.Serialize(obj)` and `JsonSerializer.Deserialize<T>(text)` convert between objects and JSON text (it relies on reflection, which this browser build does not provide, so it is shown as code to read).

```csharp run
File.WriteAllText("sales.csv", "item,qty,price\ntea,2,5000\ncake,1,18000\nbroken line\nrice,3,12000\n");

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
```
```output
line 4 skipped
tea    2 x   5000
cake   1 x  18000
rice   3 x  12000
total 64000
```

```csharp
using System.Text.Json;

var profile = new Profile("Sari", new[] { "a", "b" }, true);
string json = JsonSerializer.Serialize(profile);
Console.WriteLine(json); // {"Name":"Sari","Tags":["a","b"],"Active":true}
Profile back = JsonSerializer.Deserialize<Profile>(json)!;
Console.WriteLine(back.Tags[1]); // b

record Profile(string Name, string[] Tags, bool Active);
```

<!-- quiz -->
1. What does `File.WriteAllText` do to an existing file?
   - [x] Replaces its contents
   - [ ] Appends
   - [ ] Throws
   > Use AppendAllText to add.
2. Why declare a StreamWriter with `using`?
   - [x] It is flushed and closed automatically, even on exceptions
   - [ ] It is faster
   - [ ] It is required to compile
   > IDisposable plus using.
3. What does reading a missing file with File.ReadAllText throw?
   - [x] FileNotFoundException
   - [ ] NullReferenceException
   - [ ] Nothing
   > Check File.Exists or catch it.
4. Which namespace converts objects to and from JSON in .NET?
   - [x] `System.Text.Json`
   - [ ] `System.IO`
   - [ ] `System.Linq`
   > JsonSerializer.Serialize and Deserialize.
<!-- /quiz -->
