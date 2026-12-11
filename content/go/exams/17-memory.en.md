---
title: Exam: Memory, references and mutability
---

<!-- quiz -->
1. A function takes `c Counter` (a struct) and increments `c.N`. What does the caller see?
   - [ ] The new value
   - [x] No change: the function got a copy
   - [ ] A compile error
   > Pass `*Counter` to change the original.
2. Which types share their data when copied?
   - [ ] Arrays and structs
   - [x] Slices and maps
   - [ ] Ints and strings
   > They are small headers pointing at shared storage.
3. What does `s[0:2:2]` change compared to `s[0:2]`?
   - [x] The capacity is 2, so append must copy
   - [ ] The length is 4
   - [ ] Nothing
   > It prevents appends from overwriting the shared array.
<!-- /quiz -->

<!-- task -->
## Pointers to update

Define `type Item struct { Name string; Qty int }`. Write `restock(items []*Item, name string, n int) bool` that adds `n` to the item with that name through its pointer and reports whether it was found. Input: the first line is `name=qty` pairs, then `name n` lines. Print `ok` or `missing name` per line, then every item as `name qty` in input order.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type Item struct {
	Name string
	Qty  int
}

func restock(items []*Item, name string, n int) bool {
	// your code here
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var items []*Item
	for _, pair := range strings.Fields(sc.Text()) {
		name, q, _ := strings.Cut(pair, "=")
		qty, _ := strconv.Atoi(q)
		items = append(items, &Item{name, qty})
	}
	for sc.Scan() {
		name, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if restock(items, name, n) {
			fmt.Println("ok")
		} else {
			fmt.Println("missing", name)
		}
	}
	for _, it := range items {
		fmt.Println(it.Name, it.Qty)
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

type Item struct {
	Name string
	Qty  int
}

func restock(items []*Item, name string, n int) bool {
	for _, it := range items {
		if it.Name == name {
			it.Qty += n
			return true
		}
	}
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var items []*Item
	for _, pair := range strings.Fields(sc.Text()) {
		name, q, _ := strings.Cut(pair, "=")
		qty, _ := strconv.Atoi(q)
		items = append(items, &Item{name, qty})
	}
	for sc.Scan() {
		name, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if restock(items, name, n) {
			fmt.Println("ok")
		} else {
			fmt.Println("missing", name)
		}
	}
	for _, it := range items {
		fmt.Println(it.Name, it.Qty)
	}
}
```

```tests
in:
tea=5 rice=2
tea 3
out:
ok
tea 8
rice 2
---
in:
a=1
b 1
a 1
a 1
out:
missing b
ok
ok
a 3
---
in:
x=0
out:
x 0
```

<!-- explain -->
**Theory.** The slice holds pointers, so the loop variable `it` is a copy of a pointer that still points at the shared `Item`; `it.Qty += n` updates the real item. With `[]Item`, the loop variable would be a copy of the struct and the change would be lost.

**Practice.** Return as soon as the item is found. `&Item{…}` creates an item and takes its address in one step; Go keeps it alive as long as the pointer exists.
<!-- /task -->

<!-- task -->
## Safe sub-slices

The input holds numbers. Split them into `left` (first half, rounded down) and `right` (the rest) so that appending to `left` can never overwrite `right`. Append `-1` to `left` and `-2` to `right`, then print `left`, `right`, and the original numbers with `fmt.Println`.

```go starter
package main

import "fmt"

func split(nums []int) (left, right []int) {
	// your code here
	half := len(nums) / 2
	return nums[:half], nums[half:]
}

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	orig := append([]int(nil), nums...)
	left, right := split(nums)
	left = append(left, -1)
	right = append(right, -2)
	fmt.Println(left)
	fmt.Println(right)
	fmt.Println(orig)
}
```

```go solution
package main

import "fmt"

func split(nums []int) (left, right []int) {
	half := len(nums) / 2
	return nums[:half:half], nums[half:]
}

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	orig := append([]int(nil), nums...)
	left, right := split(nums)
	left = append(left, -1)
	right = append(right, -2)
	fmt.Println(left)
	fmt.Println(right)
	fmt.Println(orig)
}
```

```tests
in:
1 2 3 4
out:
[1 2 -1]
[3 4 -2]
[1 2 3 4]
---
in:
5 6 7
out:
[5 -1]
[6 7 -2]
[5 6 7]
---
in:
9
out:
[-1]
[9 -2]
[9]
```

<!-- explain -->
**Theory.** `nums[:half]` has spare capacity reaching into `right`'s elements, so `append(left, -1)` would overwrite `right[0]`. The full slice expression `nums[:half:half]` caps the capacity, forcing `append` to allocate a new array.

**Practice.** The starter shows the bug: run it and see `right` change. One extra index fixes it; `slices.Clone` would also work but always copies.
<!-- /task -->
