---
title: Lists, arrays and tuples
level: intermediate
minutes: 25
summary: Fixed-size arrays, slices with len, cap and append, slicing and shared backing arrays, copy, the slices package, and two-dimensional slices.
---

## Arrays and slices

An **array** has a fixed length that is part of its type: `[3]int` and `[4]int` are different types, and assigning an array copies all of it. Arrays are rarely used directly. A **slice** (`[]int`) is a flexible view of an underlying array: it has a length (`len`), a capacity (`cap`, room before it must grow) and grows with `append`.

<!-- diagram: list-index -->

```go run
package main

import "fmt"

func main() {
	week := [7]string{"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}
	copyOfWeek := week // arrays are copied
	copyOfWeek[0] = "Monday"
	fmt.Println(week[0], copyOfWeek[0], len(week))

	var scores []int // nil slice, ready to append
	scores = append(scores, 78, 92)
	scores = append(scores, 85)
	fmt.Println(scores, len(scores), cap(scores), scores[len(scores)-1])

	names := make([]string, 0, 10) // length 0, room for 10
	names = append(names, "Ana")
	fmt.Println(names, len(names), cap(names))
}
```
```output
Mon Monday 7
[78 92 85] 3 4 85
[Ana] 1 10
```

Always assign the result of `append` back (`s = append(s, x)`): when the capacity runs out, `append` allocates a bigger array and returns a slice of it.

## Slicing shares memory

`s[a:b]` makes a new slice of elements `a` up to (not including) `b`, **sharing** the same underlying array. Changing an element through one slice is visible through the other. Use `copy` or `slices.Clone` when you need independent data.

```go run
package main

import (
	"fmt"
	"slices"
)

func main() {
	nums := []int{10, 20, 30, 40, 50}
	middle := nums[1:4]
	middle[0] = 99
	fmt.Println(nums, middle, len(middle), cap(middle))

	independent := slices.Clone(nums[:2])
	independent[0] = -1
	fmt.Println(nums[:2], independent)

	dst := make([]int, 3)
	n := copy(dst, nums)
	fmt.Println(dst, n)
}
```
```output
[10 99 30 40 50] [99 30 40] 3 4
[10 99] [-1 99]
[10 99 30] 3
```

## The slices package

`slices` provides the everyday operations: `Contains`, `Index`, `Sort`, `SortFunc`, `Reverse`, `Max`, `Min`, `Insert`, `Delete`, `Equal` and more. They work on slices of any element type (they are generic, lesson 12). Removing an element is `slices.Delete(s, i, i+1)`.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Product struct {
	Name  string
	Price int
}

func main() {
	nums := []int{10, 9, 1, 25}
	slices.Sort(nums)
	fmt.Println(nums, slices.Contains(nums, 9), slices.Index(nums, 25), slices.Max(nums))

	queue := []string{"Ana", "Budi", "Cici", "Dedi"}
	queue = slices.Delete(queue, 1, 2)
	queue = slices.Insert(queue, 0, "Eka")
	fmt.Println(queue)

	products := []Product{{"tea", 5000}, {"cake", 18000}, {"rice", 12000}}
	slices.SortFunc(products, func(a, b Product) int { return cmp.Compare(a.Price, b.Price) })
	fmt.Println(products)
}
```
```output
[1 9 10 25] true 3 25
[Eka Ana Cici Dedi]
[{tea 5000} {rice 12000} {cake 18000}]
```

`cmp.Compare(a, b)` returns -1, 0 or 1, exactly what `SortFunc` expects. To sort descending, swap the arguments.

## Tuples?

Go has no tuple type. Functions return several values directly, and for grouping values you define a small `struct` (lesson 11). Arrays of fixed length, such as `[2]int`, work as simple pairs.

## Two dimensions

A grid is a slice of slices, `[][]int`. Each row is created separately.

```go run
package main

import "fmt"

func main() {
	rows, cols := 3, 4
	grid := make([][]int, rows)
	for r := range grid {
		grid[r] = make([]int, cols)
		for c := range grid[r] {
			grid[r][c] = r*cols + c
		}
	}
	for _, row := range grid {
		for _, v := range row {
			fmt.Printf("%3d", v)
		}
		fmt.Println()
	}
	point := [2]int{3, 4}
	fmt.Println(point[0]*point[0] + point[1]*point[1])
}
```
```output
  0  1  2  3
  4  5  6  7
  8  9 10 11
25
```

<!-- quiz -->
1. What is the difference between `[3]int` and `[]int`?
   - [ ] None
   - [x] The first is an array of fixed length, the second a slice that can grow
   - [ ] The first is a pointer
   > Slices are views of arrays.
2. Why write `s = append(s, x)`?
   - [ ] Style only
   - [x] append may return a slice of a new, bigger array
   - [ ] append returns an error
   > Ignoring the result can lose the new element.
3. After `m := nums[1:3]; m[0] = 99`, what happened to `nums`?
   - [ ] Nothing
   - [x] `nums[1]` is now 99
   - [ ] `nums[0]` is now 99
   > Slices share their underlying array.
4. How do you sort a slice of structs by a field?
   - [ ] `slices.Sort(s)`
   - [x] `slices.SortFunc(s, func(a, b T) int { … })`
   - [ ] `sort(s.Field)`
   > The function returns negative, zero or positive.
<!-- /quiz -->
