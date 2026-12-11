---
title: Making decisions
level: beginner
minutes: 20
summary: if with a short statement, else if, switch without fallthrough, switch true for ranges, and checking errors with if.
---

## if and else

The condition needs no parentheses but the braces are required, and `else` must sit on the same line as the closing brace. The condition must be a `bool`.

```go run
package main

import "fmt"

func grade(score int) string {
	if score >= 85 {
		return "A"
	} else if score >= 70 {
		return "B"
	} else if score >= 55 {
		return "C"
	}
	return "D"
}

func main() {
	for _, s := range []int{92, 70, 54} {
		fmt.Println(s, grade(s))
	}
}
```
```output
92 A
70 B
54 D
```

## if with a short statement

`if v := compute(); v > 10 { … }` runs a statement first; `v` exists only inside the `if` and its `else` branches. This is how Go code checks errors: call, then test the error, in one line, without the variable leaking into the rest of the function.

```go run
package main

import (
	"fmt"
	"strconv"
)

func main() {
	for _, text := range []string{"17", "4x", "250"} {
		if n, err := strconv.Atoi(text); err != nil {
			fmt.Println(text, "is not a number")
		} else if n > 100 {
			fmt.Println(n, "is too big")
		} else {
			fmt.Println(n, "is fine")
		}
	}
}
```
```output
17 is fine
4x is not a number
250 is too big
```

## switch

`switch` compares a value against cases from top to bottom. Unlike C or Java, each case **stops by itself**: there is no `break` to forget. A case can list several values, and `fallthrough` continues into the next case on purpose (rarely needed).

```go run
package main

import "fmt"

func kind(day string) string {
	switch day {
	case "Saturday", "Sunday":
		return "weekend"
	case "Friday":
		return "almost weekend"
	default:
		return "weekday"
	}
}

func main() {
	for _, d := range []string{"Monday", "Friday", "Sunday"} {
		fmt.Println(d, kind(d))
	}
}
```
```output
Monday weekday
Friday almost weekend
Sunday weekend
```

## switch without a value

`switch { case cond: … }` checks each condition in turn; it reads better than a long `if`/`else if` chain for ranges. Like `if`, a `switch` can start with a short statement.

```go run
package main

import "fmt"

func bmiClass(weight, height float64) string {
	switch bmi := weight / (height * height); {
	case bmi < 18.5:
		return fmt.Sprintf("%.1f underweight", bmi)
	case bmi < 25:
		return fmt.Sprintf("%.1f normal", bmi)
	case bmi < 30:
		return fmt.Sprintf("%.1f overweight", bmi)
	default:
		return fmt.Sprintf("%.1f obese", bmi)
	}
}

func main() {
	fmt.Println(bmiClass(50, 1.70))
	fmt.Println(bmiClass(65, 1.70))
	fmt.Println(bmiClass(95, 1.70))
}
```
```output
17.3 underweight
22.5 normal
32.9 obese
```

## Guard clauses

Go style prefers handling the special case first and returning early, so the normal path stays unindented at the left. You will see `if err != nil { return … }` everywhere.

```go run
package main

import (
	"errors"
	"fmt"
)

func withdraw(balance, amount int) (int, error) {
	if amount <= 0 {
		return balance, errors.New("amount must be positive")
	}
	if amount > balance {
		return balance, fmt.Errorf("only %d available", balance)
	}
	return balance - amount, nil
}

func main() {
	for _, amt := range []int{30, -5, 500} {
		left, err := withdraw(100, amt)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Println("left:", left)
	}
}
```
```output
left: 70
error: amount must be positive
error: only 100 available
```

<!-- quiz -->
1. Where does `v` exist in `if v := f(); v > 0 { … } else { … }`?
   - [ ] In the whole function
   - [x] Only in the if and else blocks
   - [ ] Only in the if block
   > The short statement’s variables are scoped to the if/else chain.
2. Do Go `switch` cases fall through to the next case?
   - [ ] Yes, unless you write break
   - [x] No, only with `fallthrough`
   - [ ] Only for strings
   > Each case ends by itself.
3. How do you match two values in one case?
   - [ ] `case "a" || "b":`
   - [x] `case "a", "b":`
   - [ ] Two cases with no body
   > List the values separated by commas.
4. What is idiomatic after a call that returns an error?
   - [x] `if err != nil { return … }`
   - [ ] Ignore it
   - [ ] `try { … }`
   > Handle the failure first, then continue on the normal path.
<!-- /quiz -->
