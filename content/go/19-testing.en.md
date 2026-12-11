---
title: Testing and debugging
level: advanced
minutes: 25
summary: The testing package, _test.go files, table-driven tests with t.Run, go test, benchmarks and examples, go vet, and debugging with logs and Delve.
---

## Tests are built in

Go ships a test runner. Tests live next to the code in files ending in `_test.go`; a test is a function `func TestXxx(t *testing.T)`. `go test ./...` compiles and runs them all. `t.Errorf` records a failure and continues; `t.Fatalf` stops that test.

```go
// slug.go
package slug

import (
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Make(title string) string {
	s := nonAlnum.ReplaceAllString(strings.ToLower(title), "-")
	return strings.Trim(s, "-")
}
```

```go
// slug_test.go
package slug

import "testing"

func TestMake(t *testing.T) {
	tests := []struct {
		name, in, want string
	}{
		{"simple", "Hello World", "hello-world"},
		{"punctuation", "Go 1.26: what's new?", "go-1-26-what-s-new"},
		{"only symbols", "!!!", ""},
	}
	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := Make(tt.in); got != tt.want {
				t.Errorf("Make(%q) = %q, want %q", tt.in, got, tt.want)
			}
		})
	}
}
```

This **table-driven** style is the Go standard: each case is one line of data, and `t.Run` gives each a name so `go test -run TestMake/punctuation` runs one case. The page cannot run `go test`, so here is the same idea as a plain program you can run:

```go run
package main

import (
	"fmt"
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Make(title string) string {
	return nonAlnum.ReplaceAllString(strings.ToLower(title), "-")
}

func main() {
	tests := []struct{ name, in, want string }{
		{"simple", "Hello World", "hello-world"},
		{"punctuation", "Go 1.26: what's new?", "go-1-26-what-s-new"},
		{"only symbols", "!!!", ""},
	}
	failed := 0
	for _, tt := range tests {
		if got := Make(tt.in); got != tt.want {
			failed++
			fmt.Printf("FAIL %s: Make(%q) = %q, want %q\n", tt.name, tt.in, got, tt.want)
		}
	}
	fmt.Printf("%d of %d passed\n", len(tests)-failed, len(tests))
}
```
```output
FAIL punctuation: Make("Go 1.26: what's new?") = "go-1-26-what-s-new-", want "go-1-26-what-s-new"
FAIL only symbols: Make("!!!") = "-", want ""
1 of 3 passed
```

Two cases fail because this version forgets to trim the dashes at the ends; the real `slug.go` above adds `strings.Trim(s, "-")`. Writing the cases first and watching them fail is a quick way to be sure a test can catch the bug.

## More from go test

- `go test -cover` reports which statements the tests ran.
- **Benchmarks** `func BenchmarkMake(b *testing.B)` with `for b.Loop() { … }` measure speed: `go test -bench .`.
- **Examples** `func ExampleMake()` with an `// Output:` comment are tests that also appear in the documentation.
- **Fuzzing** `func FuzzMake(f *testing.F)` feeds random inputs to find crashes.

```go
func BenchmarkMake(b *testing.B) {
	for b.Loop() {
		Make("Go 1.26: what's new?")
	}
}

func ExampleMake() {
	fmt.Println(Make("Hello, World!"))
	// Output: hello-world
}
```

## Design for testing

Code is easy to test when its inputs are explicit. Pass dependencies in (an `io.Reader` instead of a file name, a `now time.Time` instead of calling `time.Now()` inside, an interface instead of a concrete database), and tests can supply simple fakes.

```go run
package main

import (
	"fmt"
	"time"
)

func Greeting(now time.Time) string {
	switch h := now.Hour(); {
	case h >= 5 && h < 12:
		return "Good morning"
	case h >= 12 && h < 18:
		return "Good afternoon"
	default:
		return "Good evening"
	}
}

func main() {
	for _, h := range []int{7, 12, 23} {
		fake := time.Date(2026, 8, 17, h, 0, 0, 0, time.UTC)
		fmt.Println(h, Greeting(fake))
	}
}
```
```output
7 Good morning
12 Good afternoon
23 Good evening
```

## Debugging

- `fmt.Printf("%+v\n", x)` or `log.Printf` for quick inspection; `%#v` prints Go syntax.
- `go vet ./...` finds suspicious code such as wrong `Printf` verbs and copied locks.
- `go test -race` and `go run -race` find data races.
- **Delve** (`dlv debug`, or the Go extension in VS Code) sets breakpoints and steps through code.

<!-- quiz -->
1. Where do Go tests live?
   - [ ] In a separate tests folder only
   - [x] In `_test.go` files next to the code
   - [ ] Inside main.go
   > `go test` finds them automatically.
2. What is the difference between `t.Errorf` and `t.Fatalf`?
   - [ ] None
   - [x] Errorf records a failure and continues; Fatalf also stops the test
   - [ ] Fatalf crashes the program
   > Use Fatalf when later checks make no sense.
3. What does `go test -race` detect?
   - [ ] Slow code
   - [x] Unsynchronised concurrent access to memory
   - [ ] Unused imports
   > Data races are hard to find otherwise.
4. Why pass `now time.Time` into a function?
   - [ ] It is faster
   - [x] Tests can use fixed times
   - [ ] time.Now is deprecated
   > Explicit inputs make code testable.
<!-- /quiz -->
