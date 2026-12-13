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

```java starter
import java.util.*;

public class Main {
    static class LedgerException extends Exception {
        LedgerException(String message) { super(message); }
    }

    static final Map<String, String> USAGE = Map.of(
        "open", "open <name> <amount>",
        "deposit", "deposit <name> <amount>",
        "withdraw", "withdraw <name> <amount>",
        "transfer", "transfer <from> <to> <amount>",
        "undo", "undo",
        "history", "history <name>",
        "report", "report");
    static final Map<String, Integer> SIZE = Map.of("open", 2, "deposit", 2, "withdraw", 2, "transfer", 3, "undo", 0, "history", 1, "report", 0);

    /** A whole number from 1 to 999999, written with digits only. */
    static int amount(String text) throws LedgerException {
        // your code here
        return 0;
    }

    record Step(String line, Map<String, List<Integer>> before) {}

    static class Ledger {
        Map<String, List<Integer>> accounts = new HashMap<>(); // name -> signed changes
        Deque<Step> undo = new ArrayDeque<>();

        /** A deep copy: the lists are copied too, so later changes cannot reach it. */
        Map<String, List<Integer>> snapshot() {
            // your code here
            return accounts;
        }

        int balance(String name) {
            // your code here
            return 0;
        }

        List<String> ranking() {
            // your code here
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Ledger ledger, String[] words) throws LedgerException {
        // your code here
        return new ArrayList<>();
    }

    public static void main(String[] args) {
        Ledger ledger = new Ledger();
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(ledger, line.split("\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
    }
}
```

```java solution
import java.util.*;

public class Main {
    static class LedgerException extends Exception {
        LedgerException(String message) { super(message); }
    }

    static final Map<String, String> USAGE = Map.of(
        "open", "open <name> <amount>",
        "deposit", "deposit <name> <amount>",
        "withdraw", "withdraw <name> <amount>",
        "transfer", "transfer <from> <to> <amount>",
        "undo", "undo",
        "history", "history <name>",
        "report", "report");
    static final Map<String, Integer> SIZE = Map.of("open", 2, "deposit", 2, "withdraw", 2, "transfer", 3, "undo", 0, "history", 1, "report", 0);

    /** A whole number from 1 to 999999, written with digits only. */
    static int amount(String text) throws LedgerException {
        if (!text.matches("[0-9]{1,6}") || Integer.parseInt(text) < 1) throw new LedgerException("bad amount " + text);
        return Integer.parseInt(text);
    }

    record Step(String line, Map<String, List<Integer>> before) {}

    static class Ledger {
        Map<String, List<Integer>> accounts = new HashMap<>(); // name -> signed changes
        Deque<Step> undo = new ArrayDeque<>();

        /** A deep copy: the lists are copied too, so later changes cannot reach it. */
        Map<String, List<Integer>> snapshot() {
            Map<String, List<Integer>> copy = new HashMap<>();
            accounts.forEach((name, changes) -> copy.put(name, new ArrayList<>(changes)));
            return copy;
        }

        int balance(String name) {
            return accounts.get(name).stream().mapToInt(Integer::intValue).sum();
        }

        List<Integer> changes(String name) throws LedgerException {
            List<Integer> c = accounts.get(name);
            if (c == null) throw new LedgerException("no account " + name);
            return c;
        }

        List<String> ranking() {
            List<String> names = new ArrayList<>(accounts.keySet());
            names.sort(Comparator.comparingInt((String n) -> -balance(n)).thenComparing(Comparator.naturalOrder()));
            return names;
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Ledger ledger, String[] words) throws LedgerException {
        String command = words[0];
        String[] args = Arrays.copyOfRange(words, 1, words.length);
        if (!USAGE.containsKey(command)) throw new LedgerException("unknown command " + command);
        if (args.length != SIZE.get(command)) throw new LedgerException("usage: " + USAGE.get(command));
        Map<String, List<Integer>> acc = ledger.accounts;
        switch (command) {
            case "undo" -> {
                Step last = ledger.undo.pollLast();
                if (last == null) throw new LedgerException("nothing to undo");
                ledger.accounts = last.before();
                return List.of("undone " + last.line());
            }
            case "history" -> {
                List<String> parts = new ArrayList<>();
                for (int c : ledger.changes(args[0])) parts.add(String.format("%+d", c));
                return List.of(args[0] + ": " + String.join(", ", parts));
            }
            case "report" -> {
                if (acc.isEmpty()) return List.of("(no accounts)");
                List<String> lines = new ArrayList<>();
                for (String n : ledger.ranking()) lines.add(n + " " + ledger.balance(n));
                lines.add("total " + acc.keySet().stream().mapToInt(ledger::balance).sum());
                return lines;
            }
            default -> { }
        }
        int a = amount(args[args.length - 1]);
        Map<String, List<Integer>> before = ledger.snapshot();
        switch (command) {
            case "open" -> {
                if (acc.containsKey(args[0])) throw new LedgerException("account exists " + args[0]);
                acc.put(args[0], new ArrayList<>(List.of(a)));
            }
            case "deposit" -> ledger.changes(args[0]).add(a);
            case "withdraw" -> {
                List<Integer> c = ledger.changes(args[0]);
                if (ledger.balance(args[0]) < a) throw new LedgerException("insufficient funds " + args[0]);
                c.add(-a);
            }
            default -> {
                List<Integer> from = ledger.changes(args[0]);
                List<Integer> to = ledger.changes(args[1]);
                if (args[0].equals(args[1])) throw new LedgerException("same account");
                if (ledger.balance(args[0]) < a) throw new LedgerException("insufficient funds " + args[0]);
                from.add(-a);
                to.add(a);
            }
        }
        ledger.undo.addLast(new Step(String.join(" ", words), before));
        return List.of();
    }

    public static void main(String[] args) {
        Ledger ledger = new Ledger();
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(ledger, line.split("\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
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
