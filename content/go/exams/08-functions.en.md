---
title: Exam: Functions
---

<!-- quiz -->
1. What does `func f() (int, error)` return?
   - [ ] A tuple object
   - [x] Two values
   - [ ] An int or an error
   > Callers receive both: `n, err := f()`.
2. In what order do three deferred calls run?
   - [ ] First to last
   - [x] Last to first
   - [ ] Random
   > Defers form a stack.
3. How do you pass slice `xs` to `func sum(nums ...int)`?
   - [x] `sum(xs...)`
   - [ ] `sum(xs)`
   - [ ] `sum(&xs)`
   > `...` spreads the slice.
<!-- /quiz -->

<!-- task -->
## Min, max and mean

Write `stats(nums ...float64) (lo, hi, mean float64, ok bool)` returning `ok = false` for no numbers. Each input line holds numbers separated by spaces; print `min max mean` with 2 decimals each, or `empty` for an empty line.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
	// your code here
	return
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		var nums []float64
		for _, f := range strings.Fields(sc.Text()) {
			n, _ := strconv.ParseFloat(f, 64)
			nums = append(nums, n)
		}
		if lo, hi, mean, ok := stats(nums...); ok {
			fmt.Printf("%.2f %.2f %.2f\n", lo, hi, mean)
		} else {
			fmt.Println("empty")
		}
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

func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
	if len(nums) == 0 {
		return
	}
	lo, hi = nums[0], nums[0]
	sum := 0.0
	for _, n := range nums {
		lo = min(lo, n)
		hi = max(hi, n)
		sum += n
	}
	return lo, hi, sum / float64(len(nums)), true
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		var nums []float64
		for _, f := range strings.Fields(sc.Text()) {
			n, _ := strconv.ParseFloat(f, 64)
			nums = append(nums, n)
		}
		if lo, hi, mean, ok := stats(nums...); ok {
			fmt.Printf("%.2f %.2f %.2f\n", lo, hi, mean)
		} else {
			fmt.Println("empty")
		}
	}
}
```

```tests
in:
3 9 6
out:
3.00 9.00 6.00
---
in:
2.5

-1 1
out:
2.50 2.50 2.50
empty
-1.00 1.00 0.00
---
in:
10 20 30 40
out:
10.00 40.00 25.00
```

<!-- explain -->
**Theory.** Named results start at their zero values, so a bare `return` in the empty case gives `0, 0, 0, false`. A variadic parameter receives a slice; `nums...` passes an existing slice to it.

**Practice.** Seed `lo` and `hi` with the first element, then fold in the rest with the built-in `min` and `max`. The `ok` flag lets the caller tell "no data" from real zeros.
<!-- /task -->

<!-- task -->
## Account closure

Write `makeAccount(start int) (deposit func(int), withdraw func(int) bool, balance func() int)`. `withdraw` returns `false` and changes nothing when the balance is too small. Input: the starting balance, then lines `d <n>` or `w <n>`. After each command print the balance, or `refused`.

```go starter
package main

import "fmt"

func makeAccount(start int) (func(int), func(int) bool, func() int) {
	// your code here
	return func(int) {}, func(int) bool { return false }, func() int { return start }
}

func main() {
	var start int
	fmt.Scan(&start)
	deposit, withdraw, balance := makeAccount(start)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		if cmd == "d" {
			deposit(n)
		} else if !withdraw(n) {
			fmt.Println("refused")
			continue
		}
		fmt.Println(balance())
	}
}
```

```go solution
package main

import "fmt"

func makeAccount(start int) (func(int), func(int) bool, func() int) {
	bal := start
	deposit := func(n int) { bal += n }
	withdraw := func(n int) bool {
		if n > bal {
			return false
		}
		bal -= n
		return true
	}
	balance := func() int { return bal }
	return deposit, withdraw, balance
}

func main() {
	var start int
	fmt.Scan(&start)
	deposit, withdraw, balance := makeAccount(start)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		if cmd == "d" {
			deposit(n)
		} else if !withdraw(n) {
			fmt.Println("refused")
			continue
		}
		fmt.Println(balance())
	}
}
```

```tests
in:
100
d 50
w 30
out:
150
120
---
in:
0
w 1
d 5
w 5
out:
refused
5
0
---
in:
10
w 10
w 1
out:
0
refused
```

<!-- explain -->
**Theory.** The three closures share one variable `bal`, which lives on after `makeAccount` returns; nothing else can reach it. Functions are values, so they can be returned like any other result.

**Practice.** Check before changing state, so a refused withdrawal leaves `bal` untouched. Returning several functions is uncommon in real Go (a struct with methods is more usual), but it shows closures clearly.
<!-- /task -->
