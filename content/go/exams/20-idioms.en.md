---
title: Exam: Idioms and good style
---

<!-- quiz -->
1. Which name follows Go style for an HTTP URL helper?
   - [ ] `parseHttpUrl`
   - [x] `parseHTTPURL`
   - [ ] `parse_http_url`
   > Acronyms keep one case.
2. What does "accept interfaces, return structs" mean?
   - [x] Parameters ask for the smallest behaviour needed; results are concrete types
   - [ ] Never use structs
   - [ ] Return `any`
   > Callers stay flexible and get full types back.
3. Why is a usable zero value good design?
   - [x] `var x T` works without a constructor
   - [ ] It is faster
   - [ ] gofmt requires it
   > Like `sync.Mutex` and `bytes.Buffer`.
<!-- /quiz -->

<!-- task -->
## Parse orders

Write `parseOrder(line string) (Order, error)` for lines like `tea: 2`. Errors (wrapped with the line in `%q`): `parse "<line>": missing ':'`, `parse "<line>": <strconv error>` and `parse "<line>": quantity must be positive`. Handle errors first and return early. Print `%+v` of each order or `error: <err>`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

type Order struct {
	Item string
	Qty  int
}

func parseOrder(line string) (Order, error) {
	// your code here
	return Order{Item: line}, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		o, err := parseOrder(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type Order struct {
	Item string
	Qty  int
}

func parseOrder(line string) (Order, error) {
	item, qtyText, ok := strings.Cut(line, ":")
	if !ok {
		return Order{}, fmt.Errorf("parse %q: missing ':'", line)
	}
	qty, err := strconv.Atoi(strings.TrimSpace(qtyText))
	if err != nil {
		return Order{}, fmt.Errorf("parse %q: %w", line, err)
	}
	if qty <= 0 {
		return Order{}, fmt.Errorf("parse %q: quantity must be positive", line)
	}
	return Order{Item: strings.TrimSpace(item), Qty: qty}, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		o, err := parseOrder(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```

```tests
in:
tea: 2
out:
{Item:tea Qty:2}
---
in:
cake
rice: x
out:
error: parse "cake": missing ':'
error: parse "rice: x": strconv.Atoi: parsing "x": invalid syntax
---
in:
milk: 0
  coffee :3
out:
error: parse "milk: 0": quantity must be positive
{Item:coffee Qty:3}
```

<!-- explain -->
**Theory.** Go code handles each failure right after the call that can fail and returns early, so the successful path reads straight down the left margin. Wrapping with `%w` adds context without hiding the cause.

**Practice.** `strings.Cut` splits at the first `:` and reports whether it was present; `strings.TrimSpace` cleans both parts. Return the zero `Order{}` alongside every error.
<!-- /task -->

<!-- task -->
## Zero value that works

Implement `type Tally struct` whose zero value is ready to use (create the map on first `Add`), with `Add(word string)` and `Top(n int) []string` returning up to `n` words as `word:count`, most frequent first and A to Z on ties. Read words from the input and print `Top(3)` joined by spaces.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Tally struct {
	// your code here
}

func (t *Tally) Add(word string) {}

func (t *Tally) Top(n int) []string { return nil }

func main() {
	var t Tally
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	for sc.Scan() {
		t.Add(sc.Text())
	}
	fmt.Println(strings.Join(t.Top(3), " "))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

type Tally struct {
	counts map[string]int
}

func (t *Tally) Add(word string) {
	if t.counts == nil {
		t.counts = map[string]int{}
	}
	t.counts[word]++
}

func (t *Tally) Top(n int) []string {
	words := slices.Collect(maps.Keys(t.counts))
	slices.SortFunc(words, func(a, b string) int {
		return cmp.Or(cmp.Compare(t.counts[b], t.counts[a]), cmp.Compare(a, b))
	})
	out := make([]string, 0, n)
	for _, w := range words[:min(n, len(words))] {
		out = append(out, fmt.Sprintf("%s:%d", w, t.counts[w]))
	}
	return out
}

func main() {
	var t Tally
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	for sc.Scan() {
		t.Add(sc.Text())
	}
	fmt.Println(strings.Join(t.Top(3), " "))
}
```

```tests
in:
go is fun and go is fast
out:
go:2 is:2 and:1
---
in:
b a
out:
a:1 b:1
---
in:
out:

```

<!-- explain -->
**Theory.** A type whose zero value works needs no constructor: `var t Tally` is ready. Reading from a nil map is allowed (it returns zero values), so only `Add`, which writes, must create the map.

**Practice.** `maps.Keys` on a nil map yields nothing, so `Top` works on an empty tally too. Cap the slice with `min(n, len(words))` to avoid slicing past the end.
<!-- /task -->
