---
title: Exam: Files and data formats
---

<!-- quiz -->
1. What does `File.ReadAllLines(path)` return?
   - [x] A string array, one element per line, without newlines
   - [ ] One string
   - [ ] A stream
   > ReadAllText returns one string.
2. Why write `using var writer = new StreamWriter(path);`?
   - [x] The file is flushed and closed at the end of the scope, even after an exception
   - [ ] It makes writing faster
   - [ ] It is required to open a file
   > Unflushed data may never reach the disk.
3. Which exception does opening a missing file for reading throw?
   - [x] FileNotFoundException
   - [ ] NullReferenceException
   - [ ] None, it returns null
   > File.Exists checks first.
<!-- /quiz -->

<!-- task -->
## Save and reload notes

Write every non-empty input line (after trimming spaces at both ends) to `notes.txt` as `<n>. <text>`. Then append the line `(<count> notes)` to the file. Finally read the file back and print it exactly.

```csharp starter
const string Path = "notes.txt";
var notes = new List<string>();
string? line;
while ((line = Console.ReadLine()) != null)
{
}
// your code here
```

```csharp solution
const string Path = "notes.txt";
var notes = new List<string>();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string text = line.Trim();
    if (text.Length > 0)
        notes.Add($"{notes.Count + 1}. {text}");
}
File.WriteAllLines(Path, notes);
File.AppendAllText(Path, $"({notes.Count} notes)\n");
Console.Write(File.ReadAllText(Path));
```

```tests
in:
buy rice

  call Budi  
out:
1. buy rice
2. call Budi
(2 notes)
---
in:
one
out:
1. one
(1 notes)
---
in:


x
y
z
out:
1. x
2. y
3. z
(3 notes)
```

<!-- explain -->
**Theory.** `File.WriteAllLines` creates or replaces the file and writes each string followed by a newline; `File.AppendAllText` opens the existing file, adds to its end and closes it. Each of these methods opens and closes the file itself, so nothing stays half-written.

**Practice.** `Console.Write` (not `WriteLine`) prints the file exactly, because its last line already ends with a newline.
<!-- /task -->

<!-- task -->
## CSV summary

The input is CSV text with a header `city,temp`. Save it to `temps.csv`, then read it back line by line, skipping the header. A line must have exactly two fields: a city and a number (with `.` for decimals); anything else counts as bad. Print `<city> avg <a>` per city with one decimal, sorted by city, then `bad lines: <n>`.

```csharp starter
using System.Globalization;

File.WriteAllText("temps.csv", Console.In.ReadToEnd());
var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
int bad = 0;
// your code here
Console.WriteLine($"bad lines: {bad}");
```

```csharp solution
using System.Globalization;

File.WriteAllText("temps.csv", Console.In.ReadToEnd());
var temps = new SortedDictionary<string, List<double>>(StringComparer.Ordinal);
int bad = 0;
foreach (string row in File.ReadLines("temps.csv").Skip(1))
{
    string[] f = row.Split(',');
    if (f.Length != 2 || !double.TryParse(f[1], NumberStyles.Float, CultureInfo.InvariantCulture, out double t))
    {
        bad++;
        continue;
    }
    if (!temps.TryGetValue(f[0], out var list))
        temps[f[0]] = list = new List<double>();
    list.Add(t);
}
foreach (var (city, list) in temps)
    Console.WriteLine($"{city} avg {list.Average():F1}");
Console.WriteLine($"bad lines: {bad}");
```

```tests
in:
city,temp
Jakarta,31
Bandung,24
Jakarta,33.6
out:
Bandung avg 24.0
Jakarta avg 32.3
bad lines: 0
---
in:
city,temp
Medan,x
Surabaya,32,1
Medan,30
out:
Medan avg 30.0
bad lines: 2
---
in:
city,temp
out:
bad lines: 0
```

<!-- explain -->
**Theory.** `File.ReadLines` reads the file lazily, one line at a time, so `Skip(1)` drops the header without loading everything first. `double.TryParse` with `CultureInfo.InvariantCulture` reads `33.6` the same on every machine; without it, a computer set to Indonesian would expect `33,6`.

**Practice.** `TryGetValue` followed by a one-time insert builds the per-city lists with a single lookup per row.
<!-- /task -->
