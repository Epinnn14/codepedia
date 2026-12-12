---
title: Kondisi dan keputusan
level: beginner
minutes: 25
summary: if, else if, dan else, operator ternary, pernyataan switch, switch expression dengan pattern, pattern relasional dan logis, serta is dengan type pattern.
---

## if dan else

`if (kondisi) { … } else if (…) { … } else { … }` menjalankan cabang pertama yang kondisinya benar. Kondisinya harus `bool`: C# tidak memperlakukan angka atau `null` sebagai benar atau salah. Ternary `kondisi ? a : b` memilih salah satu dari dua nilai.

```csharp run
foreach (int score in new[] { 92, 70, 69, 12, 101 })
{
    string grade;
    if (score < 0 || score > 100)
        grade = "invalid";
    else if (score >= 85)
        grade = "A";
    else if (score >= 70)
        grade = "B";
    else if (score >= 55)
        grade = "C";
    else
        grade = "D";
    Console.WriteLine($"{score} -> {grade}");
}
int items = 3;
Console.WriteLine($"{items} item{(items == 1 ? "" : "s")}");
```
```output
92 -> A
70 -> B
69 -> C
12 -> D
101 -> invalid
3 items
```

Compiler memeriksa bahwa `grade` diberi nilai di setiap jalur sebelum dicetak; menghapus `else` akan menjadi error kompilasi.

## Switch expression dan pattern

**Switch expression** `nilai switch { pattern => hasil, … }` mengembalikan nilai dan sering lebih jelas daripada rantai `if`. Pattern bisa berupa konstanta (`"stop"`), **relasional** (`>= 85`), digabung dengan `and`, `or`, `not`, atau menguji property dan tipe. `_` cocok dengan apa pun. Compiler memperingatkan ketika pattern-nya tidak mencakup semua nilai yang mungkin.

```csharp run
static string Grade(int score) => score switch
{
    < 0 or > 100 => "invalid",
    >= 85 => "A",
    >= 70 => "B",
    >= 55 => "C",
    _ => "D",
};

static decimal ShippingFee(string zone, double kg) => (zone, kg) switch
{
    ("local", <= 1) => 10000m,
    ("local", _) => 18000m,
    ("island", _) => 25000m * (decimal)Math.Ceiling(kg),
    _ => -1,
};

Console.WriteLine($"{Grade(92)} {Grade(55)} {Grade(-3)}");
Console.WriteLine($"{ShippingFee("local", 0.5)} {ShippingFee("island", 2.3)} {ShippingFee("moon", 1)}");

string command = "STOP";
switch (command.ToLower())
{
    case "start":
    case "go":
        Console.WriteLine("starting");
        break;
    case "stop":
        Console.WriteLine("stopping");
        break;
    default:
        Console.WriteLine("unknown");
        break;
}
```
```output
A C invalid
10000 75000 -1
stopping
```

**Tuple pattern** `(zone, kg)` melakukan switch atas dua nilai sekaligus. Pernyataan `switch` klasik juga bekerja pada string di C#; setiap `case` harus diakhiri `break` (atau `return`), dan C# tidak mengizinkan fall-through diam-diam dari satu case yang tidak kosong ke case berikutnya.

## Type pattern dengan is

`x is T t` menguji tipenya dan memberimu variabel bertipe dalam satu langkah. Digabung dengan property pattern (`{ Length: > 3 }`), ini menggantikan banyak cast dan pemeriksaan null.

```csharp run
object[] things = { 42, "hello", 3.5, null!, "hi", -7 };
foreach (object item in things)
{
    string description = item switch
    {
        int n when n < 0 => $"negative int {n}",
        int n => $"int {n}",
        string { Length: > 3 } s => $"long string \"{s}\"",
        string s => $"short string \"{s}\"",
        null => "nothing",
        _ => $"something else: {item}",
    };
    Console.WriteLine(description);
}
object maybe = "Bandung";
if (maybe is string city && city.StartsWith('B'))
    Console.WriteLine($"{city} starts with B");
```
```output
int 42
long string "hello"
something else: 3.5
nothing
short string "hi"
negative int -7
Bandung starts with B
```

<!-- quiz -->
1. Apakah `if (1) { … }` bisa dikompilasi di C#?
   - [x] Tidak, kondisinya harus bool
   - [ ] Ya
   - [ ] Hanya di kode unsafe
   > Tulis `if (n != 0)`.
2. Apa arti `_` di switch expression?
   - [x] Cocok dengan apa pun (bawaan)
   - [ ] Sebuah error
   - [ ] Hanya null
   > Taruh di akhir.
3. Apa yang dilakukan `x is string s`?
   - [x] Menguji tipenya dan mendeklarasikan s ketika cocok
   - [ ] Mengubah x menjadi string
   - [ ] Membandingkan teks
   > Type pattern.
4. Bisakah satu case di pernyataan switch jatuh ke case berikutnya?
   - [x] Hanya case kosong yang bisa berbagi badan; case yang tidak kosong butuh break
   - [ ] Ya, seperti C
   - [ ] Tidak pernah
   > Fall-through diam-diam adalah error kompilasi.
<!-- /quiz -->
