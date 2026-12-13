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

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

var usage = map[string]string{
	"open":     "open <name> <amount>",
	"deposit":  "deposit <name> <amount>",
	"withdraw": "withdraw <name> <amount>",
	"transfer": "transfer <from> <to> <amount>",
	"undo":     "undo",
	"history":  "history <name>",
	"report":   "report",
}
var size = map[string]int{"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}

// amount is a whole number from 1 to 999999, written with digits only.
func amount(text string) (int, error) {
	// your code here
	return 0, nil
}

type Accounts map[string][]int // name -> signed changes

type Step struct {
	Line   string
	Before Accounts
}

type Ledger struct {
	Accounts Accounts
	Undo     []Step
}

// Snapshot is a deep copy: the slices are copied too, so later changes cannot reach it.
func (l *Ledger) Snapshot() Accounts {
	// your code here
	return l.Accounts
}

func (l *Ledger) Balance(name string) int {
	// your code here
	return 0
}

func (l *Ledger) Ranking() []string {
	// your code here
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(l *Ledger, words []string) ([]string, error) {
	// your code here
	return nil, nil
}

func main() {
	l := &Ledger{Accounts: Accounts{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(l, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("accounts", len(l.Accounts))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"errors"
	"fmt"
	"os"
	"slices"
	"strconv"
	"strings"
)

var usage = map[string]string{
	"open":     "open <name> <amount>",
	"deposit":  "deposit <name> <amount>",
	"withdraw": "withdraw <name> <amount>",
	"transfer": "transfer <from> <to> <amount>",
	"undo":     "undo",
	"history":  "history <name>",
	"report":   "report",
}
var size = map[string]int{"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}

// amount is a whole number from 1 to 999999, written with digits only.
func amount(text string) (int, error) {
	digits := len(text) >= 1 && len(text) <= 6 && strings.Trim(text, "0123456789") == ""
	n, _ := strconv.Atoi(text)
	if !digits || n < 1 {
		return 0, fmt.Errorf("bad amount %s", text)
	}
	return n, nil
}

type Accounts map[string][]int // name -> signed changes

type Step struct {
	Line   string
	Before Accounts
}

type Ledger struct {
	Accounts Accounts
	Undo     []Step
}

// Snapshot is a deep copy: the slices are copied too, so later changes cannot reach it.
func (l *Ledger) Snapshot() Accounts {
	out := Accounts{}
	for name, changes := range l.Accounts {
		out[name] = slices.Clone(changes)
	}
	return out
}

func (l *Ledger) Balance(name string) int {
	sum := 0
	for _, c := range l.Accounts[name] {
		sum += c
	}
	return sum
}

func (l *Ledger) need(name string) error {
	if _, ok := l.Accounts[name]; !ok {
		return fmt.Errorf("no account %s", name)
	}
	return nil
}

func (l *Ledger) Ranking() []string {
	names := make([]string, 0, len(l.Accounts))
	for name := range l.Accounts {
		names = append(names, name)
	}
	slices.SortFunc(names, func(x, y string) int {
		return cmp.Or(cmp.Compare(l.Balance(y), l.Balance(x)), cmp.Compare(x, y))
	})
	return names
}

// run carries out one command and returns the lines to print, or an error.
func run(l *Ledger, words []string) ([]string, error) {
	command, args := words[0], words[1:]
	if _, ok := usage[command]; !ok {
		return nil, fmt.Errorf("unknown command %s", command)
	}
	if len(args) != size[command] {
		return nil, fmt.Errorf("usage: %s", usage[command])
	}
	switch command {
	case "undo":
		if len(l.Undo) == 0 {
			return nil, errors.New("nothing to undo")
		}
		last := l.Undo[len(l.Undo)-1]
		l.Undo = l.Undo[:len(l.Undo)-1]
		l.Accounts = last.Before
		return []string{"undone " + last.Line}, nil
	case "history":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		parts := []string{}
		for _, c := range l.Accounts[args[0]] {
			parts = append(parts, fmt.Sprintf("%+d", c))
		}
		return []string{args[0] + ": " + strings.Join(parts, ", ")}, nil
	case "report":
		if len(l.Accounts) == 0 {
			return []string{"(no accounts)"}, nil
		}
		lines, total := []string{}, 0
		for _, name := range l.Ranking() {
			lines = append(lines, fmt.Sprintf("%s %d", name, l.Balance(name)))
			total += l.Balance(name)
		}
		return append(lines, fmt.Sprintf("total %d", total)), nil
	}
	a, err := amount(args[len(args)-1])
	if err != nil {
		return nil, err
	}
	before := l.Snapshot()
	switch command {
	case "open":
		if _, ok := l.Accounts[args[0]]; ok {
			return nil, fmt.Errorf("account exists %s", args[0])
		}
		l.Accounts[args[0]] = []int{a}
	case "deposit":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		l.Accounts[args[0]] = append(l.Accounts[args[0]], a)
	case "withdraw":
		if err := l.need(args[0]); err != nil {
			return nil, err
		}
		if l.Balance(args[0]) < a {
			return nil, fmt.Errorf("insufficient funds %s", args[0])
		}
		l.Accounts[args[0]] = append(l.Accounts[args[0]], -a)
	case "transfer":
		src, dst := args[0], args[1]
		if err := cmp.Or(l.need(src), l.need(dst)); err != nil {
			return nil, err
		}
		if src == dst {
			return nil, errors.New("same account")
		}
		if l.Balance(src) < a {
			return nil, fmt.Errorf("insufficient funds %s", src)
		}
		l.Accounts[src] = append(l.Accounts[src], -a)
		l.Accounts[dst] = append(l.Accounts[dst], a)
	}
	l.Undo = append(l.Undo, Step{strings.Join(words, " "), before})
	return nil, nil
}

func main() {
	l := &Ledger{Accounts: Accounts{}}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		words := strings.Fields(sc.Text())
		if len(words) == 0 {
			continue
		}
		out, err := run(l, words)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		for _, line := range out {
			fmt.Println(line)
		}
	}
	fmt.Println("accounts", len(l.Accounts))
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
