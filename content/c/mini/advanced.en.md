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

```c starter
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
    // your code here
    return -1;
}

/* a copy of the accounts that shares nothing with them */
static Accounts snapshot(const Ledger *l) {
    // your code here
    return l->accounts;
}

static int balance(const Account *a) {
    // your code here
    return 0;
}

/* fills out with the accounts in ranking order and returns how many */
static int ranking(Ledger *l, Account **out) {
    // your code here
    return 0;
}

/* carries out one command, printing its lines; returns NULL or an error message */
static const char *run(Ledger *l, char **words, int n) {
    // your code here
    return NULL;
}

int main(void) {
    static Ledger ledger;
    char line[256];
    while (fgets(line, sizeof line, stdin) != NULL) {
        char *words[8];
        int n = 0;
        for (char *w = strtok(line, " \t\r\n"); w && n < 8; w = strtok(NULL, " \t\r\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&ledger, words, n);
        if (err != NULL) {
            printf("error: %s\n", err);
        }
    }
    printf("accounts %d\n", ledger.accounts.count);
    return 0;
}
```

```c solution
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
    s->line[0] = '\0';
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
        printf("undone %s\n", s->line);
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
        printf("\n");
        return NULL;
    }
    if (strcmp(command, "report") == 0) {
        Account *ranked[MAX_ACCOUNTS];
        int count = ranking(l, ranked), total = 0;
        if (count == 0) {
            printf("(no accounts)\n");
            return NULL;
        }
        for (int i = 0; i < count; i++) {
            printf("%s %d\n", ranked[i]->name, balance(ranked[i]));
            total += balance(ranked[i]);
        }
        printf("total %d\n", total);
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
        for (char *w = strtok(line, " \t\r\n"); w && n < 8; w = strtok(NULL, " \t\r\n")) {
            words[n++] = w;
        }
        if (n == 0) {
            continue;
        }
        const char *err = run(&ledger, words, n);
        if (err != NULL) {
            printf("error: %s\n", err);
        }
    }
    printf("accounts %d\n", ledger.accounts.count);
    return 0;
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
