---
title: Exam: Interfaces and generics
---

<!-- quiz -->
1. What does a type need to satisfy `fmt.Stringer`?
   - [ ] `implements fmt.Stringer`
   - [x] A method `String() string`
   - [ ] A `Name` field
   > Interfaces are satisfied implicitly.
2. Which constraint allows `==` on type parameter T?
   - [ ] `any`
   - [x] `comparable`
   - [ ] `fmt.Stringer`
   > `cmp.Ordered` also allows `<`.
3. What does `x.(int)` do when x holds a string?
   - [ ] Returns 0
   - [x] Panics
   - [ ] Converts it
   > Use `v, ok := x.(int)` to avoid the panic.
<!-- /quiz -->

<!-- task -->
## Generic stack

Implement `type Stack[T any] struct` with `Push(T)`, `Pop() (T, bool)`, `Peek() (T, bool)` and `Len() int`. Commands: `push x`, `pop`, `peek`, `size`. Print the result of each command except `push`; print `empty` when pop or peek finds nothing.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Stack[T any] struct {
	// your code here
}

func (s *Stack[T]) Push(v T) {}

func (s *Stack[T]) Pop() (T, bool) {
	var zero T
	return zero, false
}

func (s *Stack[T]) Peek() (T, bool) {
	var zero T
	return zero, false
}

func (s *Stack[T]) Len() int { return 0 }

func main() {
	var s Stack[string]
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		cmd, arg, _ := strings.Cut(sc.Text(), " ")
		switch cmd {
		case "push":
			s.Push(arg)
		case "pop", "peek":
			var v string
			var ok bool
			if cmd == "pop" {
				v, ok = s.Pop()
			} else {
				v, ok = s.Peek()
			}
			if !ok {
				v = "empty"
			}
			fmt.Println(v)
		case "size":
			fmt.Println(s.Len())
		}
	}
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

type Stack[T any] struct {
	items []T
}

func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

func (s *Stack[T]) Pop() (T, bool) {
	v, ok := s.Peek()
	if ok {
		s.items = s.items[:len(s.items)-1]
	}
	return v, ok
}

func (s *Stack[T]) Peek() (T, bool) {
	var zero T
	if len(s.items) == 0 {
		return zero, false
	}
	return s.items[len(s.items)-1], true
}

func (s *Stack[T]) Len() int { return len(s.items) }

func main() {
	var s Stack[string]
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		cmd, arg, _ := strings.Cut(sc.Text(), " ")
		switch cmd {
		case "push":
			s.Push(arg)
		case "pop", "peek":
			var v string
			var ok bool
			if cmd == "pop" {
				v, ok = s.Pop()
			} else {
				v, ok = s.Peek()
			}
			if !ok {
				v = "empty"
			}
			fmt.Println(v)
		case "size":
			fmt.Println(s.Len())
		}
	}
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Theory.** `Stack[T]` is written once for every element type; `var zero T` provides "no value" for whatever `T` is, paired with an `ok` flag. The zero `Stack` (a nil slice) is ready to use.

**Practice.** Implement `Pop` with `Peek` so the empty check lives in one place. Pointer receivers are needed because `Push` and `Pop` change the slice.
<!-- /task -->

<!-- task -->
## Describe anything

Write `describe(v any) string` using a type switch: `int` → `int <v> (even|odd)`, `string` → `string "<v>" (<n> runes)`, `bool` → `bool <v>`, a `fmt.Stringer` → `stringer <String()>`, `nil` → `nil`, anything else → `other <type>` (with `%T`). The given `parse` turns each input line into a value of the matching type.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func describe(v any) string {
	// your code here
	return "other"
}

func parse(s string) any {
	if s == "nil" {
		return nil
	}
	if s == "true" || s == "false" {
		return s == "true"
	}
	if len(s) > 2 && s[:2] == "Rp" {
		n, _ := strconv.Atoi(s[2:])
		return Money(n)
	}
	if n, err := strconv.Atoi(s); err == nil {
		return n
	}
	if f, err := strconv.ParseFloat(s, 64); err == nil {
		return f
	}
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(parse(sc.Text())))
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
	"unicode/utf8"
)

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func describe(v any) string {
	switch x := v.(type) {
	case nil:
		return "nil"
	case int:
		parity := "even"
		if x%2 != 0 {
			parity = "odd"
		}
		return fmt.Sprintf("int %d (%s)", x, parity)
	case string:
		return fmt.Sprintf("string %q (%d runes)", x, utf8.RuneCountInString(x))
	case bool:
		return fmt.Sprintf("bool %t", x)
	case fmt.Stringer:
		return "stringer " + x.String()
	default:
		return fmt.Sprintf("other %T", x)
	}
}

func parse(s string) any {
	if s == "nil" {
		return nil
	}
	if s == "true" || s == "false" {
		return s == "true"
	}
	if len(s) > 2 && s[:2] == "Rp" {
		n, _ := strconv.Atoi(s[2:])
		return Money(n)
	}
	if n, err := strconv.Atoi(s); err == nil {
		return n
	}
	if f, err := strconv.ParseFloat(s, 64); err == nil {
		return f
	}
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(parse(sc.Text())))
	}
}
```

```tests
in:
42
out:
int 42 (even)
---
in:
-7
hai
true
out:
int -7 (odd)
string "hai" (3 runes)
bool true
---
in:
Rp500
nil
2.5
café
out:
stringer Rp500
nil
other float64
string "café" (4 runes)
```

<!-- explain -->
**Theory.** A type switch `switch x := v.(type)` checks the dynamic type of an `any` value; inside each case `x` already has that type. An interface case such as `fmt.Stringer` matches any type with the right method.

**Practice.** Order matters only between overlapping cases; `Money` is not an `int` (it is a distinct named type), so it falls through to the `Stringer` case. `%T` prints the type name for the default case.
<!-- /task -->
