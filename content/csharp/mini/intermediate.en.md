---
title: Mini project: a gradebook
---

A complete program that uses what the Intermediate chapters teach: lists, maps, classes or structs, and errors. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Gradebook

Keep the scores of a class and answer commands, one per line (empty lines are ignored).

**Commands.**

- `add <name> <score>` adds a score from 0 to 100 to a student, creating the student the first time. It prints nothing.
- `remove <name>` removes a student and prints `removed <name>`.
- `top <k>` prints `top: ` and the names of the first k students in the ranking, joined by `, `.
- `report` prints one line per student, in ranking order: `<name> avg <average> best <highest score> n <number of scores>`.

After the last command print `students <how many>`.

**Ranking.** Highest average first; equal averages in alphabetical order of name.

**Average.** One decimal, rounded half up, with whole numbers only: compute `a10 = (sum * 10 + n / 2) / n` with integer division, then print `a10 / 10`, a dot and `a10 % 10`. Scores 1, 2 and 2 give `1.7`.

**Errors** print one line, and the program carries on with the next command:

- `error: bad score <x>` when the score is not a whole number from 0 to 100,
- `error: no student <name>` when `remove` names an unknown student,
- `error: bad number <k>` when k is not a whole number of at least 1,
- `error: usage: add <name> <score>` (or `usage: remove <name>`, `usage: top <k>`) when a command has the wrong number of words,
- `error: unknown command <word>` for anything else.

`top` and `report` print `(no students)` when the gradebook is empty.

Build it from three parts: a student type (name, scores, average, report line), a gradebook type that keeps the students in a map, and a `run` function that carries out one command and returns the lines to print. Report problems as errors (exceptions, or error values in Go, Rust, C and C++) and print them in one place, the main loop.

```csharp starter
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10()
    {
        // your code here
        return 0;
    }

    public string Line()
    {
        // your code here
        return Name;
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    public void Add(string name, string text)
    {
        // your code here
    }

    public void Remove(string name)
    {
        // your code here
    }

    public List<Student> Ranking()
    {
        // your code here
        return new();
    }
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        // your code here
        return new();
    }
}
```

```csharp solution
var book = new Gradebook();
string? raw;
while ((raw = Console.ReadLine()) != null)
{
    string[] words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
    if (words.Length == 0)
        continue;
    try
    {
        foreach (string line in Commands.Run(book, words))
            Console.WriteLine(line);
    }
    catch (GradeException e)
    {
        Console.WriteLine($"error: {e.Message}");
    }
}
Console.WriteLine($"students {book.Count}");

class GradeException(string message) : Exception(message);

class Student(string name)
{
    public string Name { get; } = name;
    public List<int> Scores { get; } = new();

    // Ten times the average, rounded half up: 85.5 is 855.
    public int Average10() => (Scores.Sum() * 10 + Scores.Count / 2) / Scores.Count;

    public string Line()
    {
        int a = Average10();
        return $"{Name} avg {a / 10}.{a % 10} best {Scores.Max()} n {Scores.Count}";
    }
}

class Gradebook
{
    private readonly Dictionary<string, Student> _students = new();
    public int Count => _students.Count;

    // the value of a short run of digits, or -1
    public static int Whole(string text) =>
        text.Length is > 0 and <= 6 && text.All(char.IsAsciiDigit) ? int.Parse(text) : -1;

    public void Add(string name, string text)
    {
        int score = Whole(text);
        if (score is < 0 or > 100)
            throw new GradeException($"bad score {text}");
        if (!_students.TryGetValue(name, out var student))
            _students[name] = student = new Student(name);
        student.Scores.Add(score);
    }

    public void Remove(string name)
    {
        if (!_students.Remove(name))
            throw new GradeException($"no student {name}");
    }

    public List<Student> Ranking() =>
        _students.Values.OrderByDescending(s => s.Average10()).ThenBy(s => s.Name, StringComparer.Ordinal).ToList();
}

static class Commands
{
    // Carries out one command and returns the lines to print.
    public static List<string> Run(Gradebook book, string[] words)
    {
        string command = words[0];
        int args = words.Length - 1;
        switch (command)
        {
            case "add":
                if (args != 2)
                    throw new GradeException("usage: add <name> <score>");
                book.Add(words[1], words[2]);
                return [];
            case "remove":
                if (args != 1)
                    throw new GradeException("usage: remove <name>");
                book.Remove(words[1]);
                return [$"removed {words[1]}"];
            case "top":
            {
                if (args != 1)
                    throw new GradeException("usage: top <k>");
                int k = Gradebook.Whole(words[1]);
                if (k < 1)
                    throw new GradeException($"bad number {words[1]}");
                var names = book.Ranking().Take(k).Select(s => s.Name).ToList();
                return names.Count == 0 ? ["(no students)"] : [$"top: {string.Join(", ", names)}"];
            }
            case "report":
            {
                var lines = book.Ranking().Select(s => s.Line()).ToList();
                return lines.Count == 0 ? ["(no students)"] : lines;
            }
            default:
                throw new GradeException($"unknown command {command}");
        }
    }
}
```

```tests
in:
add sari 90
add budi 70
add sari 81
add budi 75
report
out:
sari avg 85.5 best 90 n 2
budi avg 72.5 best 75 n 2
students 2
---
in:
add cici 101
add cici abc
add cici 60
remove dedi
remove cici
report
dance
out:
error: bad score 101
error: bad score abc
error: no student dedi
removed cici
(no students)
error: unknown command dance
students 0
---
in:
add ana 80
add zed 80
add bob 95
add bob 64
top 2
report
out:
top: ana, zed
ana avg 80.0 best 80 n 1
zed avg 80.0 best 80 n 1
bob avg 79.5 best 95 n 2
students 3
---
in:
add x 1
add x 2
add x 2
top 0
top 5
report
add
out:
error: bad number 0
top: x
x avg 1.7 best 2 n 3
error: usage: add <name> <score>
students 1
```

<!-- explain -->
**Theory.** Each part has one job. A student knows its own scores and how to describe itself, so the rounding rule for the average lives in exactly one method. The gradebook owns the map from name to student: adding finds or creates the student, removing checks the name exists, and the ranking is a sort with two keys (average descending, then name ascending). `run` is the only part that knows the command words, and it never prints errors itself: it reports them, and the main loop turns every one into an `error:` line. That is why one bad command never stops the program.

**Practice.** Check the number of words before using them, and check that a score contains only digits before converting it, so `abc` or `-5` become a clean error instead of a crash. Keep the average as the whole number `a10` until the moment you print it; dividing with decimals and formatting afterwards rounds differently in different languages. For the ranking, sort by the negative average (or compare the averages the other way round) and then by name.
<!-- /task -->
