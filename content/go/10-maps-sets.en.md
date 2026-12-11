---
title: Maps, dictionaries and sets
level: intermediate
minutes: 20
summary: map[K]V, the comma-ok idiom, delete, counting and grouping, iterating in a stable order, and sets as maps.
---

## Maps

`map[string]int` maps string keys to int values. Create one with a literal or `make`. Reading a missing key returns the value type's **zero value**, which is often exactly what you want for counters. To tell "missing" from "zero", use the **comma-ok** form: `v, ok := m[key]`.

<!-- diagram: hash-buckets -->

```go run
package main

import "fmt"

func main() {
	stock := map[string]int{"rice": 25, "salt": 4}
	stock["coffee"] = 7
	stock["salt"]--
	fmt.Println(stock, len(stock))

	fmt.Println(stock["tea"])
	if qty, ok := stock["tea"]; !ok {
		fmt.Println("no tea in stock", qty)
	}
	delete(stock, "rice")
	fmt.Println(stock)

	prices := make(map[string]float64)
	prices["tea"] = 4.5
	fmt.Println(prices)
}
```
```output
map[coffee:7 rice:25 salt:3] 3
0
no tea in stock 0
map[coffee:7 salt:3]
map[tea:4.5]
```

`fmt` prints maps with their keys sorted, so the output is stable. A `nil` map (declared with `var m map[string]int` and never made) can be read but panics when written to; always create maps with a literal or `make`.

## Counting and grouping

The zero value makes counting a one-liner: `counts[word]++`. Grouping appends to a slice stored in the map; `append` on a missing key starts from a `nil` slice, which works.

```go run
package main

import (
	"cmp"
	"fmt"
	"maps"
	"slices"
	"strings"
)

func main() {
	words := strings.Fields("the cat and the hat and the bat")
	counts := map[string]int{}
	for _, w := range words {
		counts[w]++
	}
	keys := slices.Collect(maps.Keys(counts))
	slices.SortFunc(keys, func(a, b string) int {
		return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
	})
	for _, k := range keys[:3] {
		fmt.Println(k, counts[k])
	}

	byLetter := map[byte][]string{}
	for _, w := range words {
		byLetter[w[0]] = append(byLetter[w[0]], w)
	}
	fmt.Println(len(byLetter), byLetter['t'])
}
```
```output
the 3
and 2
bat 1
5 [the the the]
```

`cmp.Or` returns the first non-zero comparison: by count (descending), then alphabetically. `slices.Collect(maps.Keys(m))` gathers the keys into a slice; `slices.Sorted(maps.Keys(m))` does that and sorts in one step.

## Sets

Go has no set type. A `map[T]bool` or, to use no memory for values, `map[T]struct{}` works as a set: add with `s[x] = struct{}{}`, test with `_, ok := s[x]`.

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

type Set map[string]struct{}

func (s Set) Add(v string)      { s[v] = struct{}{} }
func (s Set) Has(v string) bool { _, ok := s[v]; return ok }
func (s Set) Sorted() []string  { return slices.Sorted(maps.Keys(s)) }

func main() {
	morning, evening := Set{}, Set{}
	for _, n := range []string{"Ana", "Budi", "Cici", "Ana"} {
		morning.Add(n)
	}
	evening.Add("Cici")
	evening.Add("Dedi")

	both := Set{}
	for n := range morning {
		if evening.Has(n) {
			both.Add(n)
		}
	}
	fmt.Println(len(morning), morning.Has("Budi"), both.Sorted(), morning.Sorted())
}
```
```output
3 true [Cici] [Ana Budi Cici]
```

Methods on a named map type (`Set`) are covered in lesson 11; here they just make the set read naturally.

## Keys

Any **comparable** type can be a key: numbers, strings, booleans, arrays, and structs made of comparable fields. Slices, maps and functions cannot. A struct key is a neat way to index by two values at once.

```go run
package main

import "fmt"

type Cell struct{ Row, Col int }

func main() {
	board := map[Cell]string{}
	board[Cell{0, 0}] = "X"
	board[Cell{1, 1}] = "O"
	fmt.Println(board[Cell{1, 1}], board[Cell{2, 2}] == "", len(board))
}
```
```output
O true 2
```

<!-- quiz -->
1. What does reading `m["missing"]` from a `map[string]int` give?
   - [ ] A panic
   - [x] `0`
   - [ ] `nil`
   > Missing keys give the zero value.
2. How do you know whether a key exists?
   - [x] `v, ok := m[k]`
   - [ ] `m.has(k)`
   - [ ] `k in m`
   > `ok` is false when the key is missing.
3. What happens when you write to a nil map?
   - [ ] It is created automatically
   - [x] A panic
   - [ ] Nothing
   > Create maps with `make` or a literal.
4. Which type is commonly used as a set of strings?
   - [ ] `[]string`
   - [x] `map[string]struct{}`
   - [ ] `set[string]`
   > Empty struct values take no memory.
<!-- /quiz -->
