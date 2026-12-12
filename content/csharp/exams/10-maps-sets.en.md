---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. What does `dict["x"]` do when the key is missing?
   - [x] Throws KeyNotFoundException
   - [ ] Returns the default value
   - [ ] Adds the key
   > Use TryGetValue or GetValueOrDefault.
2. What does `set.Add(x)` return when x is already in a HashSet?
   - [x] false
   - [ ] true
   - [ ] It throws
   > Dictionary.Add would throw for a duplicate key.
3. Which collection keeps its keys sorted?
   - [x] SortedDictionary
   - [ ] Dictionary
   - [ ] HashSet
   > Dictionary order is not guaranteed.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all text. Count words case-insensitively, where a word is a run of ASCII letters (anything else separates words). Print the 3 most frequent as `<word> <count>` in lower case, ties broken alphabetically. Print fewer if there are fewer distinct words.

```csharp starter
string text = Console.In.ReadToEnd();
var counts = new Dictionary<string, int>();
// your code here
```

```csharp solution
string text = Console.In.ReadToEnd();
var counts = new Dictionary<string, int>();
var word = new StringBuilder();
foreach (char c in text + " ")
{
    if (char.IsAsciiLetter(c))
    {
        word.Append(char.ToLowerInvariant(c));
    }
    else if (word.Length > 0)
    {
        string w = word.ToString();
        counts[w] = counts.GetValueOrDefault(w) + 1;
        word.Clear();
    }
}
var top = counts.OrderByDescending(kv => kv.Value).ThenBy(kv => kv.Key, StringComparer.Ordinal).Take(3);
foreach (var (w, n) in top)
    Console.WriteLine($"{w} {n}");
```

```tests
in:
the cat and the hat. The END
out:
the 3
and 1
cat 1
---
in:
Go go GO!
rust
out:
go 3
rust 1
---
in:
it's a dog-eat-dog world, a dog's world
out:
dog 3
a 2
s 2
```

<!-- explain -->
**Theory.** `counts[w] = counts.GetValueOrDefault(w) + 1` reads 0 for a new word and stores the increment, all without a separate `ContainsKey`. `OrderByDescending(...).ThenBy(...)` sorts by count, then by word; `Take(3)` stops after three. Appending a space to the text makes the last word end like the others.

**Practice.** `StringComparer.Ordinal` compares by character codes, which gives plain alphabetical order for lower-case ASCII on every machine, and a `KeyValuePair` can be deconstructed into `(w, n)` in `foreach`.
<!-- /task -->

<!-- task -->
## Class overlap

The first line lists students in class A, the second in class B (names separated by spaces; a line may be empty; names may repeat). Print `both: …`, `only A: …`, `only B: …`, each with names sorted and separated by `, `, or `-` when empty. Use `HashSet<string>` and its set operations.

```csharp starter
static HashSet<string> ReadSet() =>
    new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

HashSet<string> a = ReadSet();
HashSet<string> b = ReadSet();
// your code here
```

```csharp solution
static HashSet<string> ReadSet() =>
    new HashSet<string>((Console.ReadLine() ?? "").Split(' ', StringSplitOptions.RemoveEmptyEntries));

static string Show(IEnumerable<string> names)
{
    var sorted = names.OrderBy(n => n, StringComparer.Ordinal).ToList();
    return sorted.Count == 0 ? "-" : string.Join(", ", sorted);
}

HashSet<string> a = ReadSet();
HashSet<string> b = ReadSet();
var both = new HashSet<string>(a);
both.IntersectWith(b);
var onlyA = new HashSet<string>(a);
onlyA.ExceptWith(b);
var onlyB = new HashSet<string>(b);
onlyB.ExceptWith(a);
Console.WriteLine($"both: {Show(both)}");
Console.WriteLine($"only A: {Show(onlyA)}");
Console.WriteLine($"only B: {Show(onlyB)}");
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only A: budi
only B: dedi
---
in:
x x y
y
out:
both: y
only A: x
only B: -
---
in:

zed amy
out:
both: -
only A: -
only B: amy, zed
```

<!-- explain -->
**Theory.** A `HashSet` drops duplicates as it is built, so `x x y` becomes `{x, y}`. `IntersectWith` and `ExceptWith` change the set they are called on, so each result starts as a copy (`new HashSet<string>(a)`) to keep `a` and `b` intact. A hash set has no order, so the names are sorted only for printing.

**Practice.** One `Show` helper handles sorting, joining and the `-` case for all three lines.
<!-- /task -->
