---
title: Exam: Maps, dictionaries and sets
---

<!-- quiz -->
1. What does `v, ok := m["x"]` give when "x" is missing?
   - [ ] A panic
   - [x] The zero value and `false`
   - [ ] `nil, nil`
   > The comma-ok form tells missing from zero.
2. Which is a common set type in Go?
   - [x] `map[string]struct{}`
   - [ ] `set[string]`
   - [ ] `[]string`
   > Go has no built-in set.
3. How do you print map entries in a stable order in a loop?
   - [ ] Range over the map
   - [x] Range over `slices.Sorted(maps.Keys(m))`
   - [ ] Use a buffered channel
   > Map iteration order varies.
<!-- /quiz -->

<!-- task -->
## Word frequency

Read all words, lower-case them and trim the characters `.,!?` from both ends; ignore words that become empty. Print `word count` lines, most frequent first and A to Z on ties.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	counts := map[string]int{}
	for sc.Scan() {
		// your code here
	}
	fmt.Print("")
	_ = counts
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	counts := map[string]int{}
	for sc.Scan() {
		w := strings.Trim(strings.ToLower(sc.Text()), ".,!?")
		if w != "" {
			counts[w]++
		}
	}
	words := slices.Collect(maps.Keys(counts))
	slices.SortFunc(words, func(a, b string) int {
		return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
	})
	for _, w := range words {
		fmt.Println(w, counts[w])
	}
}
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Theory.** `counts[w]++` works on a missing key because it starts from the zero value 0. Maps have no order, so collect the keys and sort them with a two-level comparison.

**Practice.** `strings.Trim(s, ".,!?")` removes any of those characters from both ends only. Skip words that are empty after trimming so lone punctuation is not counted.
<!-- /task -->

<!-- task -->
## Course overlap

Two lines list student names taking two courses. Print `both: …`, `only first: …` and `only second: …` with names sorted and joined by `, `, or `-` when empty. Use `map[string]struct{}` as a set.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Set map[string]struct{}

func toSet(line string) Set {
	s := Set{}
	for _, name := range strings.Fields(line) {
		s[name] = struct{}{}
	}
	return s
}

func show(s Set) string {
	// your code here
	return "-"
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	first := toSet(sc.Text())
	sc.Scan()
	second := toSet(sc.Text())
	fmt.Println("both:", show(first), len(second))
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

type Set map[string]struct{}

func toSet(line string) Set {
	s := Set{}
	for _, name := range strings.Fields(line) {
		s[name] = struct{}{}
	}
	return s
}

func show(s Set) string {
	if len(s) == 0 {
		return "-"
	}
	return strings.Join(slices.Sorted(maps.Keys(s)), ", ")
}

func filter(a, b Set, wantInB bool) Set {
	out := Set{}
	for name := range a {
		if _, ok := b[name]; ok == wantInB {
			out[name] = struct{}{}
		}
	}
	return out
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	first := toSet(sc.Text())
	sc.Scan()
	second := toSet(sc.Text())
	fmt.Println("both:", show(filter(first, second, true)))
	fmt.Println("only first:", show(filter(first, second, false)))
	fmt.Println("only second:", show(filter(second, first, false)))
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Theory.** A map with empty-struct values is Go's set: membership is the comma-ok lookup, and the values cost no memory. Intersection and difference are a loop over one set testing membership in the other.

**Practice.** One helper with a `wantInB` flag computes both intersection and difference. `slices.Sorted(maps.Keys(s))` turns the set into a sorted slice for stable output.
<!-- /task -->
