---
title: Exam: Variables, values and types
---

<!-- quiz -->
1. What is the zero value of a `string`?
   - [ ] `nil`
   - [x] `""`
   - [ ] `"0"`
   > Every type has a usable zero value.
2. Which converts the int `n` to a float64?
   - [ ] `n.(float64)`
   - [x] `float64(n)`
   - [ ] `(float64) n`
   > Conversions are written `T(value)`.
3. What does `strconv.Atoi("12px")` return?
   - [ ] 12, nil
   - [x] 0 and a non-nil error
   - [ ] A panic
   > Check the error before using the number.
<!-- /quiz -->

<!-- task -->
## Safe numbers

For each input line print `<n> doubled is <2n>` when the line is a whole number (use `strconv.Atoi`), otherwise `"<text>" is not a number` (the text in double quotes, as `%q` prints it).

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func describe(line string) string {
	// your code here
	return line
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(sc.Text()))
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
)

func describe(line string) string {
	n, err := strconv.Atoi(line)
	if err != nil {
		return fmt.Sprintf("%q is not a number", line)
	}
	return fmt.Sprintf("%d doubled is %d", n, n*2)
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(sc.Text()))
	}
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
-4
out:
"abc" is not a number
-4 doubled is -8
---
in:
3.5

x
out:
"3.5" is not a number
"" is not a number
"x" is not a number
```

<!-- explain -->
**Theory.** Conversions from text can fail, so `strconv.Atoi` returns `(int, error)`. Go never guesses: `"3.5"` is not an `int`, and an empty line is not a number either.

**Practice.** Check `err != nil` first and return early; the happy path stays at the left. `%q` quotes the text and escapes anything unusual.
<!-- /task -->

<!-- task -->
## Unit sizes

Define constants `KB`, `MB` and `GB` with `iota` (1024, 1024², 1024³). For each input line holding a number of bytes, print it in the largest unit it reaches as `<value with 1 decimal> <unit>`, or `<n> B` below 1 KB.

```go starter
package main

import "fmt"

func human(n int64) string {
	// your code here
	return fmt.Sprintf("%d B", n)
}

func main() {
	for {
		var n int64
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		fmt.Println(human(n))
	}
}
```

```go solution
package main

import "fmt"

const (
	KB = 1 << (10 * (iota + 1))
	MB
	GB
)

func human(n int64) string {
	switch {
	case n >= GB:
		return fmt.Sprintf("%.1f GB", float64(n)/GB)
	case n >= MB:
		return fmt.Sprintf("%.1f MB", float64(n)/MB)
	case n >= KB:
		return fmt.Sprintf("%.1f KB", float64(n)/KB)
	}
	return fmt.Sprintf("%d B", n)
}

func main() {
	for {
		var n int64
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		fmt.Println(human(n))
	}
}
```

```tests
in:
512
out:
512 B
---
in:
1536
1048576
out:
1.5 KB
1.0 MB
---
in:
3221225472
1023
out:
3.0 GB
1023 B
```

<!-- explain -->
**Theory.** `iota` counts 0, 1, 2 in a `const` block, and each line repeats the previous expression, so `1 << (10 * (iota + 1))` yields 1024, 1024² and 1024³. Untyped constants mix freely with `int64` and `float64`.

**Practice.** Convert to `float64` before dividing, or integer division drops the fraction. Check the largest unit first so each value lands in exactly one case.
<!-- /task -->
