---
title: Input and output
level: beginner
minutes: 20
summary: Printf verbs and widths, reading lines with bufio.Scanner, reading words with fmt.Scan, parsing numbers safely, and writing to standard error.
---

## Printing with format verbs

`fmt.Println` is for quick output. `fmt.Printf` takes a format string with **verbs**: `%d` integers, `%f` floats (`%.2f` two decimals), `%s` strings, `%q` quoted strings, `%v` any value, `%+v` a struct with field names, `%t` booleans, `%%` a percent sign. A width pads the value: `%8s` right-aligns in 8 characters and `%-8s` left-aligns. `Printf` does not add a newline; end the format with `\n`.

```go run
package main

import "fmt"

type Item struct {
	Name  string
	Price int
}

func main() {
	items := []Item{{"Coffee", 18000}, {"Croissant", 22500}, {"Water", 5000}}
	total := 0
	for _, it := range items {
		fmt.Printf("%-10s%8d\n", it.Name, it.Price)
		total += it.Price
	}
	fmt.Printf("%-10s%8d\n", "Total", total)
	fmt.Printf("%.1f%% tax, %v, %+v\n", 11.0, items[0], items[0])
}
```
```output
Coffee       18000
Croissant    22500
Water         5000
Total        45500
11.0% tax, {Coffee 18000}, {Name:Coffee Price:18000}
```

## Reading lines: bufio.Scanner

Programs read standard input (`os.Stdin`); on this page that is the box under the editor. `bufio.Scanner` reads it one line at a time: `Scan()` returns `false` at the end, and `Text()` gives the line without its newline. This loop is the standard way to process input of any length.

```go run stdin="hello world\n\nGo is  fun\n"
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	scanner := bufio.NewScanner(os.Stdin)
	lineNo := 0
	for scanner.Scan() {
		lineNo++
		line := scanner.Text()
		fmt.Printf("%d: %s (%d words)\n", lineNo, strings.ToUpper(line), len(strings.Fields(line)))
	}
}
```
```output
1: HELLO WORLD (2 words)
2:  (0 words)
3: GO IS  FUN (3 words)
```

## Reading words and numbers: fmt.Scan

`fmt.Scan(&a, &b)` reads whitespace-separated values straight into variables of the right type. The `&` passes the variable's address so `Scan` can fill it (pointers are lesson 17). It returns how many values it read and an error, for example at the end of input or when the text is not a number.

```go run stdin="Sari 24\n4 8 15\n16 23\n"
package main

import "fmt"

func main() {
	var name string
	var age int
	fmt.Scan(&name, &age)
	fmt.Printf("Hi %s, next year you will be %d\n", name, age+1)

	sum, count := 0, 0
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		sum += n
		count++
	}
	fmt.Println(count, "numbers, sum", sum)
}
```
```output
Hi Sari, next year you will be 25
5 numbers, sum 66
```

The `for { … }` loop runs until `break`; `fmt.Scan` stops it with an error at the end of the input. `fmt.Scan` is convenient for numbers; for whole lines, prefer `bufio.Scanner`.

## Parsing lines safely

A common pattern combines both: scan lines, split them with `strings.Fields`, and convert each field with `strconv`, checking every error. Bad input then produces a clear message instead of a wrong result.

```go run stdin="Sari 85 92 78\nBudi 70 x\nCici 100\n"
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fields := strings.Fields(sc.Text())
		if len(fields) == 0 {
			continue
		}
		name, total := fields[0], 0
		ok := true
		for _, f := range fields[1:] {
			n, err := strconv.Atoi(f)
			if err != nil {
				fmt.Fprintf(os.Stderr, "skipping %s: %q is not a score\n", name, f)
				ok = false
				break
			}
			total += n
		}
		if ok {
			fmt.Printf("%s: %.1f\n", name, float64(total)/float64(len(fields)-1))
		}
	}
}
```
```output
Sari: 85.0
Cici: 100.0
skipping Budi: "x" is not a score
```

`fmt.Fprintf(os.Stderr, …)` writes to **standard error**, the stream for diagnostics. On a terminal both streams appear together; when output is redirected to a file, errors still reach the screen. Here they are shown after the normal output.

<!-- quiz -->
1. Which verb prints a float with two decimals?
   - [ ] `%2f`
   - [x] `%.2f`
   - [ ] `%d`
   > The number after the dot is the precision.
2. When does `scanner.Scan()` return `false`?
   - [ ] On an empty line
   - [x] At the end of the input (or on an error)
   - [ ] After 100 lines
   > Empty lines are returned as `""`.
3. Why does `fmt.Scan(&n)` need `&`?
   - [ ] It is a typo
   - [x] Scan needs the variable’s address to store the value
   - [ ] To convert n to a string
   > Go passes copies; a pointer lets the function write back.
4. Where should diagnostic messages go?
   - [ ] `os.Stdout`
   - [x] `os.Stderr`
   - [ ] A comment
   > Standard error stays visible when output is redirected.
<!-- /quiz -->
