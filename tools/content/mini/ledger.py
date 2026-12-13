# Advanced mini project: a ledger with undo. Starter and model solution per language.
S = {}

S['python'] = ('''
import sys


class LedgerError(Exception):
    """A problem with a command, printed as an "error:" line."""


USAGE = {
    "open": "open <name> <amount>",
    "deposit": "deposit <name> <amount>",
    "withdraw": "withdraw <name> <amount>",
    "transfer": "transfer <from> <to> <amount>",
    "undo": "undo",
    "history": "history <name>",
    "report": "report",
}
SIZE = {"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}


def amount(text):
    """A whole number from 1 to 999999, written with digits only."""
    @TODO@
    return 0


class Ledger:
    def __init__(self):
        self.accounts = {}  # name -> list of signed changes
        self.undo_stack = []  # (command line, accounts before it)

    def snapshot(self):
        """A deep copy: the lists are copied too, so later changes cannot reach it."""
        @TODO@
        return self.accounts

    def balance(self, name):
        @TODO@
        return 0

    def ranking(self):
        @TODO@
        return []


def run(ledger, words):
    """Carries out one command and returns the lines to print."""
    @TODO@
    return []


def main():
    ledger = Ledger()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(ledger, words):
                print(out)
        except LedgerError as e:
            print(f"error: {e}")
    print(f"accounts {len(ledger.accounts)}")


main()
''', '''
import sys


class LedgerError(Exception):
    """A problem with a command, printed as an "error:" line."""


USAGE = {
    "open": "open <name> <amount>",
    "deposit": "deposit <name> <amount>",
    "withdraw": "withdraw <name> <amount>",
    "transfer": "transfer <from> <to> <amount>",
    "undo": "undo",
    "history": "history <name>",
    "report": "report",
}
SIZE = {"open": 2, "deposit": 2, "withdraw": 2, "transfer": 3, "undo": 0, "history": 1, "report": 0}


def amount(text):
    """A whole number from 1 to 999999, written with digits only."""
    if not (1 <= len(text) <= 6 and text.isdigit()) or int(text) < 1:
        raise LedgerError(f"bad amount {text}")
    return int(text)


class Ledger:
    def __init__(self):
        self.accounts = {}  # name -> list of signed changes
        self.undo_stack = []  # (command line, accounts before it)

    def snapshot(self):
        """A deep copy: the lists are copied too, so later changes cannot reach it."""
        return {name: list(changes) for name, changes in self.accounts.items()}

    def balance(self, name):
        return sum(self.accounts[name])

    def need(self, name):
        if name not in self.accounts:
            raise LedgerError(f"no account {name}")

    def ranking(self):
        return sorted(self.accounts, key=lambda n: (-self.balance(n), n))


def run(ledger, words):
    """Carries out one command and returns the lines to print."""
    command, args = words[0], words[1:]
    if command not in USAGE:
        raise LedgerError(f"unknown command {command}")
    if len(args) != SIZE[command]:
        raise LedgerError(f"usage: {USAGE[command]}")
    acc = ledger.accounts
    if command == "undo":
        if not ledger.undo_stack:
            raise LedgerError("nothing to undo")
        line, before = ledger.undo_stack.pop()
        ledger.accounts = before
        return [f"undone {line}"]
    if command == "history":
        ledger.need(args[0])
        return [f"{args[0]}: " + ", ".join(f"{c:+d}" for c in acc[args[0]])]
    if command == "report":
        if not acc:
            return ["(no accounts)"]
        lines = [f"{n} {ledger.balance(n)}" for n in ledger.ranking()]
        return lines + [f"total {sum(map(ledger.balance, acc))}"]
    a = amount(args[-1])
    before = ledger.snapshot()
    if command == "open":
        if args[0] in acc:
            raise LedgerError(f"account exists {args[0]}")
        acc[args[0]] = [a]
    elif command == "deposit":
        ledger.need(args[0])
        acc[args[0]].append(a)
    elif command == "withdraw":
        ledger.need(args[0])
        if ledger.balance(args[0]) < a:
            raise LedgerError(f"insufficient funds {args[0]}")
        acc[args[0]].append(-a)
    else:
        src, dst = args[0], args[1]
        ledger.need(src)
        ledger.need(dst)
        if src == dst:
            raise LedgerError("same account")
        if ledger.balance(src) < a:
            raise LedgerError(f"insufficient funds {src}")
        acc[src].append(-a)
        acc[dst].append(a)
    ledger.undo_stack.append((" ".join(words), before))
    return []


def main():
    ledger = Ledger()
    for raw in sys.stdin.read().splitlines():
        words = raw.split()
        if not words:
            continue
        try:
            for out in run(ledger, words):
                print(out)
        except LedgerError as e:
            print(f"error: {e}")
    print(f"accounts {len(ledger.accounts)}")


main()
''')

S['javascript'] = ('''
class LedgerError extends Error {}

const USAGE = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };

/** A whole number from 1 to 999999, written with digits only. */
function amount(text) {
  @TODO@
  return 0;
}

class Ledger {
  constructor() {
    this.accounts = new Map(); // name -> array of signed changes
    this.undoStack = []; // [command line, accounts before it]
  }

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot() {
    @TODO@
    return this.accounts;
  }

  balance(name) {
    @TODO@
    return 0;
  }

  ranking() {
    @TODO@
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger, words) {
  @TODO@
  return [];
}

const ledger = new Ledger();
let raw;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
''', '''
class LedgerError extends Error {}

const USAGE = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };

/** A whole number from 1 to 999999, written with digits only. */
function amount(text) {
  if (!/^\\d{1,6}$/.test(text) || Number(text) < 1) throw new LedgerError(`bad amount ${text}`);
  return Number(text);
}

class Ledger {
  constructor() {
    this.accounts = new Map(); // name -> array of signed changes
    this.undoStack = []; // [command line, accounts before it]
  }

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot() {
    return new Map([...this.accounts].map(([name, changes]) => [name, [...changes]]));
  }

  balance(name) {
    return this.accounts.get(name).reduce((a, b) => a + b, 0);
  }

  need(name) {
    if (!this.accounts.has(name)) throw new LedgerError(`no account ${name}`);
  }

  ranking() {
    return [...this.accounts.keys()].sort((x, y) => this.balance(y) - this.balance(x) || (x < y ? -1 : x > y ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger, words) {
  const [command, ...args] = words;
  if (!Object.hasOwn(USAGE, command)) throw new LedgerError(`unknown command ${command}`);
  if (args.length !== SIZE[command]) throw new LedgerError(`usage: ${USAGE[command]}`);
  const acc = ledger.accounts;
  if (command === 'undo') {
    if (!ledger.undoStack.length) throw new LedgerError('nothing to undo');
    const [line, before] = ledger.undoStack.pop();
    ledger.accounts = before;
    return [`undone ${line}`];
  }
  if (command === 'history') {
    ledger.need(args[0]);
    return [`${args[0]}: ` + acc.get(args[0]).map((c) => (c > 0 ? `+${c}` : `${c}`)).join(', ')];
  }
  if (command === 'report') {
    if (!acc.size) return ['(no accounts)'];
    const lines = ledger.ranking().map((n) => `${n} ${ledger.balance(n)}`);
    return [...lines, `total ${[...acc.keys()].reduce((t, n) => t + ledger.balance(n), 0)}`];
  }
  const a = amount(args.at(-1));
  const before = ledger.snapshot();
  if (command === 'open') {
    if (acc.has(args[0])) throw new LedgerError(`account exists ${args[0]}`);
    acc.set(args[0], [a]);
  } else if (command === 'deposit') {
    ledger.need(args[0]);
    acc.get(args[0]).push(a);
  } else if (command === 'withdraw') {
    ledger.need(args[0]);
    if (ledger.balance(args[0]) < a) throw new LedgerError(`insufficient funds ${args[0]}`);
    acc.get(args[0]).push(-a);
  } else {
    const [src, dst] = args;
    ledger.need(src);
    ledger.need(dst);
    if (src === dst) throw new LedgerError('same account');
    if (ledger.balance(src) < a) throw new LedgerError(`insufficient funds ${src}`);
    acc.get(src).push(-a);
    acc.get(dst).push(a);
  }
  ledger.undoStack.push([words.join(' '), before]);
  return [];
}

const ledger = new Ledger();
let raw;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
''')

