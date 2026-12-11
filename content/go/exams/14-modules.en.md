---
title: Exam: Modules and the standard library
---

<!-- quiz -->
1. Which file lists a module’s path and dependencies?
   - [x] `go.mod`
   - [ ] `package.json`
   - [ ] `main.go`
   > `go.sum` stores checksums.
2. Is `cart.total` (lower-case) usable from package main?
   - [ ] Yes
   - [x] No, it is unexported
   - [ ] Only with import _
   > Capitalise names to export them.
3. What does `time.Format("02 Jan 2006")` use as its layout?
   - [ ] Codes like %d %b %Y
   - [x] The reference date Mon Jan 2 15:04:05 2006
   - [ ] A regular expression
   > Write how the reference date should look.
<!-- /quiz -->

<!-- task -->
## Due dates

Each line is `YYYY-MM-DD days`. Use the `time` package: parse the date with `time.Parse("2006-01-02", …)`, add the days with `AddDate`, and print `<due as 02 Jan 2006> (<weekday>)`. Print `invalid date` if parsing fails.

```go starter
package main

import "fmt"

func due(date string, days int) string {
	// your code here
	return date
}

func main() {
	for {
		var date string
		var days int
		if _, err := fmt.Scan(&date, &days); err != nil {
			break
		}
		fmt.Println(due(date, days))
	}
}
```

```go solution
package main

import (
	"fmt"
	"time"
)

func due(date string, days int) string {
	t, err := time.Parse("2006-01-02", date)
	if err != nil {
		return "invalid date"
	}
	d := t.AddDate(0, 0, days)
	return fmt.Sprintf("%s (%s)", d.Format("02 Jan 2006"), d.Weekday())
}

func main() {
	for {
		var date string
		var days int
		if _, err := fmt.Scan(&date, &days); err != nil {
			break
		}
		fmt.Println(due(date, days))
	}
}
```

```tests
in:
2026-08-17 30
out:
16 Sep 2026 (Wednesday)
---
in:
2026-12-25 7
2024-02-28 1
out:
01 Jan 2027 (Friday)
29 Feb 2024 (Thursday)
---
in:
2026-02-30 1
out:
invalid date
```

<!-- explain -->
**Theory.** The standard library's `time` package handles calendars, leap years and month lengths; layouts are written with the reference date `2006-01-02`. `time.Parse` returns an error for impossible dates such as 30 February.

**Practice.** `AddDate(0, 0, days)` moves across months and years correctly. `Weekday()` prints its English name through its `String` method.
<!-- /task -->

<!-- task -->
## Path tools

Each line is a file path. Print `<dir> | <base> | <ext>` using `path.Dir`, `path.Base` and `path.Ext` (forward slashes), and `.` style results as those functions return them. Then print `<base without extension>` on a second line.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func describe(p string) (string, string) {
	// your code here
	return p, p
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		a, b := describe(sc.Text())
		fmt.Println(a)
		fmt.Println(b)
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"path"
	"strings"
)

func describe(p string) (string, string) {
	base := path.Base(p)
	ext := path.Ext(p)
	return fmt.Sprintf("%s | %s | %s", path.Dir(p), base, ext), strings.TrimSuffix(base, ext)
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		a, b := describe(sc.Text())
		fmt.Println(a)
		fmt.Println(b)
	}
}
```

```tests
in:
data/2026/report.csv
out:
data/2026 | report.csv | .csv
report
---
in:
photo.jpg
out:
. | photo.jpg | .jpg
photo
---
in:
/etc/hosts
archive.tar.gz
out:
/etc | hosts | 
hosts
. | archive.tar.gz | .gz
archive.tar
```

<!-- explain -->
**Theory.** `path` (slash-separated paths, as in URLs) and `path/filepath` (the operating system's separator) save you from splitting strings by hand and handle edge cases such as a file with no directory.

**Practice.** `path.Ext` returns only the last extension (`.gz`), or `""` when there is none. `strings.TrimSuffix` removes it from the base name.
<!-- /task -->
