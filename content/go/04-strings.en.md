---
title: Strings and text
level: beginner
minutes: 20
summary: Strings as UTF-8 bytes, runes, len versus counting characters, the strings package, building text with strings.Builder, and raw string literals.
---

## Strings are bytes

A Go `string` is an immutable sequence of **bytes**, almost always UTF-8 text. `len(s)` counts bytes, not characters: an `é` takes two bytes and an emoji four. Indexing `s[i]` gives a byte. To work with characters, use **runes** (Unicode code points): `range` over a string yields them, and `utf8.RuneCountInString` counts them.

```go run
package main

import (
	"fmt"
	"unicode/utf8"
)

func main() {
	word := "kopi☕"
	fmt.Println(len(word), utf8.RuneCountInString(word))
	fmt.Println(word[0], string(word[0]))
	for i, r := range "héllo" {
		fmt.Printf("%d:%c ", i, r)
	}
	fmt.Println()
	runes := []rune(word)
	fmt.Println(string(runes[len(runes)-1]))
}
```
```output
7 5
107 k
0:h 1:é 3:l 4:l 5:o 
☕
```

The indexes jump from 1 to 3 because `é` occupies bytes 1 and 2. Converting to `[]rune` gives one element per character, which is what you want for reversing or slicing by character.

## The strings package

| Function | What it does |
| --- | --- |
| `strings.ToUpper`, `ToLower` | changes case |
| `strings.TrimSpace`, `Trim(s, cut)` | removes surrounding characters |
| `strings.Contains`, `HasPrefix`, `HasSuffix` | tests for text |
| `strings.Index(s, sub)` | position, or -1 |
| `strings.Split`, `Fields`, `Join` | text to slice and back (`Fields` splits on any whitespace) |
| `strings.ReplaceAll`, `Repeat` | substitutes or repeats |
| `strings.EqualFold` | case-insensitive comparison |

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	raw := "  Nasi Goreng, Mie Ayam, Sate  "
	menu := strings.Split(strings.TrimSpace(raw), ", ")
	fmt.Println(menu, len(menu))
	fmt.Println(strings.Join(menu, " | "))
	fmt.Println(strings.Contains(raw, "Sate"), strings.Index(raw, "Mie"), strings.HasPrefix(menu[0], "Nasi"))
	fmt.Println(strings.Fields("  a   b c "), strings.ToUpper("go"), strings.Repeat("ab", 3))
	fmt.Println(strings.ReplaceAll("a-b-c", "-", "/"), strings.EqualFold("Go", "GO"))
}
```
```output
[Nasi Goreng Mie Ayam Sate] 3
Nasi Goreng | Mie Ayam | Sate
true 15 true
[a b c] GO ababab
a/b/c true
```

`fmt.Println` shows a slice of strings as `[Nasi Goreng Mie Ayam Sate]`, without quotes; use `%q` to see each element quoted.

## Building strings

Strings are immutable, so `s += piece` in a loop copies the whole string each time. `strings.Builder` appends efficiently. `fmt.Sprintf` formats into a string instead of printing.

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	var b strings.Builder
	for i := 1; i <= 3; i++ {
		fmt.Fprintf(&b, "row %d;", i)
	}
	b.WriteString(" done")
	fmt.Println(b.String())

	line := fmt.Sprintf("%-8s|%6.2f|%q", "tea", 4500.5, "hi")
	fmt.Println(line, len(line))
	fmt.Printf("%q\n", []string{"a b", "c"})
}
```
```output
row 1;row 2;row 3; done
tea     |4500.50|"hi" 21
["a b" "c"]
```

## Raw strings and comparing

Backquoted strings (`` `C:\path\n` ``) are **raw**: no escapes, and they can span lines; handy for regular expressions, JSON and file paths. Strings compare with `==` and `<` byte by byte.

```go run
package main

import "fmt"

func main() {
	path := `C:\new\table`
	json := `{
  "name": "Sari"
}`
	fmt.Println(path)
	fmt.Println(json)
	fmt.Println("go" == "go", "Go" < "go")
}
```
```output
C:\new\table
{
  "name": "Sari"
}
true true
```

<!-- quiz -->
1. What does `len("é")` return?
   - [ ] 1
   - [x] 2
   - [ ] It does not compile
   > `len` counts UTF-8 bytes.
2. What does `for i, r := range s` give you?
   - [x] Byte position and rune
   - [ ] Character number and byte
   - [ ] Line and column
   > `i` jumps over multi-byte characters.
3. Why use `strings.Builder` in a loop?
   - [ ] `+=` does not work on strings
   - [x] It avoids copying the whole string on every append
   - [ ] It sorts the text
   > Strings are immutable.
4. Which splits `"  a   b "` into `[a b]`?
   - [ ] `strings.Split(s, " ")`
   - [x] `strings.Fields(s)`
   - [ ] `strings.Trim(s)`
   > `Split` would keep empty strings between spaces.
<!-- /quiz -->