S['typescript'] = ('''
class LedgerError extends Error {}

type Command = 'open' | 'deposit' | 'withdraw' | 'transfer' | 'undo' | 'history' | 'report';
const USAGE: Record<Command, string> = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE: Record<Command, number> = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };
const isCommand = (w: string): w is Command => Object.hasOwn(USAGE, w);

/** A whole number from 1 to 999999, written with digits only. */
function amount(text: string): number {
  @TODO@
  return 0;
}

type Accounts = Map<string, number[]>; // name -> signed changes

class Ledger {
  accounts: Accounts = new Map();
  undoStack: [string, Accounts][] = []; // command line, accounts before it

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot(): Accounts {
    @TODO@
    return this.accounts;
  }

  balance(name: string): number {
    @TODO@
    return 0;
  }

  ranking(): string[] {
    @TODO@
    return [];
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger: Ledger, words: string[]): string[] {
  @TODO@
  return [];
}

const ledger = new Ledger();
let raw: string | null;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
''', '''
class LedgerError extends Error {}

type Command = 'open' | 'deposit' | 'withdraw' | 'transfer' | 'undo' | 'history' | 'report';
const USAGE: Record<Command, string> = {
  open: 'open <name> <amount>',
  deposit: 'deposit <name> <amount>',
  withdraw: 'withdraw <name> <amount>',
  transfer: 'transfer <from> <to> <amount>',
  undo: 'undo',
  history: 'history <name>',
  report: 'report',
};
const SIZE: Record<Command, number> = { open: 2, deposit: 2, withdraw: 2, transfer: 3, undo: 0, history: 1, report: 0 };
const isCommand = (w: string): w is Command => Object.hasOwn(USAGE, w);

/** A whole number from 1 to 999999, written with digits only. */
function amount(text: string): number {
  if (!/^\\d{1,6}$/.test(text) || Number(text) < 1) throw new LedgerError(`bad amount ${text}`);
  return Number(text);
}

type Accounts = Map<string, number[]>; // name -> signed changes

class Ledger {
  accounts: Accounts = new Map();
  undoStack: [string, Accounts][] = []; // command line, accounts before it

  /** A deep copy: the arrays are copied too, so later changes cannot reach it. */
  snapshot(): Accounts {
    return new Map([...this.accounts].map(([name, changes]) => [name, [...changes]]));
  }

  balance(name: string): number {
    return this.changes(name).reduce((a, b) => a + b, 0);
  }

  changes(name: string): number[] {
    const c = this.accounts.get(name);
    if (!c) throw new LedgerError(`no account ${name}`);
    return c;
  }

  ranking(): string[] {
    return [...this.accounts.keys()].sort((x, y) => this.balance(y) - this.balance(x) || (x < y ? -1 : x > y ? 1 : 0));
  }
}

/** Carries out one command and returns the lines to print. */
function run(ledger: Ledger, words: string[]): string[] {
  const [command, ...args] = words;
  if (!isCommand(command)) throw new LedgerError(`unknown command ${command}`);
  if (args.length !== SIZE[command]) throw new LedgerError(`usage: ${USAGE[command]}`);
  const acc = ledger.accounts;
  if (command === 'undo') {
    const last = ledger.undoStack.pop();
    if (!last) throw new LedgerError('nothing to undo');
    ledger.accounts = last[1];
    return [`undone ${last[0]}`];
  }
  if (command === 'history') {
    return [`${args[0]}: ` + ledger.changes(args[0]).map((c) => (c > 0 ? `+${c}` : `${c}`)).join(', ')];
  }
  if (command === 'report') {
    if (!acc.size) return ['(no accounts)'];
    const lines = ledger.ranking().map((n) => `${n} ${ledger.balance(n)}`);
    return [...lines, `total ${[...acc.keys()].reduce((t, n) => t + ledger.balance(n), 0)}`];
  }
  const a = amount(args[args.length - 1]);
  const before = ledger.snapshot();
  if (command === 'open') {
    if (acc.has(args[0])) throw new LedgerError(`account exists ${args[0]}`);
    acc.set(args[0], [a]);
  } else if (command === 'deposit') {
    ledger.changes(args[0]).push(a);
  } else if (command === 'withdraw') {
    const c = ledger.changes(args[0]);
    if (ledger.balance(args[0]) < a) throw new LedgerError(`insufficient funds ${args[0]}`);
    c.push(-a);
  } else {
    const [src, dst] = args;
    const from = ledger.changes(src);
    const to = ledger.changes(dst);
    if (src === dst) throw new LedgerError('same account');
    if (ledger.balance(src) < a) throw new LedgerError(`insufficient funds ${src}`);
    from.push(-a);
    to.push(a);
  }
  ledger.undoStack.push([words.join(' '), before]);
  return [];
}

const ledger = new Ledger();
let raw: string | null;
while ((raw = prompt()) !== null) {
  const words = raw.trim().split(/\\s+/).filter(Boolean);
  if (!words.length) continue;
  try {
    for (const line of run(ledger, words)) console.log(line);
  } catch (e) {
    if (!(e instanceof LedgerError)) throw e;
    console.log(`error: ${e.message}`);
  }
}
console.log(`accounts ${ledger.accounts.size}`);
''')

