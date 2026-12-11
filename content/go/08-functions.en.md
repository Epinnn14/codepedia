---
title: Functions
level: beginner
minutes: 25
summary: Parameters and results, multiple return values and named results, variadic functions, functions as values, closures, and defer.
---

## Declaring functions

`func name(params) result { … }`. Each parameter has a type after its name; consecutive parameters of the same type can share it (`a, b int`). Arguments are passed **by value**: the function gets copies.

<!-- diagram: call-stack -->

```go run
package main

import "fmt"

func bmi(weightKg, heightM float64) float64 {
	return weightKg / (heightM * heightM)
}

func double(n int) {
	n *= 2 // changes the copy only
}

func main() {
	fmt.Printf("%.1f\n", bmi(60, 1.65))
	x := 5
	double(x)
	fmt.Println(x)
}
```
```output
22.0
5
```

## Multiple results

A function can return several values, most often a result and an `error`. **Named results** act as variables declared at the top of the function; a bare `return` returns their current values. Use named results for documentation in short functions, not to save typing in long ones.

```go run
package main

import "fmt"

func divmod(a, b int) (int, int) {
	return a / b, a % b
}

func minMax(values []int) (lo, hi int) {
	lo, hi = values[0], values[0]
	for _, v := range values[1:] {
		lo = min(lo, v)
		hi = max(hi, v)
	}
	return
}

func main() {
	q, r := divmod(17, 5)
	fmt.Println(q, r)
	lo, hi := minMax([]int{7, 3, 9, 4})
	fmt.Println(lo, hi)
}
```
```output
3 2
3 9
```

`min` and `max` are built in since Go 1.21.

## Variadic functions

`func sum(nums ...int)` accepts any number of arguments, which arrive as a slice. To pass an existing slice, spread it with `nums...`.

```go run
package main

import (
	"fmt"
	"strings"
)

func sum(nums ...int) int {
	total := 0
	for _, n := range nums {
		total += n
	}
	return total
}

func joinWith(sep string, parts ...string) string {
	return strings.Join(parts, sep)
}

func main() {
	prices := []int{5000, 12500, 2500}
	fmt.Println(sum(), sum(1, 2), sum(prices...))
	fmt.Println(joinWith("-", "a", "b", "c"))
}
```
```output
0 3 20000
a-b-c
```

## Functions are values

Functions can be stored in variables, passed as arguments and returned. A function type is written `func(int) string`. A **closure** is a function literal that uses variables from around it; those variables live as long as the closure does.

```go run
package main

import "fmt"

func apply(values []int, f func(int) int) []int {
	out := make([]int, len(values))
	for i, v := range values {
		out[i] = f(v)
	}
	return out
}

func counter() func() int {
	count := 0
	return func() int {
		count++
		return count
	}
}

func main() {
	square := func(n int) int { return n * n }
	fmt.Println(apply([]int{1, 2, 3}, square))
	fmt.Println(apply([]int{1, 2, 3}, func(n int) int { return n + 10 }))

	next := counter()
	other := counter()
	fmt.Println(next(), next(), other(), next())
}
```
```output
[1 4 9]
[11 12 13]
1 2 1 3
```

## defer

`defer f()` schedules a call to run when the surrounding function returns, however it returns (normally, early, or by panicking). Deferred calls run last-in, first-out. It keeps clean-up next to setup: open a file, then immediately `defer file.Close()`.

```go run
package main

import "fmt"

func process(name string) {
	fmt.Println("open", name)
	defer fmt.Println("close", name)
	for i := range 3 {
		defer fmt.Println("deferred", i)
	}
	if name == "" {
		return
	}
	fmt.Println("working on", name)
}

func main() {
	process("report.txt")
}
```
```output
open report.txt
working on report.txt
deferred 2
deferred 1
deferred 0
close report.txt
```

Arguments of a deferred call are evaluated immediately, which is why each `deferred` line prints its own `i`.

<!-- quiz -->
1. How are arguments passed to Go functions?
   - [ ] By reference
   - [x] By value (copies)
   - [ ] It depends on the name
   > Pass a pointer to let the function change a variable.
2. How do you pass a slice `xs` to `func sum(nums ...int)`?
   - [ ] `sum(xs)`
   - [x] `sum(xs...)`
   - [ ] `sum(*xs)`
   > `...` spreads the slice into the variadic parameter.
3. When does a deferred call run?
   - [ ] Immediately
   - [x] When the surrounding function returns
   - [ ] When the program exits
   > Several defers run in reverse order.
4. What does `counter()` return in the lesson?
   - [ ] An int
   - [x] A closure with its own `count`
   - [ ] A pointer
   > Each call creates a new `count`.
<!-- /quiz -->
