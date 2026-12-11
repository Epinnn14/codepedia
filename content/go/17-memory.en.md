---
title: Memory, references and mutability
level: advanced
minutes: 25
summary: Values and pointers, & and *, when Go copies, slices and maps as references to shared data, the append aliasing trap, and the garbage collector.
---

## Values and pointers

Every assignment and function call in Go copies the value: numbers, strings, structs and arrays alike. A **pointer** holds the address of a value instead. `&x` takes the address of `x`, giving a `*T`; `*p` reads or writes the value it points to. Through a pointer, a function can change the caller's variable.

<!-- diagram: names-objects -->

```go run
package main

import "fmt"

type Counter struct{ N int }

func incValue(c Counter)    { c.N++ }
func incPointer(c *Counter) { c.N++ }

func main() {
	x := 5
	p := &x
	*p = 10
	fmt.Println(x, *p, p != nil)

	c := Counter{}
	incValue(c)
	fmt.Println(c.N)
	incPointer(&c)
	fmt.Println(c.N)

	var missing *Counter
	fmt.Println(missing == nil)
}
```
```output
10 10 true
0
1
true
```

The zero value of a pointer is `nil`; reading through a `nil` pointer panics. There is no pointer arithmetic, and it is safe to return a pointer to a local variable: the compiler moves it to the heap when it outlives the function (this is called **escape analysis**).

## Types that share data

Some types are small headers that point to shared data, so copying them does **not** copy the data:

- a **slice** points to an underlying array,
- a **map** points to its hash table,
- a **channel**, a **function** and an **interface** value refer to something else too.

Passing a slice to a function lets it change the elements (but not the caller's length). Passing a map lets it add and delete keys.

<!-- diagram: shallow-copy -->

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

func double(xs []int) {
	for i := range xs {
		xs[i] *= 2
	}
	xs = append(xs, 999) // only the local slice grows
}

func addTag(tags map[string]bool) { tags["new"] = true }

func main() {
	nums := []int{1, 2, 3}
	double(nums)
	fmt.Println(nums)

	tags := map[string]bool{"go": true}
	addTag(tags)
	fmt.Println(tags)

	safe := slices.Clone(nums)
	safe[0] = -1
	tagsCopy := maps.Clone(tags)
	delete(tagsCopy, "go")
	fmt.Println(nums, safe, tags, tagsCopy)
}
```
```output
[2 4 6]
map[go:true new:true]
[2 4 6] [-1 4 6] map[go:true new:true] map[new:true]
```

## The append trap

Two slices taken from the same array can step on each other: if the first has spare capacity, `append` writes into the shared array instead of allocating. Use the **full slice expression** `s[low:high:max]` to limit capacity, or clone, when handing out sub-slices that might be appended to.

```go run
package main

import "fmt"

func main() {
	base := make([]int, 3, 10)
	a := base[:2]
	b := base[:2]
	a = append(a, 100)
	b = append(b, 200) // overwrites a's 100
	fmt.Println(a, b, base)

	c := base[:2:2] // capacity 2: append must copy
	c = append(c, 300)
	fmt.Println(c, base)
}
```
```output
[0 0 200] [0 0 200] [0 0 200]
[0 0 300] [0 0 200]
```

## Garbage collection

Go frees memory automatically: the garbage collector runs alongside your program and reclaims values nothing refers to. You still influence memory use: preallocate with `make([]T, 0, n)` when you know the size, avoid keeping a huge slice alive through a tiny sub-slice (clone the part you need), and stop goroutines you no longer need, because a blocked goroutine keeps its memory.

```go run
package main

import "fmt"

func firstWords(text []string, n int) []string {
	out := make([]string, 0, n) // one allocation
	for _, w := range text[:n] {
		out = append(out, w)
	}
	return out // does not keep text's array alive
}

func main() {
	words := make([]string, 0, 1000)
	for i := range 1000 {
		words = append(words, fmt.Sprint("w", i))
	}
	top := firstWords(words, 3)
	fmt.Println(top, len(top), cap(top))
}
```
```output
[w0 w1 w2] 3 3
```

<!-- quiz -->
1. What does `&x` give you?
   - [ ] A copy of x
   - [x] A pointer to x
   - [ ] The type of x
   > `*p` then reads or writes x.
2. A function receives a slice and sets `xs[0] = 9`. Does the caller see it?
   - [x] Yes, the elements are shared
   - [ ] No, slices are copied deeply
   - [ ] Only for maps
   > The slice header is copied; the array is shared.
3. What limits a sub-slice’s capacity so append must copy?
   - [x] `s[a:b:c]`
   - [ ] `s.Freeze()`
   - [ ] `copy(s)`
   > The third index sets the capacity.
4. Is it safe to return `&local` from a function?
   - [ ] No, it dangles
   - [x] Yes, the compiler moves it to the heap
   - [ ] Only for ints
   > Escape analysis handles it.
<!-- /quiz -->