S['go'] = ('''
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
	@TODO@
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
	@TODO@
	return l.Accounts
}

func (l *Ledger) Balance(name string) int {
	@TODO@
	return 0
}

func (l *Ledger) Ranking() []string {
	@TODO@
	return nil
}

// run carries out one command and returns the lines to print, or an error.
func run(l *Ledger, words []string) ([]string, error) {
	@TODO@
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
''', '''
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
''')

S['java'] = ('''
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
        @TODO@
        return 0;
    }

    record Step(String line, Map<String, List<Integer>> before) {}

    static class Ledger {
        Map<String, List<Integer>> accounts = new HashMap<>(); // name -> signed changes
        Deque<Step> undo = new ArrayDeque<>();

        /** A deep copy: the lists are copied too, so later changes cannot reach it. */
        Map<String, List<Integer>> snapshot() {
            @TODO@
            return accounts;
        }

        int balance(String name) {
            @TODO@
            return 0;
        }

        List<String> ranking() {
            @TODO@
            return new ArrayList<>();
        }
    }

    /** Carries out one command and returns the lines to print. */
    static List<String> run(Ledger ledger, String[] words) throws LedgerException {
        @TODO@
        return new ArrayList<>();
    }

    public static void main(String[] args) {
        Ledger ledger = new Ledger();
        Scanner in = new Scanner(System.in);
        while (in.hasNextLine()) {
            String line = in.nextLine().trim();
            if (line.isEmpty()) continue;
            try {
                for (String out : run(ledger, line.split("\\\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
    }
}
''', '''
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
                for (String out : run(ledger, line.split("\\\\s+"))) System.out.println(out);
            } catch (LedgerException e) {
                System.out.println("error: " + e.getMessage());
            }
        }
        System.out.println("accounts " + ledger.accounts.size());
    }
}
''')

S['rust'] = ('''
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    @TODO@
    Ok(0)
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        @TODO@
        Accounts::new()
    }

    fn balance(&self, name: &str) -> i64 {
        @TODO@
        0
    }

    fn ranking(&self) -> Vec<String> {
        @TODO@
        Vec::new()
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    @TODO@
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
''', '''
use std::collections::HashMap;
use std::io::{self, Read};

type Accounts = HashMap<String, Vec<i64>>; // name -> signed changes

fn usage(command: &str) -> Option<(&'static str, usize)> {
    Some(match command {
        "open" => ("open <name> <amount>", 2),
        "deposit" => ("deposit <name> <amount>", 2),
        "withdraw" => ("withdraw <name> <amount>", 2),
        "transfer" => ("transfer <from> <to> <amount>", 3),
        "undo" => ("undo", 0),
        "history" => ("history <name>", 1),
        "report" => ("report", 0),
        _ => return None,
    })
}

/// A whole number from 1 to 999999, written with digits only.
fn amount(text: &str) -> Result<i64, String> {
    let digits = (1..=6).contains(&text.len()) && text.bytes().all(|b| b.is_ascii_digit());
    match text.parse::<i64>() {
        Ok(n) if digits && n >= 1 => Ok(n),
        _ => Err(format!("bad amount {text}")),
    }
}

#[derive(Default)]
struct Ledger {
    accounts: Accounts,
    undo: Vec<(String, Accounts)>, // command line, accounts before it
}

impl Ledger {
    /// A deep copy: the vectors are copied too, so later changes cannot reach it.
    fn snapshot(&self) -> Accounts {
        self.accounts.clone()
    }

    fn balance(&self, name: &str) -> i64 {
        self.accounts[name].iter().sum()
    }

    fn need(&self, name: &str) -> Result<(), String> {
        if self.accounts.contains_key(name) { Ok(()) } else { Err(format!("no account {name}")) }
    }

    fn ranking(&self) -> Vec<String> {
        let mut names: Vec<String> = self.accounts.keys().cloned().collect();
        names.sort_by(|x, y| self.balance(y).cmp(&self.balance(x)).then_with(|| x.cmp(y)));
        names
    }
}

/// Carries out one command and returns the lines to print, or an error.
fn run(ledger: &mut Ledger, words: &[&str]) -> Result<Vec<String>, String> {
    let (command, args) = (words[0], &words[1..]);
    let (help, size) = usage(command).ok_or(format!("unknown command {command}"))?;
    if args.len() != size {
        return Err(format!("usage: {help}"));
    }
    match command {
        "undo" => {
            let (line, before) = ledger.undo.pop().ok_or("nothing to undo")?;
            ledger.accounts = before;
            return Ok(vec![format!("undone {line}")]);
        }
        "history" => {
            ledger.need(args[0])?;
            let parts: Vec<String> = ledger.accounts[args[0]].iter().map(|c| format!("{c:+}")).collect();
            return Ok(vec![format!("{}: {}", args[0], parts.join(", "))]);
        }
        "report" => {
            if ledger.accounts.is_empty() {
                return Ok(vec!["(no accounts)".to_string()]);
            }
            let mut lines: Vec<String> = ledger.ranking().iter().map(|n| format!("{n} {}", ledger.balance(n))).collect();
            let total: i64 = ledger.accounts.keys().map(|n| ledger.balance(n)).sum();
            lines.push(format!("total {total}"));
            return Ok(lines);
        }
        _ => {}
    }
    let a = amount(args[args.len() - 1])?;
    let before = ledger.snapshot();
    match command {
        "open" => {
            if ledger.accounts.contains_key(args[0]) {
                return Err(format!("account exists {}", args[0]));
            }
            ledger.accounts.insert(args[0].to_string(), vec![a]);
        }
        "deposit" => {
            ledger.need(args[0])?;
            ledger.accounts.get_mut(args[0]).unwrap().push(a);
        }
        "withdraw" => {
            ledger.need(args[0])?;
            if ledger.balance(args[0]) < a {
                return Err(format!("insufficient funds {}", args[0]));
            }
            ledger.accounts.get_mut(args[0]).unwrap().push(-a);
        }
        _ => {
            let (src, dst) = (args[0], args[1]);
            ledger.need(src)?;
            ledger.need(dst)?;
            if src == dst {
                return Err("same account".to_string());
            }
            if ledger.balance(src) < a {
                return Err(format!("insufficient funds {src}"));
            }
            ledger.accounts.get_mut(src).unwrap().push(-a);
            ledger.accounts.get_mut(dst).unwrap().push(a);
        }
    }
    ledger.undo.push((words.join(" "), before));
    Ok(Vec::new())
}

fn main() {
    let mut input = String::new();
    io::stdin().read_to_string(&mut input).unwrap();
    let mut ledger = Ledger::default();
    for raw in input.lines() {
        let words: Vec<&str> = raw.split_whitespace().collect();
        if words.is_empty() {
            continue;
        }
        match run(&mut ledger, &words) {
            Ok(lines) => lines.iter().for_each(|line| println!("{line}")),
            Err(e) => println!("error: {e}"),
        }
    }
    println!("accounts {}", ledger.accounts.len());
}
''')

