---
title: Idioms and good style
level: advanced
minutes: 25
summary: gofmt and naming, handling errors early, making zero values useful, accepting interfaces and returning structs, small packages, and the tools that keep Go code consistent.
---

## One format, short names

`gofmt` decides formatting, so nobody argues about it; run it on save. Names are short where their scope is short (`i`, `r` for a reader, `err`), descriptive where they travel far. Use **MixedCaps**, never underscores, and keep acronyms in one case (`userID`, `ServeHTTP`). A package name is part of every call (`strings.Split`), so do not repeat it: `bytes.Buffer`, not `bytes.ByteBuffer`.

## Handle errors first, keep the happy path left

Check each error right away and return early. The normal flow then reads straight down the left edge, with no `else` branches nesting deeper and deeper. Add context when you pass an error up (`fmt.Errorf("load %s: %w", name, err)`).

```go run
package main

import (
	"fmt"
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
	for _, line := range []string{"tea: 2", "cake", "rice: x", "milk: 0"} {
		o, err := parseOrder(line)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```
```output
{Item:tea Qty:2}
error: parse "cake": missing ':'
error: parse "rice: x": strconv.Atoi: parsing "x": invalid syntax
error: parse "milk: 0": quantity must be positive
```

`strings.Cut` splits around the first separator and reports whether it was found, a small helper that replaces many `Index` plus slicing dances.

## Make the zero value useful

Design types so their zero value works without a constructor: a zero `sync.Mutex` is unlocked, a zero `bytes.Buffer` is empty and ready, a `nil` slice can be appended to. Then `var x T` is always safe.

```go run
package main

import (
	"bytes"
	"fmt"
)

type Tally struct {
	counts map[string]int
}

func (t *Tally) Add(key string) {
	if t.counts == nil {
		t.counts = map[string]int{} // created on first use
	}
	t.counts[key]++
}

func main() {
	var t Tally // no constructor needed
	t.Add("go")
	t.Add("go")
	fmt.Println(t.counts)

	var buf bytes.Buffer
	buf.WriteString("ready ")
	buf.WriteString("to use")
	fmt.Println(buf.String())
}
```
```output
map[go:2]
ready to use
```

## Accept interfaces, return structs

Functions should ask for the **smallest interface** they need (`io.Reader`, `fmt.Stringer`, or one you define next to the function) and return concrete types. Callers can then pass anything suitable, and they get the full concrete type back. Define interfaces where they are used, not next to the implementation.

## Concurrency with care

Start goroutines only when there is a reason, make sure each one can finish (or be cancelled with a `context`), and prefer channels for handing work over and a mutex for guarding shared state.

## Tools

- `gofmt` / `goimports` for formatting and import lists,
- `go vet` for suspicious code, `staticcheck` or `golangci-lint` for more checks,
- `go test -race -cover ./...` in continuous integration,
- *Effective Go* and the Go Code Review Comments wiki for the community's conventions.

```go run
package main

import (
	"fmt"
	"strings"
)

// Namer is defined where it is used, and asks for only one method.
type Namer interface{ Name() string }

type Customer struct{ First, Last string }

func (c Customer) Name() string { return c.First + " " + c.Last }

type Shop struct{ Title string }

func (s Shop) Name() string { return s.Title }

func Greet(people ...Namer) string {
	names := make([]string, len(people))
	for i, p := range people {
		names[i] = p.Name()
	}
	return "Hello, " + strings.Join(names, " and ") + "!"
}

func main() {
	fmt.Println(Greet(Customer{"Ana", "Putri"}, Shop{"Warung Sari"}))
}
```
```output
Hello, Ana Putri and Warung Sari!
```

<!-- quiz -->
1. Which name follows Go style?
   - [ ] `user_id`
   - [x] `userID`
   - [ ] `UserId`
   > MixedCaps, acronyms in one case.
2. What does "keep the happy path left" mean?
   - [ ] Put normal code in else branches
   - [x] Return early on errors so normal code is not nested
   - [ ] Use tabs
   > Guard clauses keep indentation shallow.
3. Why is a useful zero value good design?
   - [x] `var x T` works without a constructor
   - [ ] It saves memory
   - [ ] It is required
   > Like sync.Mutex and bytes.Buffer.
4. Where should a small interface usually be defined?
   - [ ] Next to every implementation
   - [x] Where it is used
   - [ ] In a global interfaces package
   > Consumers define what they need.
<!-- /quiz -->
