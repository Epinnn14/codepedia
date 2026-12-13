---
title: Mini project: a ledger with undo
---

A complete program that uses what the Advanced chapters teach: functions as values, references and copies, and keeping data correct when something goes wrong. There is no score here: the tests show what is still wrong, hints are there when you are stuck, and the explanation and a model solution appear when you are done.

<!-- task -->
## Ledger with undo

Keep the accounts of a small shop and answer commands, one per line (empty lines are ignored). Every account is a list of signed changes; its balance is their sum.

**Commands.**

- `open <name> <amount>` opens an account whose first change is `+amount`.
- `deposit <name> <amount>` adds `+amount`; `withdraw <name> <amount>` adds `-amount`.
- `transfer <from> <to> <amount>` adds `-amount` to the first account and `+amount` to the second.
- `undo` takes back the last command that changed something and prints `undone <that command>`, its words joined by single spaces. Several `undo` in a row go further back.
- `history <name>` prints `<name>: ` and the changes with their sign, joined by `, `, for example `sari: +100, -30, +20`.
- `report` prints `<name> <balance>` for every account, highest balance first and equal balances in alphabetical order, then `total <sum of all balances>`. With no accounts it prints `(no accounts)`.

The changing commands (open, deposit, withdraw, transfer) print nothing. After the last command print `accounts <how many>`.

**Errors** print one line, change nothing, and cannot be undone. Check in this order:

1. `error: unknown command <word>`,
2. `error: usage: <command and its words>` when the number of words is wrong, for example `usage: transfer <from> <to> <amount>` or `usage: undo`,
3. `error: bad amount <x>` when the amount is not a whole number from 1 to 999999 written with digits only,
4. `error: account exists <name>` (open), `error: no account <name>` (every other command, the first name first),
5. `error: same account` when a transfer names one account twice,
6. `error: insufficient funds <name>` when a withdraw or transfer would make a balance negative,
7. `error: nothing to undo`.

Build `undo` from snapshots: before a command changes anything, keep a copy of all accounts together with the command, and `undo` puts the last copy back. The copy must be deep (copy the lists, not only the map), or later changes will leak into it. Use your language's functional tools (map, filter, sum, sort with a key) for `history` and `report`.

```csharp starter
using System;
using System.Collections.Generic;
using System.Linq;

class LedgerException : Exception
{
    public LedgerException(string message) : base(message) { }
}

class Ledger
{
    public Dictionary<string, List<int>> Accounts = new(); // name -> signed changes
    public Stack<(string Line, Dictionary<string, List<int>> Before)> Undo = new();

    /// <summary>A deep copy: the lists are copied too, so later changes cannot reach it.</summary>
    public Dictionary<string, List<int>> Snapshot()
    {
        // your code here
        return Accounts;
    }

    public int Balance(string name)
    {
        // your code here
        return 0;
    }

    public List<string> Ranking()
    {
        // your code here
        return new List<string>();
    }
}

static class Program
{
    static readonly Dictionary<string, (string Usage, int Size)> Commands = new()
    {
        ["open"] = ("open <name> <amount>", 2),
        ["deposit"] = ("deposit <name> <amount>", 2),
        ["withdraw"] = ("withdraw <name> <amount>", 2),
        ["transfer"] = ("transfer <from> <to> <amount>", 3),
        ["undo"] = ("undo", 0),
        ["history"] = ("history <name>", 1),
        ["report"] = ("report", 0),
    };

    /// <summary>A whole number from 1 to 999999, written with digits only.</summary>
    static int Amount(string text)
    {
        // your code here
        return 0;
    }

    /// <summary>Carries out one command and returns the lines to print.</summary>
    static List<string> Run(Ledger ledger, string[] words)
    {
        // your code here
        return new List<string>();
    }

    static void Main()
    {
        var ledger = new Ledger();
        string? raw;
        while ((raw = Console.ReadLine()) != null)
        {
            var words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
            if (words.Length == 0) continue;
            try
            {
                foreach (var line in Run(ledger, words)) Console.WriteLine(line);
            }
            catch (LedgerException e)
            {
                Console.WriteLine($"error: {e.Message}");
            }
        }
        Console.WriteLine($"accounts {ledger.Accounts.Count}");
    }
}
```