S['c'] = ('''
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_ACCOUNTS = 20, MAX_CHANGES = 40, NAME_SIZE = 32, MAX_UNDO = 64, LINE_SIZE = 128 };

typedef struct {
    char name[NAME_SIZE];
    int changes[MAX_CHANGES]; /* signed changes */
    int count;
} Account;

typedef struct {
    Account items[MAX_ACCOUNTS];
    int count;
} Accounts;

typedef struct {
    char line[LINE_SIZE]; /* the command that made the change */
    Accounts before;      /* the accounts just before it */
} Step;

typedef struct {
    Accounts accounts;
    Step undo[MAX_UNDO];
    int undo_count;
} Ledger;

static const struct {
    const char *name, *usage;
    int size;
} COMMANDS[] = {
    {"open", "open <name> <amount>", 2},       {"deposit", "deposit <name> <amount>", 2},
    {"withdraw", "withdraw <name> <amount>", 2}, {"transfer", "transfer <from> <to> <amount>", 3},
    {"undo", "undo", 0},                       {"history", "history <name>", 1},
    {"report", "report", 0},
};

/* a whole number from 1 to 999999 written with digits only, or -1 */
static int amount(const char *text) {
    @TODO@
    return -1;
}

/* a copy of the accounts that shares nothing with them */
static Accounts snapshot(const Ledger *l) {
    @TODO@
    return l->accounts;
}

static int balance(const Account *a) {
    @TODO@
    return 0;
}

/* fills out with the accounts in ranking order and returns how many */
static int ranking(Ledger *l, Account **out) {
    @TODO@
    return 0;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Ledger *l, char **words, int n) {
    @TODO@
    return NULL;
}

int main(void) {
    static Ledger ledger;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \\t\\r\\n"); w && n < 8; w = strtok(NULL, " \\t\\r\\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&ledger, words, n);
        if (err != NULL) {
            printf("error: %s\\n", err);
        }
    }
    printf("accounts %d\\n", ledger.accounts.count);
    return 0;
}
''', '''
#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

enum { MAX_ACCOUNTS = 20, MAX_CHANGES = 40, NAME_SIZE = 32, MAX_UNDO = 64, LINE_SIZE = 128 };

typedef struct {
    char name[NAME_SIZE];
    int changes[MAX_CHANGES]; /* signed changes */
    int count;
} Account;

typedef struct {
    Account items[MAX_ACCOUNTS];
    int count;
} Accounts;

typedef struct {
    char line[LINE_SIZE]; /* the command that made the change */
    Accounts before;      /* the accounts just before it */
} Step;

typedef struct {
    Accounts accounts;
    Step undo[MAX_UNDO];
    int undo_count;
} Ledger;

static const struct {
    const char *name, *usage;
    int size;
} COMMANDS[] = {
    {"open", "open <name> <amount>", 2},       {"deposit", "deposit <name> <amount>", 2},
    {"withdraw", "withdraw <name> <amount>", 2}, {"transfer", "transfer <from> <to> <amount>", 3},
    {"undo", "undo", 0},                       {"history", "history <name>", 1},
    {"report", "report", 0},
};

static char message[160]; /* the text of the last error */

static const char *with(const char *what, const char *arg) {
    snprintf(message, sizeof message, "%s %s", what, arg);
    return message;
}

/* a whole number from 1 to 999999 written with digits only, or -1 */
static int amount(const char *text) {
    size_t len = strlen(text);
    if (len == 0 || len > 6) {
        return -1;
    }
    for (size_t i = 0; i < len; i++) {
        if (!isdigit((unsigned char)text[i])) {
            return -1;
        }
    }
    int n = atoi(text);
    return n >= 1 ? n : -1;
}

/* a copy of the accounts that shares nothing with them: the arrays live inside the struct,
   so copying the struct copies every change too */
static Accounts snapshot(const Ledger *l) {
    return l->accounts;
}

static int balance(const Account *a) {
    int sum = 0;
    for (int i = 0; i < a->count; i++) {
        sum += a->changes[i];
    }
    return sum;
}

static Account *find(Ledger *l, const char *name) {
    for (int i = 0; i < l->accounts.count; i++) {
        if (strcmp(l->accounts.items[i].name, name) == 0) {
            return &l->accounts.items[i];
        }
    }
    return NULL;
}

static int by_rank(const void *x, const void *y) {
    const Account *a = *(const Account *const *)x, *b = *(const Account *const *)y;
    int d = balance(b) - balance(a);
    return d != 0 ? d : strcmp(a->name, b->name);
}

/* fills out with the accounts in ranking order and returns how many */
static int ranking(Ledger *l, Account **out) {
    for (int i = 0; i < l->accounts.count; i++) {
        out[i] = &l->accounts.items[i];
    }
    qsort(out, (size_t)l->accounts.count, sizeof out[0], by_rank);
    return l->accounts.count;
}

static void add_change(Account *a, int change) {
    if (a->count < MAX_CHANGES) {
        a->changes[a->count++] = change;
    }
}

/* remembers the accounts before a change, with the command that makes it */
static void push(Ledger *l, char **words, int n) {
    if (l->undo_count == MAX_UNDO) {
        memmove(&l->undo[0], &l->undo[1], (MAX_UNDO - 1) * sizeof l->undo[0]);
        l->undo_count--;
    }
    Step *s = &l->undo[l->undo_count++];
    s->before = snapshot(l);
    s->line[0] = '\\0';
    for (int i = 0; i < n; i++) {
        if (i > 0) {
            strncat(s->line, " ", LINE_SIZE - strlen(s->line) - 1);
        }
        strncat(s->line, words[i], LINE_SIZE - strlen(s->line) - 1);
    }
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Ledger *l, char **words, int n) {
    const char *command = words[0];
    int k = -1;
    for (int i = 0; i < (int)(sizeof COMMANDS / sizeof COMMANDS[0]); i++) {
        if (strcmp(COMMANDS[i].name, command) == 0) {
            k = i;
        }
    }
    if (k < 0) {
        return with("unknown command", command);
    }
    if (n - 1 != COMMANDS[k].size) {
        return with("usage:", COMMANDS[k].usage);
    }
    if (strcmp(command, "undo") == 0) {
        if (l->undo_count == 0) {
            return "nothing to undo";
        }
        Step *s = &l->undo[--l->undo_count];
        l->accounts = s->before;
        printf("undone %s\\n", s->line);
        return NULL;
    }
    if (strcmp(command, "history") == 0) {
        Account *a = find(l, words[1]);
        if (a == NULL) {
            return with("no account", words[1]);
        }
        printf("%s: ", a->name);
        for (int i = 0; i < a->count; i++) {
            printf("%s%+d", i > 0 ? ", " : "", a->changes[i]);
        }
        printf("\\n");
        return NULL;
    }
    if (strcmp(command, "report") == 0) {
        Account *ranked[MAX_ACCOUNTS];
        int count = ranking(l, ranked), total = 0;
        if (count == 0) {
            printf("(no accounts)\\n");
            return NULL;
        }
        for (int i = 0; i < count; i++) {
            printf("%s %d\\n", ranked[i]->name, balance(ranked[i]));
            total += balance(ranked[i]);
        }
        printf("total %d\\n", total);
        return NULL;
    }
    int a = amount(words[n - 1]);
    if (a < 0) {
        return with("bad amount", words[n - 1]);
    }
    if (strcmp(command, "open") == 0) {
        if (find(l, words[1]) != NULL) {
            return with("account exists", words[1]);
        }
        if (l->accounts.count == MAX_ACCOUNTS) {
            return "the ledger is full";
        }
        push(l, words, n);
        Account *acc = &l->accounts.items[l->accounts.count++];
        snprintf(acc->name, NAME_SIZE, "%s", words[1]);
        acc->count = 0;
        add_change(acc, a);
        return NULL;
    }
    Account *src = find(l, words[1]);
    if (src == NULL) {
        return with("no account", words[1]);
    }
    if (strcmp(command, "deposit") == 0) {
        push(l, words, n);
        add_change(src, a);
        return NULL;
    }
    if (strcmp(command, "withdraw") == 0) {
        if (balance(src) < a) {
            return with("insufficient funds", words[1]);
        }
        push(l, words, n);
        add_change(src, -a);
        return NULL;
    }
    Account *dst = find(l, words[2]);
    if (dst == NULL) {
        return with("no account", words[2]);
    }
    if (src == dst) {
        return "same account";
    }
    if (balance(src) < a) {
        return with("insufficient funds", words[1]);
    }
    push(l, words, n);
    add_change(src, -a);
    add_change(dst, a);
    return NULL;
}

int main(void) {
    static Ledger ledger;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \\t\\r\\n"); w && n < 8; w = strtok(NULL, " \\t\\r\\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&ledger, words, n);
        if (err != NULL) {
            printf("error: %s\\n", err);
        }
    }
    printf("accounts %d\\n", ledger.accounts.count);
    return 0;
}
''')

