---
title: Operators and expressions
level: beginner
minutes: 15
summary: Arithmetic and integer division, overflow, comparison, &&, || and !, why Go has no ternary operator, bit operators, and ++ as a statement.
---

## Arithmetic

`+ - * / %` work as expected, with one rule to remember: dividing two integers gives an integer (the fraction is dropped toward zero). Make one side a float to get a fraction. `%` is the remainder and keeps the sign of the left side. Integer division by a constant zero does not compile; by a variable that is zero, it panics.

```go run
package main

import (
	"fmt"
	"math"
)

func main() {
	a, b := 17, 5
	fmt.Println(a+b, a-b, a*b, a/b, a%b)
	fmt.Println(float64(a)/float64(b), -17/5, -17%5)
	fmt.Println(math.Pow(2, 10), math.Sqrt(2), math.MaxInt64)
	fmt.Println(0.1 + 0.2)
}
```
```output
22 12 85 3 2
3.4 -3 -2
1024 1.4142135623730951 9223372036854775807
0.3
```

The last line prints `0.3` because Go evaluates constant expressions exactly at compile time. With variables the usual floating-point rounding appears, as the next example shows.

## Comparison and logic

`== != < <= > >=` compare values of the **same** type. `&&` and `||` only evaluate the right side when needed, and work only on `bool`: there is no "truthy" `0` or `""` in Go, so `if count {}` does not compile; write `if count > 0 {}`.

```go run
package main

import "fmt"

func main() {
	x, y := 0.1, 0.2
	fmt.Println(x+y, x+y == 0.3)

	score := 72
	passed := score >= 70
	fmt.Println(passed, score == 72, score != 70, !passed)
	fmt.Println(score > 0 && score <= 100, score < 0 || score > 100)
	fmt.Println("apple" < "banana", "Zebra" < "apple")
}
```
```output
0.30000000000000004 false
true true true false
true false
true true
```

## No ternary operator

Go has no `cond ? a : b`. Use an `if` that assigns, which is longer but impossible to nest into something unreadable.

```go run
package main

import "fmt"

func main() {
	items := 1
	label := "items"
	if items == 1 {
		label = "item"
	}
	fmt.Println(items, label)
}
```
```output
1 item
```

## Increment and compound assignment

`x += 5`, `x *= 2`, `x %= 3` and friends update a variable. `x++` and `x--` exist, but they are **statements**, not expressions: `y := x++` does not compile, and there is no `++x`.

## Bit operators

`&` (and), `|` (or), `^` (xor), `&^` (and not), `<<` and `>>` (shifts) work on integers. They are common for flags and permissions.

```go run
package main

import "fmt"

const (
	Read  = 1 << iota // 1
	Write             // 2
	Exec              // 4
)

func main() {
	total := 10
	total += 5
	total *= 2
	total++
	fmt.Println(total)

	perm := Read | Write
	fmt.Println(perm, perm&Write != 0, perm&Exec != 0)
	perm &^= Write
	fmt.Printf("%03b\n", perm)
}
```
```output
31
3 true false
001
```

<!-- quiz -->
1. What is `7 / 2` when both are `int`?
   - [ ] 3.5
   - [x] 3
   - [ ] 4
   > Integer division drops the fraction.
2. Does `if count { … }` compile when `count` is an `int`?
   - [ ] Yes, 0 is false
   - [x] No, conditions must be `bool`
   - [ ] Only in Go 1.22+
   > Write `count > 0`.
3. How do you choose between two values in Go?
   - [ ] `cond ? a : b`
   - [x] An `if` statement that assigns
   - [ ] `a or b`
   > There is no ternary operator.
4. Which is valid Go?
   - [ ] `y := x++`
   - [x] `x++`
   - [ ] `++x`
   > `++` is a statement on its own line.
<!-- /quiz -->
