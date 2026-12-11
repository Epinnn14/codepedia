---
title: Interfaces and generics
level: intermediate
minutes: 30
summary: Implicit interfaces, small interfaces from the standard library, any, type assertions and type switches, generic functions and types, and constraints.
---

## Implicit interfaces

An interface lists method signatures. A type **satisfies** an interface simply by having those methods; there is no `implements` keyword. This lets you define an interface where it is used, even for types written by someone else, long after they were written.

```go run
package main

import (
	"fmt"
	"math"
)

type Shape interface {
	Area() float64
	Perimeter() float64
}

type Rect struct{ W, H float64 }
type Circle struct{ R float64 }

func (r Rect) Area() float64        { return r.W * r.H }
func (r Rect) Perimeter() float64   { return 2 * (r.W + r.H) }
func (c Circle) Area() float64      { return math.Pi * c.R * c.R }
func (c Circle) Perimeter() float64 { return 2 * math.Pi * c.R }

func describe(s Shape) string {
	return fmt.Sprintf("%T area %.2f perimeter %.2f", s, s.Area(), s.Perimeter())
}

func main() {
	shapes := []Shape{Rect{2, 3}, Circle{1}}
	total := 0.0
	for _, s := range shapes {
		fmt.Println(describe(s))
		total += s.Area()
	}
	fmt.Printf("total %.2f\n", total)
}
```
```output
main.Rect area 6.00 perimeter 10.00
main.Circle area 3.14 perimeter 6.28
total 9.14
```

## Small interfaces

The standard library is built on tiny interfaces: `fmt.Stringer` (`String() string`), `error` (`Error() string`), `io.Reader` (`Read([]byte) (int, error)`) and `io.Writer`. Anything that reads bytes, a file, a network connection or a string, is an `io.Reader`, so one function can process all of them. The Go proverb: *the bigger the interface, the weaker the abstraction*.

```go run stdin="one\ntwo\n"
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"strings"
)

func countLines(r io.Reader) int {
	sc := bufio.NewScanner(r)
	n := 0
	for sc.Scan() {
		n++
	}
	return n
}

func main() {
	fmt.Println(countLines(strings.NewReader("a\nb\nc\n")))
	fmt.Println(countLines(os.Stdin))
	fmt.Fprintln(os.Stdout, "Fprintln works with any io.Writer")
}
```
```output
3
2
Fprintln works with any io.Writer
```

## any, type assertions and type switches

`any` (the empty interface `interface{}`) holds a value of any type. To get the concrete value back, use a **type assertion** `v, ok := x.(string)` or a **type switch**, which checks several types in turn.

```go run
package main

import "fmt"

func describe(v any) string {
	switch x := v.(type) {
	case nil:
		return "nothing"
	case int:
		return fmt.Sprintf("int %d, doubled %d", x, x*2)
	case string:
		return fmt.Sprintf("string %q of length %d", x, len(x))
	case fmt.Stringer:
		return "a Stringer: " + x.String()
	default:
		return fmt.Sprintf("something else: %T", x)
	}
}

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func main() {
	for _, v := range []any{42, "hai", Money(500), 3.5, nil} {
		fmt.Println(describe(v))
	}
	var x any = "text"
	n, ok := x.(int)
	fmt.Println(n, ok)
}
```
```output
int 42, doubled 84
string "hai" of length 3
a Stringer: Rp500
something else: float64
nothing
0 false
```

The two-value assertion never panics; `x.(int)` without `ok` would panic when `x` is not an `int`.

## Generics

Since Go 1.18 functions and types can take **type parameters** in square brackets. A **constraint** says what the type must support: `any` for anything, `comparable` for types usable with `==`, `cmp.Ordered` for types with `<`. A constraint can also be a union such as `~int | ~float64`.

```go run
package main

import (
	"cmp"
	"fmt"
)

func Max[T cmp.Ordered](values ...T) T {
	best := values[0]
	for _, v := range values[1:] {
		if v > best {
			best = v
		}
	}
	return best
}

type Number interface {
	~int | ~int64 | ~float64
}

func Sum[T Number](values []T) T {
	var total T
	for _, v := range values {
		total += v
	}
	return total
}

func Index[T comparable](values []T, target T) int {
	for i, v := range values {
		if v == target {
			return i
		}
	}
	return -1
}

func main() {
	fmt.Println(Max(3, 9, 4), Max("kiwi", "apple"), Max(2.5, 1.5))
	fmt.Println(Sum([]int{1, 2, 3}), Sum([]float64{0.5, 0.25}))
	fmt.Println(Index([]string{"a", "b"}, "b"), Index([]int{1}, 7))
}
```
```output
9 kiwi 2.5
6 0.75
1 -1
```

## Generic types

Types take type parameters too. `Stack[T]` below works for any element type, and the compiler checks that you only push `T` values.

```go run
package main

import "fmt"

type Stack[T any] struct {
	items []T
}

func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

func (s *Stack[T]) Pop() (T, bool) {
	var zero T
	if len(s.items) == 0 {
		return zero, false
	}
	v := s.items[len(s.items)-1]
	s.items = s.items[:len(s.items)-1]
	return v, true
}

type Pair[K comparable, V any] struct {
	Key K
	Val V
}

func main() {
	var s Stack[string]
	s.Push("a")
	s.Push("b")
	v, ok := s.Pop()
	fmt.Println(v, ok, len(s.items))
	p := Pair[string, int]{"age", 30}
	fmt.Printf("%+v\n", p)
}
```
```output
b true 1
{Key:age Val:30}
```

`var zero T` gives the zero value of whatever `T` is, the idiomatic way to return "nothing" from a generic function, together with an `ok` flag.

<!-- quiz -->
1. How does a type declare that it implements an interface?
   - [ ] With `implements`
   - [x] It does not; having the methods is enough
   - [ ] With a comment
   > Interfaces are satisfied implicitly.
2. What does `v, ok := x.(string)` do when `x` holds an int?
   - [ ] Panics
   - [x] Sets `ok` to false and `v` to ""
   - [ ] Converts the int
   > The two-value form never panics.
3. Which constraint allows `<` on a type parameter?
   - [ ] `any`
   - [ ] `comparable`
   - [x] `cmp.Ordered`
   > `comparable` only allows `==` and `!=`.
4. Why is `io.Reader` so widely useful?
   - [ ] It is fast
   - [x] Its single method lets files, networks and strings be handled by the same code
   - [ ] It is generic
   > Small interfaces are easy to satisfy.
<!-- /quiz -->