S['cpp'] = ('''
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

using Accounts = std::map<std::string, std::vector<int>>; // name -> signed changes
using Error = std::optional<std::string>;

const std::map<std::string, std::pair<std::string, size_t>> COMMANDS = {
    {"open", {"open <name> <amount>", 2}},
    {"deposit", {"deposit <name> <amount>", 2}},
    {"withdraw", {"withdraw <name> <amount>", 2}},
    {"transfer", {"transfer <from> <to> <amount>", 3}},
    {"undo", {"undo", 0}},
    {"history", {"history <name>", 1}},
    {"report", {"report", 0}},
};

// a whole number from 1 to 999999 written with digits only, or -1
int amount(const std::string &text) {
    @TODO@
    return -1;
}

struct Ledger {
    Accounts accounts;
    std::vector<std::pair<std::string, Accounts>> undo; // command line, accounts before it

    // a copy that shares nothing with the accounts
    Accounts snapshot() const {
        @TODO@
        return {};
    }

    int balance(const std::string &name) const {
        @TODO@
        return 0;
    }

    std::vector<std::string> ranking() const {
        @TODO@
        return {};
    }
};

// carries out one command, adding the lines to print to out; returns an error or nothing
Error run(Ledger &ledger, const std::vector<std::string> &words, std::vector<std::string> &out) {
    @TODO@
    return std::nullopt;
}

int main() {
    Ledger ledger;
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        std::vector<std::string> out;
        if (auto err = run(ledger, words, out)) {
            std::cout << "error: " << *err << "\\n";
            continue;
        }
        for (const auto &s : out) {
            std::cout << s << "\\n";
        }
    }
    std::cout << "accounts " << ledger.accounts.size() << "\\n";
}
''', '''
#include <algorithm>
#include <iostream>
#include <map>
#include <numeric>
#include <optional>
#include <sstream>
#include <string>
#include <utility>
#include <vector>

using Accounts = std::map<std::string, std::vector<int>>; // name -> signed changes
using Error = std::optional<std::string>;

const std::map<std::string, std::pair<std::string, size_t>> COMMANDS = {
    {"open", {"open <name> <amount>", 2}},
    {"deposit", {"deposit <name> <amount>", 2}},
    {"withdraw", {"withdraw <name> <amount>", 2}},
    {"transfer", {"transfer <from> <to> <amount>", 3}},
    {"undo", {"undo", 0}},
    {"history", {"history <name>", 1}},
    {"report", {"report", 0}},
};

// a whole number from 1 to 999999 written with digits only, or -1
int amount(const std::string &text) {
    if (text.empty() || text.size() > 6 || !std::all_of(text.begin(), text.end(), [](char c) { return c >= '0' && c <= '9'; })) {
        return -1;
    }
    int n = std::stoi(text);
    return n >= 1 ? n : -1;
}

struct Ledger {
    Accounts accounts;
    std::vector<std::pair<std::string, Accounts>> undo; // command line, accounts before it

    // a copy that shares nothing with the accounts: copying a map of vectors copies the vectors too
    Accounts snapshot() const {
        return accounts;
    }

    int balance(const std::string &name) const {
        const auto &c = accounts.at(name);
        return std::accumulate(c.begin(), c.end(), 0);
    }

    std::vector<std::string> ranking() const {
        std::vector<std::string> names;
        for (const auto &[name, changes] : accounts) {
            names.push_back(name);
        }
        std::sort(names.begin(), names.end(), [this](const std::string &x, const std::string &y) {
            return balance(x) != balance(y) ? balance(x) > balance(y) : x < y;
        });
        return names;
    }
};

std::string signed_text(int c) {
    return (c > 0 ? "+" : "") + std::to_string(c);
}

// carries out one command, adding the lines to print to out; returns an error or nothing
Error run(Ledger &ledger, const std::vector<std::string> &words, std::vector<std::string> &out) {
    const std::string &command = words[0];
    auto found = COMMANDS.find(command);
    if (found == COMMANDS.end()) {
        return "unknown command " + command;
    }
    if (words.size() - 1 != found->second.second) {
        return "usage: " + found->second.first;
    }
    Accounts &acc = ledger.accounts;
    auto need = [&](const std::string &name) -> Error {
        if (!acc.count(name)) {
            return "no account " + name;
        }
        return std::nullopt;
    };
    if (command == "undo") {
        if (ledger.undo.empty()) {
            return "nothing to undo";
        }
        auto [line, before] = ledger.undo.back();
        ledger.undo.pop_back();
        ledger.accounts = before;
        out.push_back("undone " + line);
        return std::nullopt;
    }
    if (command == "history") {
        if (auto err = need(words[1])) {
            return err;
        }
        std::string text = words[1] + ":";
        const auto &changes = acc.at(words[1]);
        for (size_t i = 0; i < changes.size(); i++) {
            text += (i > 0 ? ", " : " ") + signed_text(changes[i]);
        }
        out.push_back(text);
        return std::nullopt;
    }
    if (command == "report") {
        if (acc.empty()) {
            out.push_back("(no accounts)");
            return std::nullopt;
        }
        int total = 0;
        for (const auto &name : ledger.ranking()) {
            out.push_back(name + " " + std::to_string(ledger.balance(name)));
            total += ledger.balance(name);
        }
        out.push_back("total " + std::to_string(total));
        return std::nullopt;
    }
    int a = amount(words.back());
    if (a < 0) {
        return "bad amount " + words.back();
    }
    Accounts before = ledger.snapshot();
    if (command == "open") {
        if (acc.count(words[1])) {
            return "account exists " + words[1];
        }
        acc[words[1]] = {a};
    } else if (command == "deposit") {
        if (auto err = need(words[1])) {
            return err;
        }
        acc[words[1]].push_back(a);
    } else if (command == "withdraw") {
        if (auto err = need(words[1])) {
            return err;
        }
        if (ledger.balance(words[1]) < a) {
            return "insufficient funds " + words[1];
        }
        acc[words[1]].push_back(-a);
    } else {
        const std::string &src = words[1], &dst = words[2];
        if (auto err = need(src)) {
            return err;
        }
        if (auto err = need(dst)) {
            return err;
        }
        if (src == dst) {
            return "same account";
        }
        if (ledger.balance(src) < a) {
            return "insufficient funds " + src;
        }
        acc[src].push_back(-a);
        acc[dst].push_back(a);
    }
    std::string line = words[0];
    for (size_t i = 1; i < words.size(); i++) {
        line += " " + words[i];
    }
    ledger.undo.emplace_back(line, before);
    return std::nullopt;
}

int main() {
    Ledger ledger;
    std::string line;
    while (std::getline(std::cin, line)) {
        std::istringstream in(line);
        std::vector<std::string> words;
        for (std::string w; in >> w;) {
            words.push_back(w);
        }
        if (words.empty()) {
            continue;
        }
        std::vector<std::string> out;
        if (auto err = run(ledger, words, out)) {
            std::cout << "error: " << *err << "\\n";
            continue;
        }
        for (const auto &s : out) {
            std::cout << s << "\\n";
        }
    }
    std::cout << "accounts " << ledger.accounts.size() << "\\n";
}
''')

