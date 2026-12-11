---
title: Exam: Strings and text
---

<!-- quiz -->
1. What does `len("héllo")` return?
   - [ ] 5
   - [x] 6
   - [ ] 4
   > `é` takes two bytes in UTF-8.
2. What does `strings.Fields("  a  b ")` return?
   - [x] `[a b]`
   - [ ] `["" "" a "" b ""]`
   - [ ] `[a  b]`
   > It splits on any run of whitespace.
3. Which is efficient for building a long string in a loop?
   - [ ] `s += piece`
   - [x] `strings.Builder`
   - [ ] `fmt.Println`
   > It avoids copying on every append.
<!-- /quiz -->

<!-- task -->
## Title case

For each line, print it in title case: words are separated by any whitespace; each word gets an upper-case first letter and a lower-case rest; words are joined by single spaces. Work with runes so letters like `é` are handled.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func titleCase(s string) string {
	// your code here
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(titleCase(sc.Text()))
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
	"unicode"
)

func titleCase(s string) string {
	words := strings.Fields(s)
	for i, w := range words {
		r := []rune(strings.ToLower(w))
		r[0] = unicode.ToUpper(r[0])
		words[i] = string(r)
	}
	return strings.Join(words, " ")
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(titleCase(sc.Text()))
	}
}
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO   wORLD  
out:
Hello World
---
in:
éclair au chocolat
GO
out:
Éclair Au Chocolat
Go
```

<!-- explain -->
**Theory.** A string is bytes; changing the first *character* safely means converting to `[]rune`, editing, and converting back. `strings.Fields` never returns empty words, so `r[0]` always exists.

**Practice.** Lower-case the whole word first, then upper-case the first rune with `unicode.ToUpper`. Assigning to `words[i]` (not to the loop variable) updates the slice.
<!-- /task -->

<!-- task -->
## Palindromes

For each line, ignore everything that is not a letter or digit and ignore case. Print `yes` if what is left reads the same backwards, otherwise `no`. Lines with no letters or digits count as `yes`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func isPalindrome(s string) bool {
	// your code here
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		if isPalindrome(sc.Text()) {
			fmt.Println("yes")
		} else {
			fmt.Println("no")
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
	"unicode"
)

func isPalindrome(s string) bool {
	var r []rune
	for _, c := range s {
		if unicode.IsLetter(c) || unicode.IsDigit(c) {
			r = append(r, unicode.ToLower(c))
		}
	}
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		if r[i] != r[j] {
			return false
		}
	}
	return true
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		if isPalindrome(sc.Text()) {
			fmt.Println("yes")
		} else {
			fmt.Println("no")
		}
	}
}
```

```tests
in:
Kasur ini rusak
out:
yes
---
in:
A man, a plan, a canal: Panama!
hello
out:
yes
no
---
in:
?!
Été
out:
yes
yes
```

<!-- explain -->
**Theory.** Ranging over a string yields runes, so accented letters stay whole. `unicode.IsLetter`, `IsDigit` and `ToLower` work for every script, not just ASCII.

**Practice.** Keep only the relevant runes, then compare from both ends toward the middle with two indexes. Go's `for` allows two variables updated together: `i, j = i+1, j-1`.
<!-- /task -->
