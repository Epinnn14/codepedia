---
title: Functional style and iterators
level: advanced
minutes: 25
summary: Functions as arguments, generic Map, Filter and Reduce, sorting with comparison functions, and iterators with iter.Seq and range-over-func.
---

## Functions as building blocks

Go is not a functional language, but functions are values and generics make small reusable helpers easy. Go style still favours a plain `for` loop when it is clearer; reach for helpers when the same shape repeats.

<!-- diagram: pipeline -->

```go run
package main

import "fmt"

func Map[T, U any](xs []T, f func(T) U) []U {
	out := make([]U, 0, len(xs))
	for _, x := range xs {
		out = append(out, f(x))
	}
	return out
}

func Filter[T any](xs []T, keep func(T) bool) []T {
	var out []T
	for _, x := range xs {
		if keep(x) {
			out = append(out, x)
		}
	}
	return out
}

func Reduce[T, A any](xs []T, start A, f func(A, T) A) A {
	acc := start
	for _, x := range xs {
		acc = f(acc, x)
	}
	return acc
}

type Order struct {
	Customer string
	Total    int
	Paid     bool
}

func main() {
	orders := []Order{{"Ana", 120000, true}, {"Budi", 45000, false}, {"Cici", 200000, true}}
	paid := Filter(orders, func(o Order) bool { return o.Paid })
	totals := Map(paid, func(o Order) int { return o.Total })
	revenue := Reduce(totals, 0, func(sum, t int) int { return sum + t })
	fmt.Println(totals, revenue)
	fmt.Println(Map([]int{1, 2, 3}, func(n int) string { return fmt.Sprint(n * n) }))
}
```
```output
[120000 200000] 320000
[1 4 9]
```

## Sorting with comparison functions

`slices.SortFunc` and `slices.SortStableFunc` take a function returning negative, zero or positive. `cmp.Compare` and `cmp.Or` build multi-key orderings; `strings.Compare` does the same for strings.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Student struct {
	Name  string
	Score int
}

func main() {
	students := []Student{{"Budi", 80}, {"Ana", 92}, {"Cici", 80}, {"Dedi", 70}}
	slices.SortFunc(students, func(a, b Student) int {
		return cmp.Or(cmp.Compare(b.Score, a.Score), cmp.Compare(a.Name, b.Name))
	})
	fmt.Println(students)
	i := slices.IndexFunc(students, func(s Student) bool { return s.Score < 75 })
	fmt.Println("first below 75:", students[i].Name)
}
```
```output
[{Ana 92} {Budi 80} {Cici 80} {Dedi 70}]
first below 75: Dedi
```

## Iterators

Since Go 1.23 a function of type `iter.Seq[V]` (`func(yield func(V) bool)`) can be used directly in `for … range`. The iterator calls `yield` for each value and stops when `yield` returns `false` (the loop hit `break`). Values are produced one at a time, so sequences can be endless. The standard library returns iterators from `maps.Keys`, `slices.Values`, `strings.SplitSeq` and more.

```go run
package main

import (
	"fmt"
	"iter"
	"slices"
)

func Fibonacci() iter.Seq[int] {
	return func(yield func(int) bool) {
		a, b := 0, 1
		for {
			if !yield(a) {
				return
			}
			a, b = b, a+b
		}
	}
}

func Take[V any](seq iter.Seq[V], n int) iter.Seq[V] {
	return func(yield func(V) bool) {
		if n <= 0 {
			return
		}
		i := 0
		for v := range seq {
			if !yield(v) {
				return
			}
			i++
			if i == n {
				return
			}
		}
	}
}

func main() {
	for f := range Fibonacci() {
		if f > 50 {
			break
		}
		fmt.Print(f, " ")
	}
	fmt.Println()
	fmt.Println(slices.Collect(Take(Fibonacci(), 10)))
}
```
```output
0 1 1 2 3 5 8 13 21 34 
[0 1 1 2 3 5 8 13 21 34]
```

`slices.Collect` turns any `iter.Seq` into a slice. `iter.Seq2[K, V]` yields pairs, like `for k, v := range`.

```go run
package main

import (
	"fmt"
	"iter"
	"strings"
)

func Enumerate[V any](xs []V) iter.Seq2[int, V] {
	return func(yield func(int, V) bool) {
		for i, x := range xs {
			if !yield(i+1, x) {
				return
			}
		}
	}
}

func main() {
	for n, word := range Enumerate([]string{"go", "is", "fun"}) {
		fmt.Println(n, word)
	}
	for part := range strings.SplitSeq("a,b,c", ",") {
		fmt.Print("[", part, "]")
	}
	fmt.Println()
}
```
```output
1 go
2 is
3 fun
[a][b][c]
```

<!-- quiz -->
1. What does a generic `Map[T, U any]` let you do?
   - [x] Transform a slice of any type into a slice of another type
   - [ ] Create maps
   - [ ] Sort values
   > T is the input element type, U the output.
2. What does `cmp.Or(a, b)` return?
   - [ ] `a || b`
   - [x] The first argument that is not zero
   - [ ] The larger value
   > Ideal for "sort by this, then by that".
3. When does an `iter.Seq` stop producing values?
   - [ ] Never
   - [x] When `yield` returns false or the iterator returns
   - [ ] After 100 values
   > `break` in the loop makes `yield` return false.
4. Which turns an iterator into a slice?
   - [x] `slices.Collect`
   - [ ] `append`
   - [ ] `make`
   > `slices.Sorted` collects and sorts.
<!-- /quiz -->
