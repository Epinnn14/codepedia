---
title: Ujian: Memori, referensi, dan penyalinan
---

<!-- quiz -->
1. Setelah `var b = a;` dengan a sebuah `List<int>`, apa yang diubah `b.Add(1)`?
   - [x] Satu list yang dirujuk kedua variabel
   - [ ] Hanya b
   - [ ] Tidak ada
   > Assignment menyalin referensinya.
2. Kapan memori sebuah objek dibebaskan di .NET?
   - [x] Beberapa saat setelah tidak ada yang merujuknya, oleh garbage collector
   - [ ] Saat kamu memanggil delete
   - [ ] Di akhir method
   > Dispose untuk sumber daya lain, bukan memori.
3. Apa yang disalin ketika memberikan variabel `struct`?
   - [x] Semua field-nya
   - [ ] Sebuah referensi
   - [ ] Tidak ada
   > Struct adalah tipe nilai.
<!-- /quiz -->

<!-- task -->
## Stack berantai

Implementasikan stack berisi int sebagai linked list: `class Node(int value, Node? next)` dengan property hanya-baca, dan class `LinkedStack` yang memegang node teratas dan jumlahnya. Sediakan `Push`, `int? Pop()`, `int? Peek()`, dan `Count`. Setiap baris input berisi `push N`, `pop`, atau `peek`; cetak `popped <n>` / `peeked <n>` atau `empty`. Di akhir cetak `left <jumlah>`. Jangan memakai `Stack<T>` bawaan.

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
    // tulis kodemu di sini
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
**Teori.** Setiap `Node` menyimpan **referensi** ke node berikutnya, jadi stack-nya adalah rantai objek di heap. Push membuat node yang menunjuk ke puncak lama; pop memindahkan `_top` ke `_top.Next`. Node yang di-pop tidak dirujuk lagi, jadi garbage collector membebaskannya nanti; tidak ada `delete`.

**Praktik.** `int?` (tipe nilai nullable) menyatakan "mungkin tidak ada nilai" tanpa bilangan ajaib, dan `_top?.Value` memberi `null` untuk stack kosong dalam satu ekspresi.
<!-- /task -->

<!-- task -->
## Playlist bersama

Dua pengguna berbagi satu playlist: `userA` dan `userB` adalah dua variabel yang merujuk ke `List<string>` yang sama. Setiap baris input berisi `<user> add <lagu>`, `<user> remove <lagu>`, atau `<user> show` dengan user `a` atau `b` (lagu boleh berisi spasi). Selalu lewat variabel milik user yang disebut di baris itu. `remove` menghapus kecocokan pertama atau mencetak `not found`; `show` mencetak `<user>: <lagu digabung ", ">` atau `<user>: empty`. Akhiri dengan `same <True|False>` dari `ReferenceEquals(userA, userB)`.

```csharp starter
var userA = new List<string>();
var userB = userA;
string? line;
while ((line = Console.ReadLine()) != null)
{
    string[] p = line.Split(' ', 3);
    List<string> playlist = p[0] == "a" ? userA : userB;
    // tulis kodemu di sini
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
**Teori.** `var userB = userA;` menyalin referensinya, bukan list-nya, jadi lagu yang ditambah lewat `b` terlihat lewat `a`. Berbagi seperti itu sering kali memang yang diinginkan; jika tidak, salin dengan `new List<string>(userA)`. `List<T>.Remove` menghapus kecocokan pertama dan mengembalikan `false` jika tidak ada.

**Praktik.** `Split(' ', 3)` berhenti setelah tiga potong, jadi judul lagu yang berisi spasi tetap utuh.
<!-- /task -->
