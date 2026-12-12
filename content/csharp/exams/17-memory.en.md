---
title: Exam: Memory, references and copying
---

<!-- quiz -->
1. After `var b = a;` where a is a `List<int>`, what does `b.Add(1)` change?
   - [x] The one list both variables refer to
   - [ ] Only b
   - [ ] Nothing
   > Assignment copies the reference.
2. When is an object's memory freed in .NET?
   - [x] Some time after nothing references it, by the garbage collector
   - [ ] When you call delete
   - [ ] At the end of the method
   > Dispose is for other resources, not memory.
3. What does assigning a `struct` variable copy?
   - [x] All of its fields
   - [ ] A reference
   - [ ] Nothing
   > Structs are value types.
<!-- /quiz -->

<!-- task -->
## Linked stack

Implement a stack of ints as a linked list: `class Node(int value, Node? next)` with read-only properties, and a class `LinkedStack` holding the top node and a count. Provide `Push`, `int? Pop()`, `int? Peek()` and `Count`. Each input line is `push N`, `pop` or `peek`; print `popped <n>` / `peeked <n>` or `empty`. At the end print `left <count>`. Do not use the built-in `Stack<T>`.

```csharp starter
var stack = new LinkedStack();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
}
Console.WriteLine($"left {stack.Count}");

class Node(int value, Node? next)
{
    public int Value { get; } = value;
    public Node? Next { get; } = next;
}

class LinkedStack
{
    // your code here
    public int Count { get; private set; }
}
```

```csharp solution
var stack = new LinkedStack();
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ');
    switch (p[0])
    {
        case "push":
            stack.Push(int.Parse(p[1]));
            break;
        case "pop":
            Console.WriteLine(stack.Pop() is int popped ? $"popped {popped}" : "empty");
            break;
        default:
            Console.WriteLine(stack.Peek() is int peeked ? $"peeked {peeked}" : "empty");
            break;
    }
}
Console.WriteLine($"left {stack.Count}");

class Node(int value, Node? next)
{
    public int Value { get; } = value;
    public Node? Next { get; } = next;
}

class LinkedStack
{
    private Node? _top;
    public int Count { get; private set; }

    public void Push(int value)
    {
        _top = new Node(value, _top);
        Count++;
    }

    public int? Pop()
    {
        if (_top is null)
            return null;
        int value = _top.Value;
        _top = _top.Next;
        Count--;
        return value;
    }

    public int? Peek() => _top?.Value;
}
```

```tests
in:
push 1
push 2
peek
pop
pop
pop
out:
peeked 2
popped 2
popped 1
empty
left 0
---
in:
peek
push 5
push 6
push 7
pop
out:
empty
popped 7
left 2
---
in:
push -3
out:
left 1
```

<!-- explain -->
**Theory.** Each `Node` holds a **reference** to the next one, so the stack is a chain of objects on the heap. Pushing creates a node pointing at the old top; popping moves `_top` to `_top.Next`. The popped node is no longer referenced, so the garbage collector frees it later; there is no `delete`.

**Practice.** `int?` (a nullable value type) says "maybe no value" without a magic number, and `_top?.Value` gives `null` for an empty stack in one expression.
<!-- /task -->

<!-- task -->
## Shared playlist

Two users share one playlist: `userA` and `userB` are two variables that refer to the same `List<string>`. Each input line is `<user> add <song>`, `<user> remove <song>` or `<user> show` with user `a` or `b` (songs may contain spaces). Always go through the variable of the user named on the line. `remove` deletes the first match or prints `not found`; `show` prints `<user>: <songs joined by ", ">` or `<user>: empty`. Finish with `same <True|False>` from `ReferenceEquals(userA, userB)`.

```csharp starter
var userA = new List<string>();
var userB = userA;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ', 3);
    List<string> playlist = p[0] == "a" ? userA : userB;
    // your code here
}
Console.WriteLine($"same {ReferenceEquals(userA, userB)}");
```

```csharp solution
var userA = new List<string>();
var userB = userA;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ', 3);
    List<string> playlist = p[0] == "a" ? userA : userB;
    switch (p[1])
    {
        case "add":
            playlist.Add(p[2]);
            break;
        case "remove":
            if (!playlist.Remove(p[2]))
                Console.WriteLine("not found");
            break;
        default:
            Console.WriteLine($"{p[0]}: {(playlist.Count == 0 ? "empty" : string.Join(", ", playlist))}");
            break;
    }
}
Console.WriteLine($"same {ReferenceEquals(userA, userB)}");
```

```tests
in:
a add Bengawan Solo
b add Rayuan Pulau Kelapa
a show
out:
a: Bengawan Solo, Rayuan Pulau Kelapa
same True
---
in:
b show
a remove X
out:
b: empty
not found
same True
---
in:
a add x
b remove x
a show
b add y
b add y
a remove y
b show
out:
a: empty
b: y
same True
```

<!-- explain -->
**Theory.** `var userB = userA;` copies the reference, not the list, so a song added through `b` is visible through `a`. That sharing is often exactly what you want; when it is not, copy with `new List<string>(userA)`. `List<T>.Remove` removes the first match and returns `false` when there was none.

**Practice.** `Split(' ', 3)` stops after three pieces, so a song title with spaces stays in one piece.
<!-- /task -->
