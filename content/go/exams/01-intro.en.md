---
title: Exam: Introduction and your first program
---

<!-- quiz -->
1. Which line must every runnable Go program contain?
   - [x] `package main` and `func main()`
   - [ ] `import "os"`
   - [ ] `#include`
   > Execution starts at main in package main.
2. What does Go do with an unused local variable?
   - [ ] Ignores it
   - [x] Refuses to compile
   - [ ] Prints a warning at run time
   > Use it or assign it to `_`.
3. What is printed before a panic?
   - [ ] Nothing, output is discarded
   - [x] Everything printed up to that point
   - [ ] Only errors
   > The panic message follows the earlier output.
<!-- /quiz -->

<!-- task -->
## Greeting card

Read a name from the first line and print exactly three lines: `Hello, <name>!`, `Welcome to Go.` and `<name> has <n> letters.` where `n` counts characters (runes), not bytes.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	// your code here
	fmt.Println(name)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"unicode/utf8"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	fmt.Printf("Hello, %s!\n", name)
	fmt.Println("Welcome to Go.")
	fmt.Printf("%s has %d letters.\n", name, utf8.RuneCountInString(name))
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Go.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Go.
Budi Santoso has 12 letters.
---
in:
Zoë
out:
Hello, Zoë!
Welcome to Go.
Zoë has 3 letters.
```

<!-- explain -->
**Theory.** `bufio.Scanner` reads standard input line by line; `Text()` gives the line without its newline. `len` would count bytes, so `ë` would count twice; `utf8.RuneCountInString` counts characters.

**Practice.** `Printf` needs an explicit `\n`. Every import must be used: adding `unicode/utf8` is right only because the solution calls it.
<!-- /task -->

<!-- task -->
## Name in a box

Read a name and print it inside a box: a line of `+`, then `-` repeated (characters + 2) times, then `+`; the line `| <name> |`; and the first line again. Count characters as runes.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	// your code here
	fmt.Println(name)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	border := "+" + strings.Repeat("-", utf8.RuneCountInString(name)+2) + "+"
	fmt.Println(border)
	fmt.Println("| " + name + " |")
	fmt.Println(border)
}
```

```tests
in:
Sari
out:
+------+
| Sari |
+------+
---
in:
Go
out:
+----+
| Go |
+----+
---
in:
Zoë A
out:
+-------+
| Zoë A |
+-------+
```

<!-- explain -->
**Theory.** `strings.Repeat` builds the border and `+` joins strings. The width must count characters, not bytes, which is why `utf8.RuneCountInString` is used instead of `len`.

**Practice.** Compute the border once and print it twice. Each import you add must be used, or the program will not compile.
<!-- /task -->