S['csharp'] = ('''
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
        @TODO@
        return Accounts;
    }

    public int Balance(string name)
    {
        @TODO@
        return 0;
    }

    public List<string> Ranking()
    {
        @TODO@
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
        @TODO@
        return 0;
    }

    /// <summary>Carries out one command and returns the lines to print.</summary>
    static List<string> Run(Ledger ledger, string[] words)
    {
        @TODO@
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
''', '''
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
''')

S['kotlin'] = ('''
class LedgerException(message: String) : Exception(message)

val COMMANDS = mapOf(
    "open" to ("open <name> <amount>" to 2),
    "deposit" to ("deposit <name> <amount>" to 2),
    "withdraw" to ("withdraw <name> <amount>" to 2),
    "transfer" to ("transfer <from> <to> <amount>" to 3),
    "undo" to ("undo" to 0),
    "history" to ("history <name>" to 1),
    "report" to ("report" to 0),
)

/** A whole number from 1 to 999999, written with digits only. */
fun amount(text: String): Int {
    @TODO@
    return 0
}

typealias Accounts = MutableMap<String, MutableList<Int>> // name -> signed changes

class Ledger {
    var accounts: Accounts = mutableMapOf()
    val undo = ArrayDeque<Pair<String, Accounts>>() // command line, accounts before it

    /** A deep copy: the lists are copied too, so later changes cannot reach it. */
    fun snapshot(): Accounts {
        @TODO@
        return accounts
    }

    fun balance(name: String): Int {
        @TODO@
        return 0
    }

    fun ranking(): List<String> {
        @TODO@
        return emptyList()
    }
}

/** Carries out one command and returns the lines to print. */
fun run(ledger: Ledger, words: List<String>): List<String> {
    @TODO@
    return emptyList()
}

fun main() {
    val ledger = Ledger()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(ledger, words).forEach(::println)
        } catch (e: LedgerException) {
            println("error: ${e.message}")
        }
    }
    println("accounts ${ledger.accounts.size}")
}
''', '''
class LedgerException(message: String) : Exception(message)

val COMMANDS = mapOf(
    "open" to ("open <name> <amount>" to 2),
    "deposit" to ("deposit <name> <amount>" to 2),
    "withdraw" to ("withdraw <name> <amount>" to 2),
    "transfer" to ("transfer <from> <to> <amount>" to 3),
    "undo" to ("undo" to 0),
    "history" to ("history <name>" to 1),
    "report" to ("report" to 0),
)

/** A whole number from 1 to 999999, written with digits only. */
fun amount(text: String): Int {
    val n = if (text.length in 1..6 && text.all { it.isDigit() }) text.toInt() else 0
    if (n < 1) throw LedgerException("bad amount $text")
    return n
}

typealias Accounts = MutableMap<String, MutableList<Int>> // name -> signed changes

class Ledger {
    var accounts: Accounts = mutableMapOf()
    val undo = ArrayDeque<Pair<String, Accounts>>() // command line, accounts before it

    /** A deep copy: the lists are copied too, so later changes cannot reach it. */
    fun snapshot(): Accounts = accounts.mapValues { it.value.toMutableList() }.toMutableMap()

    fun balance(name: String): Int = accounts.getValue(name).sum()

    fun changes(name: String): MutableList<Int> = accounts[name] ?: throw LedgerException("no account $name")

    fun ranking(): List<String> = accounts.keys.sortedWith(compareBy({ -balance(it) }, { it }))
}

/** Carries out one command and returns the lines to print. */
fun run(ledger: Ledger, words: List<String>): List<String> {
    val command = words[0]
    val args = words.drop(1)
    val (usage, size) = COMMANDS[command] ?: throw LedgerException("unknown command $command")
    if (args.size != size) throw LedgerException("usage: $usage")
    val acc = ledger.accounts
    when (command) {
        "undo" -> {
            val (line, before) = ledger.undo.removeLastOrNull() ?: throw LedgerException("nothing to undo")
            ledger.accounts = before
            return listOf("undone $line")
        }
        "history" -> return listOf("${args[0]}: " + ledger.changes(args[0]).joinToString(", ") { if (it > 0) "+$it" else "$it" })
        "report" -> {
            if (acc.isEmpty()) return listOf("(no accounts)")
            return ledger.ranking().map { "$it ${ledger.balance(it)}" } + "total ${acc.keys.sumOf { ledger.balance(it) }}"
        }
    }
    val a = amount(args.last())
    val before = ledger.snapshot()
    when (command) {
        "open" -> {
            if (args[0] in acc) throw LedgerException("account exists ${args[0]}")
            acc[args[0]] = mutableListOf(a)
        }
        "deposit" -> ledger.changes(args[0]) += a
        "withdraw" -> {
            val c = ledger.changes(args[0])
            if (ledger.balance(args[0]) < a) throw LedgerException("insufficient funds ${args[0]}")
            c += -a
        }
        else -> {
            val from = ledger.changes(args[0])
            val to = ledger.changes(args[1])
            if (args[0] == args[1]) throw LedgerException("same account")
            if (ledger.balance(args[0]) < a) throw LedgerException("insufficient funds ${args[0]}")
            from += -a
            to += a
        }
    }
    ledger.undo.addLast(words.joinToString(" ") to before)
    return emptyList()
}

fun main() {
    val ledger = Ledger()
    for (raw in generateSequence(::readlnOrNull)) {
        val words = raw.trim().split(Regex("""\\s+""")).filter { it.isNotEmpty() }
        if (words.isEmpty()) continue
        try {
            run(ledger, words).forEach(::println)
        } catch (e: LedgerException) {
            println("error: ${e.message}")
        }
    }
    println("accounts ${ledger.accounts.size}")
}
''')