```csharp solution
using System;
using System.Collections.Generic;
using System.Linq;

class LedgerException : Exception
{
    public LedgerException(string message) : base(message) { }
}

class Ledger
{
    public Dictionary<string, List<int>> Accounts = new(); // name -> signed changes
    public Stack<(string Line, Dictionary<string, List<int>> Before)> Undo = new();

    /// <summary>A deep copy: the lists are copied too, so later changes cannot reach it.</summary>
    public Dictionary<string, List<int>> Snapshot() =>
        Accounts.ToDictionary(kv => kv.Key, kv => new List<int>(kv.Value));

    public int Balance(string name) => Accounts[name].Sum();

    public List<int> Changes(string name) =>
        Accounts.TryGetValue(name, out var c) ? c : throw new LedgerException($"no account {name}");

    public List<string> Ranking() =>
        Accounts.Keys.OrderByDescending(Balance).ThenBy(n => n, StringComparer.Ordinal).ToList();
}

static class Program
{
    static readonly Dictionary<string, (string Usage, int Size)> Commands = new()
    {
        ["open"] = ("open <name> <amount>", 2),
        ["deposit"] = ("deposit <name> <amount>", 2),
        ["withdraw"] = ("withdraw <name> <amount>", 2),
        ["transfer"] = ("transfer <from> <to> <amount>", 3),
        ["undo"] = ("undo", 0),
        ["history"] = ("history <name>", 1),
        ["report"] = ("report", 0),
    };

    /// <summary>A whole number from 1 to 999999, written with digits only.</summary>
    static int Amount(string text)
    {
        if (text.Length < 1 || text.Length > 6 || !text.All(c => c >= '0' && c <= '9') || int.Parse(text) < 1)
            throw new LedgerException($"bad amount {text}");
        return int.Parse(text);
    }

    /// <summary>Carries out one command and returns the lines to print.</summary>
    static List<string> Run(Ledger ledger, string[] words)
    {
        string command = words[0];
        string[] args = words[1..];
        if (!Commands.TryGetValue(command, out var spec)) throw new LedgerException($"unknown command {command}");
        if (args.Length != spec.Size) throw new LedgerException($"usage: {spec.Usage}");
        var acc = ledger.Accounts;
        switch (command)
        {
            case "undo":
                if (ledger.Undo.Count == 0) throw new LedgerException("nothing to undo");
                var (line, before) = ledger.Undo.Pop();
                ledger.Accounts = before;
                return new List<string> { $"undone {line}" };
            case "history":
                return new List<string> { $"{args[0]}: " + string.Join(", ", ledger.Changes(args[0]).Select(c => c > 0 ? $"+{c}" : $"{c}")) };
            case "report":
                if (acc.Count == 0) return new List<string> { "(no accounts)" };
                var lines = ledger.Ranking().Select(n => $"{n} {ledger.Balance(n)}").ToList();
                lines.Add($"total {acc.Keys.Sum(ledger.Balance)}");
                return lines;
        }
        int a = Amount(args[^1]);
        var snapshot = ledger.Snapshot();
        switch (command)
        {
            case "open":
                if (acc.ContainsKey(args[0])) throw new LedgerException($"account exists {args[0]}");
                acc[args[0]] = new List<int> { a };
                break;
            case "deposit":
                ledger.Changes(args[0]).Add(a);
                break;
            case "withdraw":
                var c = ledger.Changes(args[0]);
                if (ledger.Balance(args[0]) < a) throw new LedgerException($"insufficient funds {args[0]}");
                c.Add(-a);
                break;
            default:
                var from = ledger.Changes(args[0]);
                var to = ledger.Changes(args[1]);
                if (args[0] == args[1]) throw new LedgerException("same account");
                if (ledger.Balance(args[0]) < a) throw new LedgerException($"insufficient funds {args[0]}");
                from.Add(-a);
                to.Add(a);
                break;
        }
        ledger.Undo.Push((string.Join(" ", words), snapshot));
        return new List<string>();
    }

    static void Main()
    {
        var ledger = new Ledger();
        string? raw;
        while ((raw = Console.ReadLine()) != null)
        {
            var words = raw.Split((char[]?)null, StringSplitOptions.RemoveEmptyEntries);
            if (words.Length == 0) continue;
            try
            {
                foreach (var line in Run(ledger, words)) Console.WriteLine(line);
            }
            catch (LedgerException e)
            {
                Console.WriteLine($"error: {e.Message}");
            }
        }
        Console.WriteLine($"accounts {ledger.Accounts.Count}");
    }
}
```

```tests
in:
open sari 100
open budi 50
deposit budi 70
withdraw sari 30
transfer budi sari 20
history sari
history budi
report
out:
sari: +100, -30, +20
budi: +50, +70, -20
budi 100
sari 90
total 190
accounts 2
---
in:
open ana 10
withdraw ana 11
transfer ana ana 5
transfer ana zed 5
deposit zed 1
open ana 5
deposit ana -3
deposit ana 0
withdraw  ana  4
history ana
fly away
out:
error: insufficient funds ana
error: same account
error: no account zed
error: no account zed
error: account exists ana
error: bad amount -3
error: bad amount 0
ana: +10, -4
error: unknown command fly
accounts 1
---
in:
undo
open x 5
open y 5
deposit x 10
undo
undo
report
history y
undo
report
undo
out:
error: nothing to undo
undone deposit x 10
undone open y 5
x 5
total 5
error: no account y
undone open x 5
(no accounts)
error: nothing to undo
accounts 0
---
in:
open a 7
open b 9
open c 7
transfer b c 2
report
undo extra
report now
history
transfer a b
undo
report
out:
c 9
a 7
b 7
total 23
error: usage: undo
error: usage: report
error: usage: history <name>
error: usage: transfer <from> <to> <amount>
undone transfer b c 2
b 9
a 7
c 7
total 23
accounts 3
```

<!-- explain -->
**Theory.** `undo` works because every change is preceded by a snapshot of the whole ledger, and a snapshot is only safe when it shares nothing with the live data. A map holds references to its lists: copying only the map gives a new map that points at the same lists, so the next deposit would change the "old" copy too, and `undo` would bring back a state that already contains the change. A deep copy copies every list as well. (In C the arrays live inside the struct, so copying the struct is already deep; in PHP arrays are copied when assigned; in Rust `clone` copies everything it owns.) The second idea is to check everything before changing anything: a transfer that fails half way would leave money missing, so every check runs first and the two changes happen together at the end.

**Practice.** Keep the order of the checks exactly as listed; the tests depend on it, and it is the order a reader expects (is this a command, is it complete, is the amount sensible, do the accounts exist, does the money cover it). Take the snapshot before the first change but push it only after the command succeeded, so a failed command can never be undone. A balance is `sum` over the changes, `history` is a `map` from each change to its signed text joined with `, `, and the ranking is one sort with two keys: the negative balance, then the name.
<!-- /task -->
