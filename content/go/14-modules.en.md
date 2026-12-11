---
title: Modules and the standard library
level: intermediate
minutes: 25
summary: Packages and modules, go.mod, imports and exported names, adding dependencies with go get, internal packages, and a tour of the standard library.
---

## Packages

A **package** is a folder of `.go` files that start with the same `package name` line. Names starting with a capital letter are exported; everything else is private to the package. A **module** is a tree of packages with a `go.mod` file at its root that names the module and lists its dependencies.

```text
shop/
├── go.mod              module example.com/shop
├── main.go             package main
├── cart/
│   └── cart.go         package cart
└── internal/
    └── tax/tax.go      package tax (only importable inside shop)
```

```go
// cart/cart.go
package cart

import "example.com/shop/internal/tax"

type Item struct {
	Name  string
	Price int
	Qty   int
}

// Total returns the price of all items including tax.
func Total(items []Item) int {
	sub := 0
	for _, it := range items {
		sub += it.Price * it.Qty
	}
	return tax.Add(sub)
}
```

```go
// main.go
package main

import (
	"fmt"

	"example.com/shop/cart"
)

func main() {
	items := []cart.Item{{Name: "tea", Price: 5000, Qty: 2}}
	fmt.Println(cart.Total(items))
}
```

- Import paths start with the module path (`example.com/shop/cart`); you then refer to the package by its name (`cart.Total`).
- A package named `internal` can only be imported by code inside the parent folder, a compiler-enforced way to keep helpers private.
- Import cycles (a imports b imports a) are not allowed; they usually mean a third package is missing.

## Dependencies

`go get github.com/google/uuid@latest` adds a dependency: `go.mod` records the version and `go.sum` records checksums so every build uses exactly the same code. `go mod tidy` removes what is no longer imported. Versions follow semantic versioning, and a major version 2 or higher becomes part of the path (`/v2`).

```text
module example.com/shop

go 1.26

require github.com/google/uuid v1.6.0
```

## The standard library

Go's standard library is large and well documented (pkg.go.dev/std); many programs need nothing else. Some packages you will meet constantly:

| Package | For |
| --- | --- |
| `fmt`, `strings`, `strconv`, `unicode` | text |
| `slices`, `maps`, `sort`, `cmp` | collections |
| `os`, `io`, `bufio`, `path/filepath` | files and streams |
| `encoding/json`, `encoding/csv` | data formats |
| `time`, `math`, `math/rand/v2` | time, maths, random numbers |
| `net/http` | HTTP clients and servers |
| `sync`, `context` | concurrency |
| `testing` | tests |

```go run
package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"path/filepath"
	"strings"
	"time"
	"unicode"
)

func main() {
	day := time.Date(2026, time.August, 17, 9, 30, 0, 0, time.UTC)
	fmt.Println(day.Format("2006-01-02 15:04"), day.Weekday(), day.AddDate(0, 0, 30).Format("02 Jan"))
	fmt.Println(math.Round(2.567*100)/100, math.Floor(-2.5), math.Inf(1))

	r := rand.New(rand.NewPCG(1, 2)) // seeded, so the result repeats
	fmt.Println(r.IntN(100), r.IntN(100))

	fmt.Println(filepath.Join("data", "2026", "report.csv"), filepath.Ext("photo.jpg"))
	fmt.Println(strings.Map(unicode.ToUpper, "go"), unicode.IsDigit('7'))
}
```
```output
2026-08-17 09:30 Monday 16 Sep
2.57 -3 +Inf
76 61
data/2026/report.csv .jpg
GO true
```

Go's time layout uses a reference date instead of codes like `%Y`: `2006-01-02 15:04:05` is "year-month-day hour:minute:second", because the reference time is 01/02 03:04:05PM 2006. A seeded random generator gives the same numbers every run, which keeps tests and examples repeatable.

<!-- quiz -->
1. What makes a name usable from another package?
   - [ ] The `export` keyword
   - [x] Starting with a capital letter
   - [ ] Being in main.go
   > Lower-case names are private to the package.
2. What does `go.sum` contain?
   - [ ] Test results
   - [x] Checksums of dependency versions
   - [ ] The module name
   > They make builds reproducible and tamper-evident.
3. Who can import `shop/internal/tax`?
   - [ ] Anyone
   - [x] Only code inside the `shop` tree
   - [ ] Only `main`
   > The compiler enforces `internal`.
4. In Go’s time layout, what does `2006` stand for?
   - [x] The year
   - [ ] Milliseconds
   - [ ] A time zone
   > Layouts are written with the reference date.
<!-- /quiz -->