S['php'] = ('''
<?php

class LedgerException extends Exception {}

const COMMANDS = [
    'open' => ['open <name> <amount>', 2],
    'deposit' => ['deposit <name> <amount>', 2],
    'withdraw' => ['withdraw <name> <amount>', 2],
    'transfer' => ['transfer <from> <to> <amount>', 3],
    'undo' => ['undo', 0],
    'history' => ['history <name>', 1],
    'report' => ['report', 0],
];

/** A whole number from 1 to 999999, written with digits only. */
function amount(string $text): int
{
    @TODO@
    return 0;
}

class Ledger
{
    /** @var array<string, int[]> name -> signed changes */
    public array $accounts = [];
    /** @var array<int, array{string, array}> command line, accounts before it */
    public array $undo = [];

    /** A copy that shares nothing with the accounts. */
    public function snapshot(): array
    {
        @TODO@
        return [];
    }

    public function balance(string $name): int
    {
        @TODO@
        return 0;
    }

    /** @return string[] */
    public function ranking(): array
    {
        @TODO@
        return [];
    }
}

/** Carries out one command and returns the lines to print. */
function run(Ledger $ledger, array $words): array
{
    @TODO@
    return [];
}

$ledger = new Ledger();
foreach (explode("\\n", stream_get_contents(STDIN)) as $raw) {
    $words = preg_split('/\\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if (!$words) {
        continue;
    }
    try {
        foreach (run($ledger, $words) as $line) {
            echo $line, "\\n";
        }
    } catch (LedgerException $e) {
        echo "error: ", $e->getMessage(), "\\n";
    }
}
echo "accounts ", count($ledger->accounts), "\\n";
''', '''
<?php

class LedgerException extends Exception {}

const COMMANDS = [
    'open' => ['open <name> <amount>', 2],
    'deposit' => ['deposit <name> <amount>', 2],
    'withdraw' => ['withdraw <name> <amount>', 2],
    'transfer' => ['transfer <from> <to> <amount>', 3],
    'undo' => ['undo', 0],
    'history' => ['history <name>', 1],
    'report' => ['report', 0],
];

/** A whole number from 1 to 999999, written with digits only. */
function amount(string $text): int
{
    if (!preg_match('/^[0-9]{1,6}$/', $text) || (int) $text < 1) {
        throw new LedgerException("bad amount $text");
    }
    return (int) $text;
}

class Ledger
{
    /** @var array<string, int[]> name -> signed changes */
    public array $accounts = [];
    /** @var array<int, array{string, array}> command line, accounts before it */
    public array $undo = [];

    /** A copy that shares nothing with the accounts: PHP copies arrays when they are assigned. */
    public function snapshot(): array
    {
        return $this->accounts;
    }

    public function balance(string $name): int
    {
        return array_sum($this->accounts[$name]);
    }

    public function need(string $name): void
    {
        if (!array_key_exists($name, $this->accounts)) {
            throw new LedgerException("no account $name");
        }
    }

    /** @return string[] */
    public function ranking(): array
    {
        $names = array_map('strval', array_keys($this->accounts));
        usort($names, fn($x, $y) => [$this->balance($y), $x] <=> [$this->balance($x), $y]);
        return $names;
    }
}

/** Carries out one command and returns the lines to print. */
function run(Ledger $ledger, array $words): array
{
    [$command, $args] = [$words[0], array_slice($words, 1)];
    if (!isset(COMMANDS[$command])) {
        throw new LedgerException("unknown command $command");
    }
    [$usage, $size] = COMMANDS[$command];
    if (count($args) !== $size) {
        throw new LedgerException("usage: $usage");
    }
    if ($command === 'undo') {
        if (!$ledger->undo) {
            throw new LedgerException('nothing to undo');
        }
        [$line, $before] = array_pop($ledger->undo);
        $ledger->accounts = $before;
        return ["undone $line"];
    }
    if ($command === 'history') {
        $ledger->need($args[0]);
        $parts = array_map(fn($c) => $c > 0 ? "+$c" : "$c", $ledger->accounts[$args[0]]);
        return ["{$args[0]}: " . implode(', ', $parts)];
    }
    if ($command === 'report') {
        if (!$ledger->accounts) {
            return ['(no accounts)'];
        }
        $lines = array_map(fn($n) => "$n " . $ledger->balance($n), $ledger->ranking());
        $total = array_sum(array_map(fn($n) => $ledger->balance((string) $n), array_keys($ledger->accounts)));
        return [...$lines, "total $total"];
    }
    $a = amount($args[count($args) - 1]);
    $before = $ledger->snapshot();
    if ($command === 'open') {
        if (array_key_exists($args[0], $ledger->accounts)) {
            throw new LedgerException("account exists {$args[0]}");
        }
        $ledger->accounts[$args[0]] = [$a];
    } elseif ($command === 'deposit') {
        $ledger->need($args[0]);
        $ledger->accounts[$args[0]][] = $a;
    } elseif ($command === 'withdraw') {
        $ledger->need($args[0]);
        if ($ledger->balance($args[0]) < $a) {
            throw new LedgerException("insufficient funds {$args[0]}");
        }
        $ledger->accounts[$args[0]][] = -$a;
    } else {
        [$src, $dst] = $args;
        $ledger->need($src);
        $ledger->need($dst);
        if ($src === $dst) {
            throw new LedgerException('same account');
        }
        if ($ledger->balance($src) < $a) {
            throw new LedgerException("insufficient funds $src");
        }
        $ledger->accounts[$src][] = -$a;
        $ledger->accounts[$dst][] = $a;
    }
    $ledger->undo[] = [implode(' ', $words), $before];
    return [];
}

$ledger = new Ledger();
foreach (explode("\\n", stream_get_contents(STDIN)) as $raw) {
    $words = preg_split('/\\s+/', trim($raw), -1, PREG_SPLIT_NO_EMPTY);
    if (!$words) {
        continue;
    }
    try {
        foreach (run($ledger, $words) as $line) {
            echo $line, "\\n";
        }
    } catch (LedgerException $e) {
        echo "error: ", $e->getMessage(), "\\n";
    }
}
echo "accounts ", count($ledger->accounts), "\\n";
''')

