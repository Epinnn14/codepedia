---
title: Exam: Operators and expressions
---

<!-- quiz -->
1. What is `-7 / 2` for ints?
   - [ ] -4
   - [x] -3
   - [ ] -3.5
   > Integer division truncates toward zero.
2. Is `x := y++` valid Go?
   - [ ] Yes
   - [x] No, `++` is a statement
   - [ ] Only for floats
   > Write `y++` on its own line.
3. What does `perm & Write != 0` check?
   - [x] Whether the Write bit is set
   - [ ] Whether perm equals Write
   - [ ] Nothing useful
   > `&` keeps only the bits set in both.
<!-- /quiz -->

<!-- task -->
## Change in coins

Read an amount of rupiah. Using as many 1000 coins as possible, then 500, then 100, print one line per coin type used as `<coin> x <count>`, largest first, then `rest <r>` (always printed).

```go starter
package main

import "fmt"

func main() {
	var amount int
	fmt.Scan(&amount)
	coins := []int{1000, 500, 100}
	// your code here
	_ = coins
	fmt.Println("rest", amount)
}
```

```go solution
package main

import "fmt"

func main() {
	var amount int
	fmt.Scan(&amount)
	coins := []int{1000, 500, 100}
	for _, c := range coins {
		if n := amount / c; n > 0 {
			fmt.Printf("%d x %d\n", c, n)
		}
		amount %= c
	}
	fmt.Println("rest", amount)
}
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Theory.** With integers, `/` is whole-number division and `%` the remainder: exactly the two numbers a change machine needs. `%=` updates the amount in place.

**Practice.** The `if n := …; n > 0` form keeps `n` local to the check. The starter's `_ = coins` only exists so it compiles; remove it once you use `coins`.
<!-- /task -->

<!-- task -->
## Permissions

Define flags `Read = 1`, `Write = 2`, `Exec = 4` with `iota`. Each input line is a permission number (0 to 7) followed by an action (`add` or `remove`) and a flag name (`read`, `write`, `exec`). Apply the action and print the result as `rwx` letters with `-` for missing flags, for example `r-x`.

```go starter
package main

import "fmt"

func apply(perm int, action, flag string) int {
	// your code here
	return perm
}

func show(perm int) string {
	return fmt.Sprint(perm)
}

func main() {
	for {
		var perm int
		var action, flag string
		if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
			break
		}
		fmt.Println(show(apply(perm, action, flag)))
	}
}
```

```go solution
package main

import "fmt"

const (
	Read = 1 << iota
	Write
	Exec
)

var flags = map[string]int{"read": Read, "write": Write, "exec": Exec}

func apply(perm int, action, flag string) int {
	if action == "add" {
		return perm | flags[flag]
	}
	return perm &^ flags[flag]
}

func show(perm int) string {
	out := []byte("---")
	if perm&Read != 0 {
		out[0] = 'r'
	}
	if perm&Write != 0 {
		out[1] = 'w'
	}
	if perm&Exec != 0 {
		out[2] = 'x'
	}
	return string(out)
}

func main() {
	for {
		var perm int
		var action, flag string
		if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
			break
		}
		fmt.Println(show(apply(perm, action, flag)))
	}
}
```

```tests
in:
5 add write
out:
rwx
---
in:
7 remove exec
0 add read
out:
rw-
r--
---
in:
4 remove write
2 add write
out:
--x
-w-
```

<!-- explain -->
**Theory.** Each permission is one bit: `|` sets a bit, `&^` (and not) clears it, and `perm&Flag != 0` tests it. `1 << iota` gives the powers of two 1, 2, 4.

**Practice.** A map from names to flags keeps `apply` short. Build the text in a byte slice that starts as `---` and fill in letters; removing a flag that is not set changes nothing.
<!-- /task -->
