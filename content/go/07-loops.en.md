---
title: Loops
level: beginner
minutes: 20
summary: Go’s single for statement in its three forms, range over slices, strings, maps and integers, break, continue and labels.
---

## One loop keyword

Go has only `for`, in three shapes:

- `for i := 0; i < n; i++ { … }` counts,
- `for condition { … }` is a while loop,
- `for { … }` loops until `break` or `return`.

```go run
package main

import "fmt"

func main() {
	for i := 1; i <= 3; i++ {
		fmt.Printf("%d x 7 = %d\n", i, i*7)
	}

	n, steps := 27, 0
	for n != 1 {
		if n%2 == 0 {
			n /= 2
		} else {
			n = 3*n + 1
		}
		steps++
	}
	fmt.Println("Collatz steps for 27:", steps)

	tries := 0
	for {
		tries++
		if tries*tries > 50 {
			break
		}
	}
	fmt.Println("first square over 50:", tries*tries)
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
Collatz steps for 27: 111
first square over 50: 64
```

## range

`for i, v := range collection` visits each element with its index (or key). Use `_` for the part you do not need. Ranging over an integer counts from 0: `for i := range 5` gives 0 to 4.

```go run
package main

import "fmt"

func main() {
	fruits := []string{"mango", "salak", "durian"}
	for i, f := range fruits {
		fmt.Println(i+1, f)
	}
	total := 0
	for _, n := range []int{4, 8, 15} {
		total += n
	}
	fmt.Println("total", total)
	for i := range 3 {
		fmt.Print(i, " ")
	}
	fmt.Println()
	for _, r := range "Hai!" {
		fmt.Printf("%c.", r)
	}
	fmt.Println()
}
```
```output
1 mango
2 salak
3 durian
total 27
0 1 2 
H.a.i.!.
```

The value in `for _, v := range s` is a **copy** of the element; assigning to `v` does not change the slice. Write `s[i] = …` with the index to modify it.

## Maps have no order

Ranging over a map visits the keys in an **unspecified, deliberately varying** order, so that no program depends on it. When the order matters, collect the keys, sort them, and loop over the sorted keys.

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

func main() {
	stock := map[string]int{"rice": 25, "salt": 4, "coffee": 7}
	for _, item := range slices.Sorted(maps.Keys(stock)) {
		fmt.Printf("%-7s %d\n", item, stock[item])
	}

	scores := []int{70, 80}
	for _, s := range scores {
		s += 10 // changes the copy only
	}
	for i := range scores {
		scores[i] += 10
	}
	fmt.Println(scores)
}
```
```output
coffee  7
rice    25
salt    4
[80 90]
```

The first loop over `scores` changes nothing, and the compiler accepts it because `s` is used; tools such as `go vet` and editors warn about this kind of mistake.

## break, continue and labels

`break` leaves the innermost loop, `continue` skips to the next round. A label before an outer loop lets `break label` or `continue label` act on it from inside a nested loop.

```go run
package main

import "fmt"

func main() {
	grid := [][]int{{3, 8, 1}, {9, -2, 7}, {4, 6, 5}}
	row, col := -1, -1
search:
	for r, cells := range grid {
		for c, v := range cells {
			if v < 0 {
				row, col = r, c
				break search
			}
		}
	}
	fmt.Println("first negative at", row, col)

	for i := 1; i <= 10; i++ {
		if i%3 != 0 {
			continue
		}
		fmt.Print(i, " ")
	}
	fmt.Println()
}
```
```output
first negative at 1 1
3 6 9 
```

<!-- quiz -->
1. How do you write a while loop in Go?
   - [ ] `while cond { }`
   - [x] `for cond { }`
   - [ ] `loop cond { }`
   > `for` with only a condition.
2. What does `for i := range 4` produce?
   - [ ] 1, 2, 3, 4
   - [x] 0, 1, 2, 3
   - [ ] A compile error
   > Ranging over an int counts from 0.
3. In what order does `range` visit a map?
   - [ ] Insertion order
   - [ ] Sorted by key
   - [x] Unspecified and varying
   > Sort the keys when order matters.
4. Does `for _, v := range s { v *= 2 }` change `s`?
   - [ ] Yes
   - [x] No, `v` is a copy
   - [ ] Only for ints
   > Use the index: `s[i] *= 2`.
<!-- /quiz -->
