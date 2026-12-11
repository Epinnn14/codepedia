---
title: Files and data formats
level: intermediate
minutes: 25
summary: Reading and writing files with os and bufio, handling missing files, io.Reader as the universal input, JSON with struct tags, and CSV.
---

## Files with os

`os.ReadFile` and `os.WriteFile` handle a whole file at once. For large files, `os.Open` returns a `*os.File` (an `io.Reader`) to read line by line with `bufio.Scanner`; always `defer f.Close()`. The browser sandbox on this page has no writable disk, so the first snippet is for reading; the rest of the lesson runs here because it works on any `io.Reader`.

```go
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)

func main() {
	err := os.WriteFile("notes.txt", []byte("first line\nsecond line\n"), 0o644)
	if err != nil {
		log.Fatal(err)
	}

	f, err := os.Open("notes.txt")
	if err != nil {
		log.Fatal(err)
	}
	defer f.Close()

	sc := bufio.NewScanner(f)
	for sc.Scan() {
		fmt.Println(sc.Text())
	}
	if err := sc.Err(); err != nil {
		log.Fatal(err)
	}

	out, _ := os.OpenFile("log.txt", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	defer out.Close()
	fmt.Fprintln(out, "appended line")
}
```

`0o644` is the Unix permission (owner can write, everyone can read). `log.Fatal` prints the error and exits. A missing file is an ordinary error you can detect:

```go run
package main

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
)

func main() {
	data, err := os.ReadFile("settings.json")
	switch {
	case errors.Is(err, fs.ErrNotExist):
		fmt.Println("no settings yet, using defaults")
	case err != nil:
		fmt.Println("cannot read settings:", err)
	default:
		fmt.Println(len(data), "bytes")
	}
}
```
```output
no settings yet, using defaults
```

## io.Reader: one interface for every source

Write processing code against `io.Reader`, not a file name. Then the same function reads a file, standard input, an HTTP response body or, in tests, a `strings.NewReader`.

```go run
package main

import (
	"bufio"
	"fmt"
	"io"
	"strings"
)

func wordCount(r io.Reader) (lines, words int, err error) {
	sc := bufio.NewScanner(r)
	for sc.Scan() {
		lines++
		words += len(strings.Fields(sc.Text()))
	}
	return lines, words, sc.Err()
}

func main() {
	text := "Go is simple\nand Go is fast\n"
	fmt.Println(wordCount(strings.NewReader(text)))
}
```
```output
2 7 <nil>
```

## JSON

`encoding/json` converts between Go values and JSON. **Struct tags** such as `` `json:"name"` `` choose the JSON key; `omitempty` leaves out zero values. Only exported (capitalised) fields are encoded. `json.Unmarshal` fills a struct and ignores unknown keys; errors report bad syntax or types.

```go run
package main

import (
	"encoding/json"
	"fmt"
)

type Book struct {
	Title string   `json:"title"`
	Year  int      `json:"year"`
	Tags  []string `json:"tags,omitempty"`
	notes string   // unexported: never encoded
}

func main() {
	b := Book{Title: "Laskar Pelangi", Year: 2005, notes: "private"}
	out, _ := json.Marshal(b)
	fmt.Println(string(out))
	pretty, _ := json.MarshalIndent([]Book{b}, "", "  ")
	fmt.Println(string(pretty))

	var books []Book
	err := json.Unmarshal([]byte(`[{"title":"Bumi","year":2014,"tags":["novel"],"extra":1}]`), &books)
	fmt.Printf("%+v %v\n", books, err)

	var bad Book
	fmt.Println(json.Unmarshal([]byte(`{"title":"X","year":"2014"}`), &bad))
}
```
```output
{"title":"Laskar Pelangi","year":2005}
[
  {
    "title": "Laskar Pelangi",
    "year": 2005
  }
]
[{Title:Bumi Year:2014 Tags:[novel] notes:}] <nil>
json: cannot unmarshal string into Go struct field Book.year of type int
```

## CSV

`encoding/csv` reads records as `[]string` and handles quoted fields with commas inside, which a plain `strings.Split` gets wrong. Convert each field yourself and report the line of bad rows.

```go run
package main

import (
	"encoding/csv"
	"fmt"
	"strconv"
	"strings"
)

func main() {
	data := `item,qty,price
tea,3,5000
"cake, chocolate",1,18000
rice,two,12000
`
	r := csv.NewReader(strings.NewReader(data))
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	revenue := 0
	for i, rec := range records[1:] {
		qty, err1 := strconv.Atoi(rec[1])
		price, err2 := strconv.Atoi(rec[2])
		if err1 != nil || err2 != nil {
			fmt.Printf("line %d: bad number in %q\n", i+2, rec)
			continue
		}
		fmt.Printf("%-18s %6d\n", rec[0], qty*price)
		revenue += qty * price
	}
	fmt.Println("revenue", revenue)
}
```
```output
tea                 15000
cake, chocolate     18000
line 4: bad number in ["rice" "two" "12000"]
revenue 33000
```

<!-- quiz -->
1. Why is `defer f.Close()` written right after `os.Open` succeeds?
   - [ ] Close must be first
   - [x] So the file is closed however the function returns
   - [ ] It opens the file
   > Deferred calls run on every return path.
2. What does `json:"tags,omitempty"` do?
   - [x] Names the key `tags` and leaves it out when empty
   - [ ] Makes the field required
   - [ ] Encrypts the field
   > Tags control the JSON form.
3. Which fields does `json.Marshal` encode?
   - [ ] All fields
   - [x] Only exported (capitalised) fields
   - [ ] Only tagged fields
   > Unexported fields are invisible to other packages, including encoding/json.
4. Why accept an `io.Reader` instead of a file name?
   - [ ] Files are slow
   - [x] The same code then works for files, stdin, network data and test strings
   - [ ] Readers are required by Go
   > It also makes testing easy.
<!-- /quiz -->
