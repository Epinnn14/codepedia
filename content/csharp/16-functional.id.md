---
title: Pemrograman fungsional
level: advanced
minutes: 30
summary: Lambda, delegate Func dan Action, closure, sintaks method LINQ dengan Where, Select, OrderBy, GroupBy, dan Aggregate, eksekusi tertunda, dan sintaks query.
---

## Lambda dan delegate

**Lambda** `x => x * 2` adalah fungsi sebaris. Tipenya adalah **delegate**: `Func<int, int>` menerima int dan mengembalikan int, `Action<string>` menerima string dan tidak mengembalikan apa pun, `Predicate<T>` mengembalikan `bool`. Lambda bisa **menangkap** variabel dari tempat ia ditulis (closure); yang ditangkap adalah variabelnya sendiri, jadi perubahan kemudian terlihat olehnya.

```csharp run
Func<int, int> square = x => x * x;
Func<decimal, decimal, decimal> withTax = (price, rate) => price * (1 + rate);
Action<string> shout = s => Console.WriteLine(s.ToUpper() + "!");
Console.WriteLine($"{square(5)} {withTax(10_000m, 0.11m)}");
shout("halo");

static int ApplyTwice(Func<int, int> f, int x) => f(f(x));
static Func<int, int> MakeAdder(int n) => x => x + n;
Console.WriteLine($"{ApplyTwice(x => x * 3, 2)} {ApplyTwice(MakeAdder(5), 1)}");

int calls = 0;
Func<int, int> counted = x => { calls++; return x * 2; };
counted(1);
counted(2);
Console.WriteLine($"calls {calls}");

var steps = new List<Func<string, string>> { s => s.Trim(), s => s.ToUpper(), s => s + "!" };
string text = "  hello ";
foreach (var step in steps)
    text = step(text);
Console.WriteLine(text);
```
```output
25 11100.00
HALO!
18 11
calls 2
HELLO!
```

## LINQ

**LINQ** (Language-Integrated Query) adalah sekumpulan method pada `IEnumerable<T>` apa pun: `Where` menyaring, `Select` memetakan, `OrderBy`/`ThenBy` mengurutkan, `GroupBy` mengelompokkan, `Sum`, `Count`, `Average`, `Max`, dan `Aggregate` mereduksi, `Any`/`All` menguji, `First`, `Take`, dan `Skip` memotong. Ketika dirangkai, semuanya terbaca seperti kalimat yang menggambarkan hasilnya.

<!-- diagram: pipeline -->

```csharp run
var orders = new List<Order>
{
    new("ana", 50_000m, "paid"), new("budi", 20_000m, "cancelled"),
    new("ana", 75_000m, "paid"), new("cici", 75_000m, "paid"),
};
var paid = orders.Where(o => o.Status == "paid").ToList();
Console.WriteLine($"paid total {paid.Sum(o => o.Amount):N0}");
Console.WriteLine($"customers {string.Join(",", paid.Select(o => o.Customer).Distinct().OrderBy(c => c))}");
Console.WriteLine($"any over 70k? {orders.Any(o => o.Amount > 70_000m)} all paid? {orders.All(o => o.Status == "paid")}");

var perCustomer = paid.GroupBy(o => o.Customer)
                      .Select(g => new { Customer = g.Key, Total = g.Sum(o => o.Amount), Count = g.Count() })
                      .OrderByDescending(x => x.Total);
foreach (var c in perCustomer)
    Console.WriteLine($"{c.Customer}: {c.Count} order(s), {c.Total:N0}");
int product = Enumerable.Range(1, 5).Aggregate(1, (acc, n) => acc * n);
Console.WriteLine(product);

record Order(string Customer, decimal Amount, string Status);
```
```output
paid total 200,000
customers ana,cici
any over 70k? True all paid? False
ana: 2 order(s), 125,000
cici: 1 order(s), 75,000
120
```

`new { Customer = …, Total = … }` membuat **anonymous type**, praktis di dalam query.

## Eksekusi tertunda

Sebagian besar method LINQ tidak berjalan ketika dipanggil: mereka membangun pipeline yang berjalan ketika kamu menelusurinya atau memanggil sesuatu seperti `ToList`, `Count`, atau `Sum`. Ini membuatnya efisien (tanpa list perantara) tetapi berarti query berjalan **lagi** setiap kali ditelusuri dan melihat data sebagaimana keadaannya saat itu. Panggil `ToList()` untuk mengambil potret.

```csharp run
var numbers = new List<int> { 1, 2, 3 };
int evaluated = 0;
var doubled = numbers.Select(n => { evaluated++; return n * 2; });
Console.WriteLine($"after Select: {evaluated} evaluated");

numbers.Add(4);
Console.WriteLine($"{string.Join(",", doubled)} ({evaluated} evaluated)");
var snapshot = doubled.ToList();
numbers.Add(5);
Console.WriteLine($"query {string.Join(",", doubled)} vs snapshot {string.Join(",", snapshot)}");

var firstBig = Enumerable.Range(1, 1_000_000).Select(n => n * n).First(n => n > 50);
Console.WriteLine(firstBig);

var query = from n in numbers
            where n % 2 == 1
            orderby n descending
            select n * 10;
Console.WriteLine(string.Join(",", query));
```
```output
after Select: 0 evaluated
2,4,6,8 (4 evaluated)
query 2,4,6,8,10 vs snapshot 2,4,6,8
64
50,30,10
```

`First(n => n > 50)` berhenti setelah kuadrat kedelapan, jadi rentang sejuta elemen itu tidak pernah dibangun seluruhnya. Query terakhir memakai **sintaks query** (`from … where … select`), yang diubah compiler menjadi pemanggilan method yang sama.

<!-- quiz -->
1. Tipe apa `x => x * 2` ketika diberikan ke `Func<int, int>`?
   - [x] Delegate yang menerima int dan mengembalikan int
   - [ ] Sebuah int
   - [ ] Sebuah class
   > Action tidak mengembalikan apa pun.
2. Kapan `list.Select(f)` memanggil f?
   - [x] Ketika hasilnya ditelusuri
   - [ ] Segera
   - [ ] Tidak pernah
   > Eksekusi tertunda.
3. Mengapa memanggil ToList() pada sebuah query?
   - [x] Untuk menjalankannya sekali dan menyimpan potret hasilnya
   - [ ] Untuk mengurutkannya
   - [ ] Diwajibkan
   > Jika tidak, ia berjalan ulang setiap kali.
4. Apa yang ditangkap lambda dari luar?
   - [x] Variabelnya sendiri, jadi perubahan kemudian terlihat
   - [ ] Salinan saat dibuat
   - [ ] Tidak ada
   > Itulah closure.
<!-- /quiz -->
