import sys, json, textwrap
R = {}
def C(s): return textwrap.dedent(s).strip('\n')

R['hello'] = C('Console.WriteLine("hello what can we build now?");')
R['comment'] = C('''
// A line comment runs to the end of the line.
/* A block comment can span lines. */

/// <summary>XML doc comments describe an API.</summary>
static int Area(int w, int h) => w * h;

Console.WriteLine(Area(2, 3));
''')
R['variable'] = C('''
int count = 3;
count += 1;
string name = "Sari";
var price = 12500.0; // inferred as double
Console.WriteLine($"{count} {name} {price}");
''')
R['constant'] = C('''
const int MaxUsers = 100;       // known at compile time
const decimal TaxRate = 0.11m;
Console.WriteLine($"{MaxUsers} {TaxRate} {Limits.Started:yyyy}");

static class Limits
{
    public static readonly DateTime Started = new(2026, 1, 1); // set once at run time
}
''')
R['types'] = C('''
int age = 25;           // also long, short, byte
double ratio = 4.5;     // also float
decimal price = 12_500.50m; // exact base-10, for money
bool ok = true;
char initial = 'S';
string name = "Sari";
long big = 8_100_000_000;
Console.WriteLine($"{age} {ratio} {price} {ok} {initial} {name} {big}");
''')
R['convert'] = C('''
int n = int.Parse("42");
bool ok = int.TryParse("4x", out int bad); // false instead of an exception
double x = double.Parse("3.5", System.Globalization.CultureInfo.InvariantCulture);
string s = 99.ToString();
int whole = (int)7.9; // cast truncates
Console.WriteLine($"{n + 1} {ok} {bad} {x * 2} {s}! {whole} {Math.Round(7.9)}");
''')
R['arithmetic'] = C('''
Console.WriteLine($"{7 + 2} {7 - 2} {7 * 2}");
Console.WriteLine($"{7 / 2} {7 % 2} {7 / 2.0} {Math.Pow(2, 10)}");
''')
R['logic'] = C('''
int age = 20;
bool member = false;
Console.WriteLine(age >= 18 && !member);
Console.WriteLine(age < 13 || member);
string? name = null;
Console.WriteLine(name?.Length ?? 0); // null-safe access with a fallback
''')
R['format'] = C('''
string name = "Sari";
double score = 92.456;
Console.WriteLine($"{name} scored {score:F1}");
Console.WriteLine($"[{name,-6}] [{42,5}] [{7:D3}] [{1234567:N0}]");
''')
R['string-ops'] = C('''
string s = "  Hello, World  ";
string t = s.Trim();
Console.WriteLine($"{t.ToUpper()} {t.Length} {t.Contains("World")} {t.Replace("World", "C#")}");
Console.WriteLine($"{t[..5]} {string.Join("-", t.Split(", "))} {t.IndexOf('W')}");
''')
R['read-line'] = C('''
Console.Write("Your name: ");
string name = Console.ReadLine() ?? "";
Console.WriteLine($"Hi, {name}!");
''')
R['if'] = C('''
int temp = 31;
if (temp > 30)
    Console.WriteLine("hot");
else if (temp > 20)
    Console.WriteLine("warm");
else
    Console.WriteLine("cool");
''')
R['match'] = C('''
string Describe(object value) => value switch
{
    0 => "zero",
    int n when n < 0 => "negative",
    int => "positive",
    string { Length: 0 } => "empty text",
    string s => $"text {s}",
    _ => "something else",
};

foreach (object v in new object[] { 0, -4, 9, "", "hi", 2.5 })
    Console.WriteLine(Describe(v));
''')
R['for-range'] = C('''
for (int i = 0; i < 5; i++)
    Console.Write($"{i} ");
Console.WriteLine();
for (int i = 10; i > 0; i -= 3)
    Console.Write($"{i} ");
Console.WriteLine();
''')
R['for-each'] = C('''
string[] fruits = { "apple", "mango", "salak" };
foreach (string fruit in fruits)
    Console.WriteLine(fruit);
foreach (var (fruit, i) in fruits.Select((f, i) => (f, i)))
    Console.WriteLine($"{i}: {fruit}");
''')
R['while'] = C('''
int n = 3;
while (n > 0)
{
    Console.WriteLine(n);
    n--;
}
Console.WriteLine("liftoff");
''')
R['function'] = C('''
static string Greet(string name, string greeting = "Hello") => $"{greeting}, {name}!";

static (int Min, int Max) Range(int[] xs) => (xs.Min(), xs.Max());

Console.WriteLine(Greet("Sari"));
Console.WriteLine(Greet("Budi", greeting: "Hi"));
var (lo, hi) = Range(new[] { 3, 9, 4 });
Console.WriteLine($"{lo} {hi}");
''')
R['lambda'] = C('''
Func<int, int> square = x => x * x;
Func<int, int, int> add = (a, b) => a + b;
int factor = 3;
Func<int, int> times = x => x * factor; // captures factor
Console.WriteLine($"{square(5)} {add(2, 3)} {times(4)}");
''')
R['list'] = C('''
var nums = new List<int> { 3, 1, 2 };
nums.Add(5);
nums.Insert(0, 9);
Console.WriteLine($"{string.Join(",", nums)} {nums.Count} {nums[0]} {nums[^1]}");
int[] fixedSize = new int[3]; // arrays have a fixed length
Console.WriteLine(fixedSize.Length);
''')
R['list-ops'] = C('''
var nums = new List<int> { 5, 3, 8, 1 };
nums.Sort();
Console.WriteLine(string.Join(",", nums));
nums.Reverse();
Console.WriteLine($"{string.Join(",", nums)} {nums.Contains(3)} {nums.IndexOf(8)}");
nums.Remove(3);
Console.WriteLine($"{string.Join(",", nums.Take(2))} {nums.Sum()}");
''')
R['map'] = C('''
var ages = new Dictionary<string, int> { ["Sari"] = 21, ["Budi"] = 25 };
ages["Cici"] = 19;
ages["Sari"]++;
Console.WriteLine($"{ages["Sari"]} {ages.ContainsKey("Dedi")} {ages.GetValueOrDefault("Dedi", -1)}");
foreach (var (name, age) in ages.OrderBy(kv => kv.Key))
    Console.WriteLine($"{name} {age}");
''')
R['set'] = C('''
var a = new HashSet<int> { 1, 2, 3, 3 };
var b = new HashSet<int> { 2, 3, 4 };
Console.WriteLine($"{a.Count} {a.Contains(2)} {a.Add(1)}");
var both = new HashSet<int>(a);
both.IntersectWith(b);
var all = new SortedSet<int>();
all.UnionWith(a);
all.UnionWith(b);
Console.WriteLine($"{string.Join(",", both.Order())} {string.Join(",", all)}");
''')
R['class'] = C('''
var account = new Account("Sari");
account.Deposit(100);
Console.WriteLine(account);

class Account(string owner)
{
    public string Owner { get; } = owner;
    public decimal Balance { get; private set; }

    public void Deposit(decimal amount) => Balance += amount;

    public override string ToString() => $"{Owner}: {Balance}";
}

record Point(int X, int Y); // value equality, ToString and with for free
''')
R['interface'] = C('''
var shapes = new List<IShape> { new Circle(1), new Square(2) };
foreach (IShape s in shapes)
    Console.WriteLine($"{s.Name} {s.Area():F2}");

interface IShape
{
    string Name { get; }
    double Area();
}

record Circle(double R) : IShape
{
    public string Name => "circle";
    public double Area() => Math.PI * R * R;
}

record Square(double Side) : IShape
{
    public string Name => "square";
    public double Area() => Side * Side;
}
''')
R['generic'] = C('''
static T Largest<T>(IEnumerable<T> items) where T : IComparable<T> =>
    items.Aggregate((best, x) => x.CompareTo(best) > 0 ? x : best);

var pair = new Pair<string, int>("age", 30);
Console.WriteLine($"{Largest(new[] { 3, 9, 4 })} {Largest(new[] { 1.5, 0.5 })} {pair}");

record Pair<TKey, TValue>(TKey Key, TValue Value);
''')
R['error'] = C('''
try
{
    int n = int.Parse("abc");
}
catch (FormatException)
{
    Console.WriteLine("not a number");
}
finally
{
    Console.WriteLine("always runs");
}
''')
R['raise'] = C('''
static decimal Withdraw(decimal balance, decimal amount)
{
    ArgumentOutOfRangeException.ThrowIfNegativeOrZero(amount);
    if (amount > balance)
        throw new InsufficientFundsException(balance);
    return balance - amount;
}

try
{
    Withdraw(50, 80);
}
catch (InsufficientFundsException e)
{
    Console.WriteLine($"{e.Message} ({e.Balance})");
}

class InsufficientFundsException(decimal balance) : Exception("insufficient funds")
{
    public decimal Balance { get; } = balance;
}
''')
R['import'] = C('''
using System.Text;              // a namespace
using static System.Console;    // static members without the class name
using Json = System.Text.Json.JsonSerializer; // an alias

var sb = new StringBuilder("built ");
sb.Append(3).Append(" parts");
WriteLine(sb);
// NuGet packages: dotnet add package Humanizer
''')
R['file'] = C('''
File.WriteAllText("notes.txt", "first\\n");
File.AppendAllText("notes.txt", "second\\n");
foreach (string line in File.ReadLines("notes.txt"))
    Console.WriteLine($"> {line}");
using (var writer = File.AppendText("notes.txt"))
    writer.WriteLine("third"); // closed at the end of the using
Console.WriteLine(File.ReadAllLines("notes.txt").Length);
''')
R['json'] = C('''
using System.Text.Json;

var user = new User("Sari", 21, ["admin"]);
string json = JsonSerializer.Serialize(user);
Console.WriteLine(json); // {"Name":"Sari","Age":21,"Roles":["admin"]}
User? back = JsonSerializer.Deserialize<User>(json);
Console.WriteLine(back?.Name);

record User(string Name, int Age, List<string> Roles);
''')
R['map-filter'] = C('''
int[] nums = { 1, 2, 3, 4, 5, 6 };
var squares = nums.Where(n => n % 2 == 0).Select(n => n * n);
Console.WriteLine(string.Join(" ", squares)); // 4 16 36
Console.WriteLine($"{nums.Sum()} {nums.Aggregate((a, b) => a * b)}");
var query = from n in nums where n > 3 select n * 10; // query syntax
Console.WriteLine(string.Join(" ", query));
''')
R['reference'] = C('''
var a = new List<int> { 1, 2, 3 };
var b = a;                   // the same list
var c = new List<int>(a);    // a copy
b[0] = 100;
Console.WriteLine($"{a[0]} {c[0]} {ReferenceEquals(a, b)}");
int x = 5;
int y = x; // value types copy the value
y++;
Console.WriteLine($"{x} {y}");
''')
R['concurrent'] = C('''
int counter = 0;
var tasks = Enumerable.Range(0, 3)
    .Select(_ => Task.Run(() =>
    {
        for (int k = 0; k < 1000; k++)
            Interlocked.Increment(ref counter);
    }))
    .ToList();
foreach (var t in tasks)
    t.Wait();
Console.WriteLine(counter);
// async code: await Task.WhenAll(tasks);
''')
R['assert'] = C('''
using System.Diagnostics;

static int Add(int a, int b) => a + b;

Debug.Assert(Add(2, 3) == 5); // runs in debug builds only
if (Add(-1, 1) != 0)
    throw new InvalidOperationException("Add is broken");
Console.WriteLine("all checks pass");
// unit tests: [Fact] public void Adds() => Assert.Equal(5, Add(2, 3));
''')

order = ['hello','comment','variable','constant','types','convert','arithmetic','logic','format','string-ops','read-line','if','match','for-range','for-each','while','function','lambda','list','list-ops','map','set','class','interface','generic','error','raise','import','file','json','map-filter','reference','concurrent','assert']
assert set(order) == set(R)
out = ['# C# reference', '', 'One short, complete program per concept. The Reference page shows these side by side with other languages.', '']
for k in order:
    out += [f'## {k}', '```csharp', R[k], '```', '']
text = '\n'.join(out)
assert '—' not in text
open('content/csharp/reference.md', 'w').write(text)
skip = {'json', 'assert'}
json.dump([[k, 'csharp', R[k], 'Sari\n'] for k in order if k in ('import','list-ops','set')], open('/tmp/csref.json', 'w'))
