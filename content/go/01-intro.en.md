---
title: Introduction and your first program
level: beginner
minutes: 15
summary: What Go is for, the shape of every Go program, fmt.Println, how the compiler treats unused names, and reading compile errors and panics.
---

## What Go is

Go is a compiled, statically typed language created at Google for building servers, command-line tools and infrastructure (Docker, Kubernetes and Terraform are written in it). It is deliberately small: few keywords, one loop statement, one official formatting style, fast compilation, garbage collection, and lightweight concurrency built into the language.

On this page your program is compiled by the real Go toolchain built for WebAssembly and then run in your browser. Time inside the program runs on a virtual clock, so `time.Sleep` finishes instantly but programs still see the right durations.

<!-- diagram: how-code-runs -->

## Your first program

Every Go program starts in `package main`, in a function called `main`. Other packages are brought in with `import`; `fmt` (pronounced "fumpt") formats and prints text. `fmt.Println` prints its arguments separated by spaces and ends the line.

```go run
package main

import "fmt"

func main() {
	fmt.Println("hello what can we build now?")
	fmt.Println("two", "values", 42, true)
}
```
```output
hello what can we build now?
two values 42 true
```

Names that start with a capital letter (`Println`) are **exported** from their package; lower-case names are private to it. There are no semicolons at the ends of lines: the compiler inserts them, which is also why an opening `{` must stay on the same line as `func main()`.

## Strict about unused names

Go refuses to compile a program that imports a package it does not use or declares a local variable it never reads. It feels strict at first, but it keeps code free of leftovers.

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	total := 10
	fmt.Println("hello")
}
```
```output
main.go:5:2: "strings" imported and not used
main.go:9:2: declared and not used: total
```

The messages read `main.go:5:2: "strings" imported and not used`: file, line, column, problem. Remove the import and use or remove `total`, and it compiles.

## Comments

`//` comments run to the end of the line; `/* … */` can span lines. A comment directly above a declaration documents it, and `go doc` shows it.

## Errors at run time: panics

Some mistakes can only be found while the program runs, such as reading past the end of a list. Go then **panics**: it stops and prints the message and the line (`main.go:9`) where it happened. Output printed before the panic stays.

```go run
package main

import "fmt"

// main prints the first three scores.
func main() {
	scores := []int{90, 85}
	fmt.Println("start")
	fmt.Println(scores[0], scores[1], scores[2]) /* only two exist */
}
```
```output
start
panic: runtime error: index out of range [2] with length 2

goroutine 1 [running]:
main.main()
	/work/main.go:9 +0x1f
```

## Running Go on your computer

Install Go from go.dev, then in an empty folder:

- `go mod init example.com/hello` creates a module (a project),
- save the program as `main.go` and run `go run .`,
- `go build` produces a single executable file you can copy to another machine,
- `gofmt -w .` (or your editor on save) formats the code the one standard way.

<!-- quiz -->
1. Where does every Go program start running?
   - [ ] At the first line of the file
   - [x] In `func main()` of `package main`
   - [ ] In `init.go`
   > `main` in package `main` is the entry point.
2. What happens if you import a package and never use it?
   - [ ] A warning
   - [x] A compile error
   - [ ] Nothing
   > Unused imports and local variables are errors in Go.
3. Why is `fmt.Println` written with a capital P?
   - [ ] Style only
   - [x] Capitalised names are exported from their package
   - [ ] It is a constant
   > Lower-case names stay private to the package.
4. What is a panic?
   - [ ] A compile error
   - [x] A run-time failure that stops the program
   - [ ] A warning from gofmt
   > Output printed before it stays visible.
<!-- /quiz -->
