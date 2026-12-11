---
title: Exam: Making decisions
---

<!-- quiz -->
1. Do Go switch cases need `break`?
   - [ ] Yes
   - [x] No, each case ends by itself
   - [ ] Only the last one
   > Use `fallthrough` to continue on purpose.
2. What is `switch { case x < 0: … }`?
   - [ ] A syntax error
   - [x] A switch on `true`: the first true case runs
   - [ ] A loop
   > Good for ranges.
3. Where is `err` visible in `if n, err := f(); err != nil { … }`?
   - [x] Only in the if/else chain
   - [ ] In the whole function
   - [ ] Nowhere
   > Short statements limit scope.
<!-- /quiz -->

<!-- task -->
## Ticket price

Each line is `age day` with day `weekday` or `weekend`. Under 3 is free (`0`), 3 to 12 costs 20000, 60 and over 25000, otherwise 40000; weekends add 10000 to any non-free ticket. Print the price, or `invalid` if the age is negative or over 130 or the day is unknown.

```go starter
package main

import "fmt"

func price(age int, day string) (int, bool) {
	// your code here
	return 0, false
}

func main() {
	for {
		var age int
		var day string
		if _, err := fmt.Scan(&age, &day); err != nil {
			break
		}
		if p, ok := price(age, day); ok {
			fmt.Println(p)
		} else {
			fmt.Println("invalid")
		}
	}
}
```

```go solution
package main

import "fmt"

func price(age int, day string) (int, bool) {
	if age < 0 || age > 130 || (day != "weekday" && day != "weekend") {
		return 0, false
	}
	var base int
	switch {
	case age < 3:
		return 0, true
	case age <= 12:
		base = 20000
	case age >= 60:
		base = 25000
	default:
		base = 40000
	}
	if day == "weekend" {
		base += 10000
	}
	return base, true
}

func main() {
	for {
		var age int
		var day string
		if _, err := fmt.Scan(&age, &day); err != nil {
			break
		}
		if p, ok := price(age, day); ok {
			fmt.Println(p)
		} else {
			fmt.Println("invalid")
		}
	}
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
131 weekend
out:
invalid
invalid
invalid
```

<!-- explain -->
**Theory.** A `switch` with no value checks its cases top to bottom and runs the first true one, which makes range checks read like a table. Returning `(int, bool)` is the "comma-ok" way to signal an invalid input.

**Practice.** Validate first and return early, then pick the base price, then apply the weekend surcharge in one place. Free tickets return before the surcharge.
<!-- /task -->

<!-- task -->
## Grade report

Each line is `name score`. Print `name: grade` with A for 85 and up, B for 70 and up, C for 55 and up, D below. If the score is not a whole number from 0 to 100, print `name: invalid score`. Use `strconv.Atoi` and a `switch`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func grade(scoreText string) string {
	// your code here
	return "invalid score"
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		name, score, _ := strings.Cut(sc.Text(), " ")
		fmt.Printf("%s: %s\n", name, grade(score))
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

func grade(scoreText string) string {
	n, err := strconv.Atoi(scoreText)
	switch {
	case err != nil || n < 0 || n > 100:
		return "invalid score"
	case n >= 85:
		return "A"
	case n >= 70:
		return "B"
	case n >= 55:
		return "C"
	default:
		return "D"
	}
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		name, score, _ := strings.Cut(sc.Text(), " ")
		fmt.Printf("%s: %s\n", name, grade(score))
	}
}
```

```tests
in:
Ana 92
out:
Ana: A
---
in:
Budi 70
Cici 54
Dedi 55
out:
Budi: B
Cici: D
Dedi: C
---
in:
Eka 101
Fajar x
out:
Eka: invalid score
Fajar: invalid score
```

<!-- explain -->
**Theory.** Cases are checked in order, so put the error case first; later cases can then assume `n` is valid. Boundaries use `>=`, which makes 85, 70 and 55 belong to the higher grade.

**Practice.** `strings.Cut` splits the line at the first space. Combining the parse error and the range check in one case keeps all invalid input on one path.
<!-- /task -->
