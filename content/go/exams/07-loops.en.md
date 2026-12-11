---
title: Exam: Loops
---

<!-- quiz -->
1. Which is Go’s infinite loop?
   - [ ] `while true {}`
   - [x] `for {}`
   - [ ] `loop {}`
   > Leave it with break or return.
2. What does `break outer` do inside a nested loop?
   - [x] Leaves the loop labelled `outer`
   - [ ] Leaves the program
   - [ ] Nothing
   > Labels name loops for break and continue.
3. Why sort map keys before printing in a loop?
   - [ ] Maps are slow
   - [x] Range order over a map is unspecified
   - [ ] fmt requires it
   > Sorting makes output stable.
<!-- /quiz -->

<!-- task -->
## FizzBuzz range

The input holds `from to`. For each number from `from` up to `to` (inclusive), print `FizzBuzz` if divisible by 15, `Fizz` by 3, `Buzz` by 5, otherwise the number. Print nothing if `from > to`.

```go starter
package main

import "fmt"

func main() {
	var from, to int
	fmt.Scan(&from, &to)
	// your code here
	fmt.Println(from, to)
}
```

```go solution
package main

import "fmt"

func main() {
	var from, to int
	fmt.Scan(&from, &to)
	for n := from; n <= to; n++ {
		switch {
		case n%15 == 0:
			fmt.Println("FizzBuzz")
		case n%3 == 0:
			fmt.Println("Fizz")
		case n%5 == 0:
			fmt.Println("Buzz")
		default:
			fmt.Println(n)
		}
	}
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Theory.** A three-part `for` whose condition is false at the start never runs its body, which handles `from > to` for free. A value-less `switch` checks the cases in order.

**Practice.** Test 15 before 3 and 5. The starter prints the two numbers only so it compiles; replace that line with the loop.
<!-- /task -->

<!-- task -->
## First repeated word

Read words (case-insensitive) from all lines. Print the first word that appears a second time, in lower case, with the 1-based position of that second appearance: `<word> at <pos>`. If no word repeats, print `no repeats`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	seen := map[string]bool{}
	answer := "no repeats"
	// your code here
	_ = seen
	_ = sc
	fmt.Println(answer)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	seen := map[string]bool{}
	answer := "no repeats"
	for pos := 1; sc.Scan(); pos++ {
		w := strings.ToLower(sc.Text())
		if seen[w] {
			answer = fmt.Sprintf("%s at %d", w, pos)
			break
		}
		seen[w] = true
	}
	fmt.Println(answer)
}
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Theory.** `sc.Split(bufio.ScanWords)` makes the scanner return one word at a time across lines. A `map[string]bool` answers "seen before?" and its zero value `false` covers new words.

**Practice.** A `for` can combine a counter with the `Scan()` condition. `break` stops at the first repeat, so the rest of the input is never read.
<!-- /task -->
