---
title: Memory, references and copying
level: advanced
minutes: 30
summary: Value types and reference types, what assignment copies, shallow and deep copies, records and with, the garbage collector, IDisposable for non-memory resources, and Span<T>.
---

## Value types and reference types

A **value type** (`int`, `double`, `bool`, `struct`, `enum`) holds its data directly; assigning it copies the data. A **reference type** (`class`, `record`, array, `string`, `List<T>`) lives on the heap; a variable holds a **reference** to it, and assigning copies the reference, so both variables point at the same object. `ReferenceEquals(a, b)` tells you whether two variables point at the same object.

<!-- diagram: names-objects -->

```csharp run
int a = 5;
int b = a;
b++;
Console.WriteLine($"{a} {b}");

var list = new List<int> { 1, 2, 3 };
var alias = list;           // same object
alias.Add(4);
Console.WriteLine($"{list.Count} {ReferenceEquals(list, alias)}");

var copy = new List<int>(list); // a new list with the same items
copy.Add(5);
Console.WriteLine($"{list.Count} {copy.Count} {ReferenceEquals(list, copy)}");

static void AddItem(List<int> items) => items.Add(99);   // the caller sees this
static void Replace(List<int> items) => items = new List<int>(); // only the local copy of the reference
AddItem(list);
Replace(list);
Console.WriteLine(string.Join(",", list));
```
```output
5 6
4 True
4 5 False
1,2,3,4,99
```

A method receives a **copy of the reference**: it can change the object the caller sees (`AddItem`), but reassigning the parameter (`Replace`) only changes its own copy.

## Shallow and deep copies

Copying an object that contains references copies the references, not the objects behind them: a **shallow copy**. Both copies then share the inner list, and a change through one shows up in the other. A **deep copy** also copies the inner objects. Records with `with` make shallow copies too, so give records immutable members (or copy the collections yourself).

<!-- diagram: shallow-copy -->

```csharp run
var mine = new Playlist("road trip", new List<string> { "Bengawan Solo" });
var shallow = mine with { Name = "copy" };
shallow.Songs.Add("Kopi Dangdut");
Console.WriteLine($"{mine.Songs.Count} {shallow.Songs.Count} {ReferenceEquals(mine.Songs, shallow.Songs)}");

var deep = mine with { Name = "deep", Songs = new List<string>(mine.Songs) };
deep.Songs.Add("Rayuan Pulau Kelapa");
Console.WriteLine($"{mine.Songs.Count} {deep.Songs.Count}");

int[] numbers = { 1, 2, 3 };
int[] cloned = (int[])numbers.Clone();
cloned[0] = 100;
Console.WriteLine($"{numbers[0]} {cloned[0]}");

record Playlist(string Name, List<string> Songs);
```
```output
2 2 True
2 3
1 100
```

## The garbage collector and IDisposable

.NET frees memory automatically: the **garbage collector** reclaims objects that nothing references any more. You never call `free` or `delete`. Other resources (files, network connections, database handles) are not memory, so types that hold them implement `IDisposable`; `using` calls `Dispose` at the end of the scope. `Span<T>` is a view over part of an array without copying it, used in performance-sensitive code.

```csharp run
using (var a = new Resource("a"))
{
    using var b = new Resource("b");
    Console.WriteLine("using both");
} // b, then a, are disposed here

int[] data = { 10, 20, 30, 40 };
Span<int> middle = data.AsSpan(1, 2); // a view, not a copy
middle[0] = 99;
Console.WriteLine($"{string.Join(",", data)} {middle.Length}");

class Resource : IDisposable
{
    private readonly string _name;
    public Resource(string name)
    {
        _name = name;
        Console.WriteLine($"open {_name}");
    }
    public void Dispose() => Console.WriteLine($"dispose {_name}");
}
```
```output
open a
open b
using both
dispose b
dispose a
10,99,30,40 2
```

<!-- quiz -->
1. What does `var b = a;` copy when a is a List?
   - [x] The reference; both point at one list
   - [ ] The whole list
   - [ ] Nothing
   > new List<int>(a) makes a copy.
2. Can a method replace the caller's list by assigning to its parameter?
   - [x] No, it only changes its own copy of the reference
   - [ ] Yes
   - [ ] Only for arrays
   > Use ref if that is really needed.
3. What does `record with { … }` copy?
   - [x] A shallow copy: reference members are shared
   - [ ] A deep copy
   - [ ] Nothing
   > Copy inner collections yourself for independence.
4. What is IDisposable for when .NET has a garbage collector?
   - [x] Releasing non-memory resources like files promptly
   - [ ] Freeing memory
   - [ ] Nothing
   > using calls Dispose.
<!-- /quiz -->