S['ruby'] = ('''
class LedgerError < StandardError; end

COMMANDS = {
  'open' => ['open <name> <amount>', 2],
  'deposit' => ['deposit <name> <amount>', 2],
  'withdraw' => ['withdraw <name> <amount>', 2],
  'transfer' => ['transfer <from> <to> <amount>', 3],
  'undo' => ['undo', 0],
  'history' => ['history <name>', 1],
  'report' => ['report', 0]
}.freeze

# A whole number from 1 to 999999, written with digits only.
def amount(text)
  @TODO@
  0
end

class Ledger
  attr_accessor :accounts
  attr_reader :undo

  def initialize
    @accounts = {} # name -> array of signed changes
    @undo = [] # [command line, accounts before it]
  end

  # A deep copy: the arrays are copied too, so later changes cannot reach it.
  def snapshot
    @TODO@
    @accounts
  end

  def balance(name)
    @TODO@
    0
  end

  def ranking
    @TODO@
    []
  end
end

# Carries out one command and returns the lines to print.
def run(ledger, words)
  @TODO@
  []
end

ledger = Ledger.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(ledger, words).each { |line| puts line }
  rescue LedgerError => e
    puts "error: #{e.message}"
  end
end
puts "accounts #{ledger.accounts.size}"
''', '''
class LedgerError < StandardError; end

COMMANDS = {
  'open' => ['open <name> <amount>', 2],
  'deposit' => ['deposit <name> <amount>', 2],
  'withdraw' => ['withdraw <name> <amount>', 2],
  'transfer' => ['transfer <from> <to> <amount>', 3],
  'undo' => ['undo', 0],
  'history' => ['history <name>', 1],
  'report' => ['report', 0]
}.freeze

# A whole number from 1 to 999999, written with digits only.
def amount(text)
  raise LedgerError, "bad amount #{text}" unless text.match?(/\\A[0-9]{1,6}\\z/) && text.to_i >= 1

  text.to_i
end

class Ledger
  attr_accessor :accounts
  attr_reader :undo

  def initialize
    @accounts = {} # name -> array of signed changes
    @undo = [] # [command line, accounts before it]
  end

  # A deep copy: the arrays are copied too, so later changes cannot reach it.
  def snapshot
    @accounts.transform_values(&:dup)
  end

  def balance(name)
    @accounts.fetch(name).sum
  end

  def changes(name)
    @accounts.fetch(name) { raise LedgerError, "no account #{name}" }
  end

  def ranking
    @accounts.keys.sort_by { |n| [-balance(n), n] }
  end
end

# Carries out one command and returns the lines to print.
def run(ledger, words)
  command, *args = words
  usage, size = COMMANDS.fetch(command) { raise LedgerError, "unknown command #{command}" }
  raise LedgerError, "usage: #{usage}" unless args.size == size

  acc = ledger.accounts
  case command
  when 'undo'
    line, before = ledger.undo.pop
    raise LedgerError, 'nothing to undo' unless line

    ledger.accounts = before
    return ["undone #{line}"]
  when 'history'
    return ["#{args[0]}: " + ledger.changes(args[0]).map { |c| c.positive? ? "+#{c}" : c.to_s }.join(', ')]
  when 'report'
    return ['(no accounts)'] if acc.empty?

    return ledger.ranking.map { |n| "#{n} #{ledger.balance(n)}" } + ["total #{acc.keys.sum { |n| ledger.balance(n) }}"]
  end
  a = amount(args.last)
  before = ledger.snapshot
  case command
  when 'open'
    raise LedgerError, "account exists #{args[0]}" if acc.key?(args[0])

    acc[args[0]] = [a]
  when 'deposit'
    ledger.changes(args[0]) << a
  when 'withdraw'
    c = ledger.changes(args[0])
    raise LedgerError, "insufficient funds #{args[0]}" if ledger.balance(args[0]) < a

    c << -a
  else
    from = ledger.changes(args[0])
    to = ledger.changes(args[1])
    raise LedgerError, 'same account' if args[0] == args[1]
    raise LedgerError, "insufficient funds #{args[0]}" if ledger.balance(args[0]) < a

    from << -a
    to << a
  end
  ledger.undo << [words.join(' '), before]
  []
end

ledger = Ledger.new
$stdin.each_line do |raw|
  words = raw.split
  next if words.empty?

  begin
    run(ledger, words).each { |line| puts line }
  rescue LedgerError => e
    puts "error: #{e.message}"
  end
end
puts "accounts #{ledger.accounts.size}"
''')
