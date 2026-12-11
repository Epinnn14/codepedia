---
title: Exam: Input and output
---

<!-- quiz -->
1. Which verb left-aligns a string in 10 characters?
   - [ ] `%10s`
   - [x] `%-10s`
   - [ ] `%s10`
   > A minus sign means left-aligned.
2. What does `sc.Text()` return for an empty input line?
   - [x] `""`
   - [ ] `nil`
   - [ ] It skips the line
   > Scan returns true; the line is just empty.
3. Where does `fmt.Fprintln(os.Stderr, …)` write?
   - [ ] Standard output
   - [x] Standard error
   - [ ] A file named Stderr
   > Use it for diagnostics.
<!-- /quiz -->

<!-- task -->
## Receipt

Each line is `item price qty`. Print one line per item: the name left-aligned in 10 characters, then `qty x price` left-aligned in 10, then the line total right-aligned in 10. End with 30 `-` and `TOTAL` left-aligned in 20 followed by the grand total right-aligned in 10.

```go starter
package main

import "fmt"

func main() {
	total := 0
	for {
		var name string
		var price, qty int
		if _, err := fmt.Scan(&name, &price, &qty); err != nil {
			break
		}
		// your code here
	}
	fmt.Println(total)
}
```

```go solution
package main

import (
	"fmt"
	"strings"
)

func main() {
	total := 0
	for {
		var name string
		var price, qty int
		if _, err := fmt.Scan(&name, &price, &qty); err != nil {
			break
		}
		sum := price * qty
		total += sum
		fmt.Printf("%-10s%-10s%10d\n", name, fmt.Sprintf("%d x %d", qty, price), sum)
	}
	fmt.Println(strings.Repeat("-", 30))
	fmt.Printf("%-20s%10d\n", "TOTAL", total)
}
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Theory.** Width and alignment live in the verb: `%-10s` pads on the right, `%10d` on the left. `fmt.Sprintf` builds the middle column as one string so it can be padded as a unit.

**Practice.** `fmt.Scan` reads three values per item and returns an error at the end of input, which ends the loop. Keep the running `total` outside the loop.
<!-- /task -->

<!-- task -->
## Statistics

Read whole numbers separated by spaces or newlines. Print `count <n>`, `min <a>`, `max <b>` and `mean <m>` with the mean to 2 decimals. If there are no numbers print only `no data`.

```go starter
package main

import "fmt"

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	// your code here
	fmt.Println(len(nums))
}
```

```go solution
package main

import (
	"fmt"
	"slices"
)

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	if len(nums) == 0 {
		fmt.Println("no data")
		return
	}
	sum := 0
	for _, n := range nums {
		sum += n
	}
	fmt.Println("count", len(nums))
	fmt.Println("min", slices.Min(nums))
	fmt.Println("max", slices.Max(nums))
	fmt.Printf("mean %.2f\n", float64(sum)/float64(len(nums)))
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Theory.** `fmt.Scan` treats spaces and newlines alike, so it reads numbers regardless of how they are laid out. `slices.Min` and `slices.Max` panic on an empty slice, so check the length first.

**Practice.** Return early for the empty case. Convert both operands to `float64` before dividing, or the mean loses its fraction.
<!-- /task -->
