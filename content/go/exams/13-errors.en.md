---
title: Exam: Errors and exceptions
---

<!-- quiz -->
1. What does `errors.Is(err, fs.ErrNotExist)` check?
   - [ ] Whether the message contains "not exist"
   - [x] Whether err is or wraps that sentinel error
   - [ ] Whether err is nil
   > It follows `%w` wrapping.
2. What turns a value into an `error`?
   - [x] An `Error() string` method
   - [ ] Embedding `error`
   - [ ] The name ending in Error
   > `error` is a one-method interface.
3. Where does `recover()` work?
   - [ ] Anywhere
   - [x] Inside a deferred function during a panic
   - [ ] Only in main
   > Elsewhere it returns nil.
<!-- /quiz -->

<!-- task -->
## Parse a date

Write `parseDate(s string) (y, m, d int, err error)` for `YYYY-MM-DD` text. Return errors `bad format`, `bad month` (not 1 to 12) or `bad day` (not valid for the month, with February 29 only in leap years). Print `ok y/m/d` or `error: <msg>` for each line.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func parseDate(s string) (y, m, d int, err error) {
	// your code here
	return
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		y, m, d, err := parseDate(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("ok %d/%d/%d\n", y, m, d)
	}
}
```

```go solution
package main

import (
	"bufio"
	"errors"
	"fmt"
	"os"
)

func parseDate(s string) (y, m, d int, err error) {
	var rest string
	if n, _ := fmt.Sscanf(s, "%4d-%2d-%2d%s", &y, &m, &d, &rest); n != 3 || len(s) != 10 {
		return 0, 0, 0, errors.New("bad format")
	}
	if m < 1 || m > 12 {
		return 0, 0, 0, errors.New("bad month")
	}
	leap := y%4 == 0 && (y%100 != 0 || y%400 == 0)
	days := []int{31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}[m-1]
	if m == 2 && leap {
		days = 29
	}
	if d < 1 || d > days {
		return 0, 0, 0, errors.New("bad day")
	}
	return y, m, d, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		y, m, d, err := parseDate(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("ok %d/%d/%d\n", y, m, d)
	}
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Theory.** Returning an `error` as the last result makes failure part of the signature; the caller handles it right away. Each check returns at the first problem, so later checks can assume the earlier ones passed.

**Practice.** `fmt.Sscanf` with `%4d-%2d-%2d` reads the three numbers and reports how many it matched; checking the length rejects extra text. Leap years: divisible by 4, except centuries not divisible by 400.
<!-- /task -->

<!-- task -->
## Stock errors

Define `type StockError struct { Item string; Left int }` with `Error()` returning `only <Left> left`, and a sentinel `ErrUnknown = errors.New("unknown item")`. `take` returns them (wrap the sentinel with `fmt.Errorf("take %s: %w", item, ErrUnknown)`). The first line is `item=qty` pairs, then `item n` lines. Print `took n item`, `stock error (item): msg` via `errors.As`, or `unknown: msg` via `errors.Is`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func take(stock map[string]int, item string, n int) error {
	// your code here
	return nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	stock := map[string]int{}
	for _, pair := range strings.Fields(sc.Text()) {
		k, v, _ := strings.Cut(pair, "=")
		stock[k], _ = strconv.Atoi(v)
	}
	for sc.Scan() {
		item, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if err := take(stock, item, n); err != nil {
			fmt.Println(err)
			continue
		}
		fmt.Printf("took %d %s\n", n, item)
	}
}
```

```go solution
package main

import (
	"bufio"
	"errors"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type StockError struct {
	Item string
	Left int
}

func (e *StockError) Error() string { return fmt.Sprintf("only %d left", e.Left) }

var ErrUnknown = errors.New("unknown item")

func take(stock map[string]int, item string, n int) error {
	have, ok := stock[item]
	if !ok {
		return fmt.Errorf("take %s: %w", item, ErrUnknown)
	}
	if have < n {
		return &StockError{Item: item, Left: have}
	}
	stock[item] = have - n
	return nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	stock := map[string]int{}
	for _, pair := range strings.Fields(sc.Text()) {
		k, v, _ := strings.Cut(pair, "=")
		stock[k], _ = strconv.Atoi(v)
	}
	for sc.Scan() {
		item, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		err := take(stock, item, n)
		var se *StockError
		switch {
		case err == nil:
			fmt.Printf("took %d %s\n", n, item)
		case errors.As(err, &se):
			fmt.Printf("stock error (%s): %v\n", se.Item, err)
		case errors.Is(err, ErrUnknown):
			fmt.Println("unknown:", err)
		}
	}
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
unknown: take milk: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Theory.** A custom error type carries data (`Item`, `Left`); `errors.As` finds it and fills `se`. A sentinel wrapped with `%w` keeps its identity, so `errors.Is` still recognises it under the added context.

**Practice.** Use the comma-ok lookup to tell a missing item from a stock of 0. Change the map only after both checks pass.
<!-- /task -->
