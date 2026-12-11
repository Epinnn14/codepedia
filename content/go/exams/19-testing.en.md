---
title: Exam: Testing and debugging
---

<!-- quiz -->
1. What is the signature of a Go test?
   - [x] `func TestX(t *testing.T)`
   - [ ] `func test_x()`
   - [ ] `@Test func X()`
   > It lives in a `_test.go` file.
2. What does a table-driven test look like?
   - [ ] One test function per case
   - [x] A slice of cases looped over with `t.Run`
   - [ ] A CSV file
   > Adding a case is adding a line.
3. Which command finds suspicious code such as wrong Printf verbs?
   - [x] `go vet`
   - [ ] `go fmt`
   - [ ] `go mod tidy`
   > `go test` also runs a subset of vet checks.
<!-- /quiz -->

<!-- task -->
## Make the tests pass

The starter has a table of cases and a buggy `Slugify`. A slug is lower case, with each run of characters other than `a`–`z` and `0`–`9` replaced by one `-`, and no `-` at either end. Fix `Slugify`; the program prints the test summary, then the slug of each input line.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func Slugify(title string) string {
	// your code here
	return strings.ReplaceAll(strings.ToLower(title), " ", "-")
}

func main() {
	cases := []struct{ in, want string }{
		{"Hello World", "hello-world"},
		{"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
		{"!!!", ""},
	}
	failed := 0
	for _, c := range cases {
		if got := Slugify(c.in); got != c.want {
			failed++
			fmt.Printf("FAIL %q: got %q\n", c.in, got)
		}
	}
	if failed == 0 {
		fmt.Println("all tests pass")
	} else {
		fmt.Println(failed, "failed")
	}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(Slugify(sc.Text()))
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Slugify(title string) string {
	return strings.Trim(nonAlnum.ReplaceAllString(strings.ToLower(title), "-"), "-")
}

func main() {
	cases := []struct{ in, want string }{
		{"Hello World", "hello-world"},
		{"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
		{"!!!", ""},
	}
	failed := 0
	for _, c := range cases {
		if got := Slugify(c.in); got != c.want {
			failed++
			fmt.Printf("FAIL %q: got %q\n", c.in, got)
		}
	}
	if failed == 0 {
		fmt.Println("all tests pass")
	} else {
		fmt.Println(failed, "failed")
	}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(Slugify(sc.Text()))
	}
}
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Theory.** A table of cases is the core of a Go test: each row is input and expected output, and the loop reports every failure. The edge cases (spaces at the ends, punctuation, nothing left) are where the naive version fails.

**Practice.** Compile the regular expression once at package level with `regexp.MustCompile`. Replace runs of unwanted characters with `-`, then `strings.Trim(s, "-")` removes dashes at both ends.
<!-- /task -->

<!-- task -->
## Testable time

Write `IsOpen(t time.Time) bool` for a shop open Monday to Friday 08:00–17:00 and Saturday 09:00–13:00, closed Sunday; the closing minute is closed. Input lines are `YYYY-MM-DD HH:MM`; print `open` or `closed`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"time"
)

func IsOpen(t time.Time) bool {
	// your code here
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		t, err := time.Parse("2006-01-02 15:04", sc.Text())
		if err != nil {
			fmt.Println("bad time")
			continue
		}
		if IsOpen(t) {
			fmt.Println("open")
		} else {
			fmt.Println("closed")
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
	"time"
)

func IsOpen(t time.Time) bool {
	minutes := t.Hour()*60 + t.Minute()
	switch t.Weekday() {
	case time.Sunday:
		return false
	case time.Saturday:
		return minutes >= 9*60 && minutes < 13*60
	default:
		return minutes >= 8*60 && minutes < 17*60
	}
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		t, err := time.Parse("2006-01-02 15:04", sc.Text())
		if err != nil {
			fmt.Println("bad time")
			continue
		}
		if IsOpen(t) {
			fmt.Println("open")
		} else {
			fmt.Println("closed")
		}
	}
}
```

```tests
in:
2026-08-17 08:00
out:
open
---
in:
2026-08-21 16:59
2026-08-21 17:00
2026-08-22 12:30
2026-08-22 13:00
out:
open
closed
open
closed
---
in:
2026-08-23 10:00
2026-08-19 07:59
2026-08-22 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Theory.** `IsOpen` takes the time as a parameter instead of calling `time.Now()`, so it is a pure function: tests can check Sunday or 16:59 at any moment and always get the same answer.

**Practice.** Convert to minutes since midnight and use half-open ranges (`open <= t < close`). `time.Weekday` constants make the switch read like the opening-hours sign.
<!-- /task -->
