---
title: Exam: Functional style and iterators
---

<!-- quiz -->
1. What does `func Map[T, U any](xs []T, f func(T) U) []U` need from callers?
   - [ ] Explicit type arguments always
   - [x] Usually nothing extra: T and U are inferred
   - [ ] An interface
   > Inference works from the arguments.
2. What is an `iter.Seq[int]`?
   - [ ] A slice of ints
   - [x] A function that yields ints to a `range` loop
   - [ ] A channel
   > Its type is `func(yield func(int) bool)`.
3. What should an iterator do when `yield` returns false?
   - [ ] Keep yielding
   - [x] Stop and return
   - [ ] Panic
   > The loop used `break`.
<!-- /quiz -->

<!-- task -->
## Sales by region

Each line is `region product amount`. Write generic `Filter` and `GroupSum` helpers (or use loops inside them) to keep sales of at least 100 and sum them per region. Print `region total`, highest first and A to Z on ties.

```go starter
package main

import "fmt"

type Sale struct {
	Region, Product string
	Amount          int
}

// your code here

func main() {
	var sales []Sale
	for {
		var s Sale
		if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
			break
		}
		sales = append(sales, s)
	}
	fmt.Print("")
	_ = sales
}
```

```go solution
package main

import (
	"cmp"
	"fmt"
	"maps"
	"slices"
)

type Sale struct {
	Region, Product string
	Amount          int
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

func GroupSum[T any, K comparable](xs []T, key func(T) K, val func(T) int) map[K]int {
	out := map[K]int{}
	for _, x := range xs {
		out[key(x)] += val(x)
	}
	return out
}

func main() {
	var sales []Sale
	for {
		var s Sale
		if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
			break
		}
		sales = append(sales, s)
	}
	big := Filter(sales, func(s Sale) bool { return s.Amount >= 100 })
	totals := GroupSum(big, func(s Sale) string { return s.Region }, func(s Sale) int { return s.Amount })
	regions := slices.Collect(maps.Keys(totals))
	slices.SortFunc(regions, func(a, b string) int {
		return cmp.Or(cmp.Compare(totals[b], totals[a]), cmp.Compare(a, b))
	})
	for _, r := range regions {
		fmt.Println(r, totals[r])
	}
}
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Theory.** Generic helpers take functions that pick out what varies (the condition, the key, the value), so the same code filters and groups any data. `K comparable` is required because `K` is used as a map key.

**Practice.** Filtering first means regions with only small sales never appear. Sort the keys with `cmp.Or` for "total descending, then name".
<!-- /task -->

<!-- task -->
## Lazy primes

Write `Primes() iter.Seq[int]` yielding 2, 3, 5, 7, … forever, and generic `Drop` and `Take` adapters on `iter.Seq`. The input is `skip take`; print the selected primes separated by spaces, using `slices.Collect` and `fmt.Println`.

```go starter
package main

import (
	"fmt"
	"iter"
)

func Primes() iter.Seq[int] {
	return func(yield func(int) bool) {
		// your code here
	}
}

func main() {
	var skip, take int
	fmt.Scan(&skip, &take)
	for p := range Primes() {
		fmt.Println(p, skip, take)
		break
	}
}
```

```go solution
package main

import (
	"fmt"
	"iter"
	"slices"
	"strings"
)

func Primes() iter.Seq[int] {
	return func(yield func(int) bool) {
		var found []int
		for n := 2; ; n++ {
			isPrime := true
			for _, p := range found {
				if p*p > n {
					break
				}
				if n%p == 0 {
					isPrime = false
					break
				}
			}
			if isPrime {
				found = append(found, n)
				if !yield(n) {
					return
				}
			}
		}
	}
}

func Drop[V any](seq iter.Seq[V], n int) iter.Seq[V] {
	return func(yield func(V) bool) {
		i := 0
		for v := range seq {
			if i++; i <= n {
				continue
			}
			if !yield(v) {
				return
			}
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
			if i++; i == n {
				return
			}
		}
	}
}

func main() {
	var skip, take int
	fmt.Scan(&skip, &take)
	primes := slices.Collect(Take(Drop(Primes(), skip), take))
	fmt.Println(strings.Trim(fmt.Sprint(primes), "[]"))
}
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Theory.** An `iter.Seq` produces values only while the consumer keeps asking; when `yield` returns `false` the iterator must return. That is why an endless `for` inside `Primes` is safe.

**Practice.** Adapters wrap one sequence in another: `Drop` skips the first `n`, `Take` stops after `n`. `slices.Collect` pulls exactly the values needed; `strings.Trim(fmt.Sprint(s), "[]")` prints them space-separated.
<!-- /task -->
