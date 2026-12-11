---
title: Exam: Files and data formats
---

<!-- quiz -->
1. Why write `defer f.Close()` after opening?
   - [ ] To open it
   - [x] To close it on every return path
   - [ ] It is optional style
   > Deferred calls run however the function returns.
2. Which fields does `json.Marshal` include?
   - [ ] All
   - [x] Exported ones
   - [ ] Tagged ones only
   > Lower-case fields are skipped.
3. Why use `encoding/csv` instead of `strings.Split`?
   - [ ] It is shorter
   - [x] It handles quoted fields containing commas
   - [ ] It sorts rows
   > Real CSV has quoting rules.
<!-- /quiz -->

<!-- task -->
## Validate JSON records

The input is a JSON array of objects with `name` and `score`. Decode it into `[]Entry` (use `*int` for score so a missing score is `nil`). Print `<name>: <score>` for entries with a non-empty name and a score from 0 to 100, then `<k> valid, <r> rejected`. On a decoding error print `invalid input`.

```go starter
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
)

type Entry struct {
	// your code here
}

func main() {
	data, _ := io.ReadAll(os.Stdin)
	var entries []Entry
	if err := json.Unmarshal(data, &entries); err != nil {
		fmt.Println("invalid input")
		return
	}
	fmt.Println(len(entries), "valid, 0 rejected")
}
```

```go solution
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
)

type Entry struct {
	Name  string `json:"name"`
	Score *int   `json:"score"`
}

func main() {
	data, _ := io.ReadAll(os.Stdin)
	var entries []Entry
	if err := json.Unmarshal(data, &entries); err != nil {
		fmt.Println("invalid input")
		return
	}
	valid := 0
	for _, e := range entries {
		if e.Name == "" || e.Score == nil || *e.Score < 0 || *e.Score > 100 {
			continue
		}
		fmt.Printf("%s: %d\n", e.Name, *e.Score)
		valid++
	}
	fmt.Printf("%d valid, %d rejected\n", valid, len(entries)-valid)
}
```

```tests
in:
[{"name":"Ana","score":90},{"name":"Budi"},{"name":"Cici","score":101}]
out:
Ana: 90
1 valid, 2 rejected
---
in:
{"name":"Ana"}
out:
invalid input
---
in:
[{"name":"","score":5},{"name":"X","score":0}]
out:
X: 0
1 valid, 1 rejected
```

<!-- explain -->
**Theory.** `json.Unmarshal` checks types: an object where an array is expected is an error. A plain `int` cannot tell "missing" from 0, but a `*int` stays `nil` when the key is absent.

**Practice.** Struct tags map JSON keys to exported fields. `io.ReadAll(os.Stdin)` reads the whole input. Dereference with `*e.Score` only after checking for `nil`.
<!-- /task -->

<!-- task -->
## CSV totals

The input is CSV with the header `item,qty,price`; items may be quoted and contain commas. Skip rows whose qty or price is not a whole number, printing `skip line <n>` (1-based input line). Then print `item,total` rows as CSV (using `csv.Writer`, so commas are quoted), sorted by total descending.

```go starter
package main

import (
	"encoding/csv"
	"fmt"
	"os"
)

func main() {
	r := csv.NewReader(os.Stdin)
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	// your code here
	fmt.Println(len(records))
}
```

```go solution
package main

import (
	"cmp"
	"encoding/csv"
	"fmt"
	"os"
	"slices"
	"strconv"
)

type row struct {
	item  string
	total int
}

func main() {
	r := csv.NewReader(os.Stdin)
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	var rows []row
	for i, rec := range records[1:] {
		qty, err1 := strconv.Atoi(rec[1])
		price, err2 := strconv.Atoi(rec[2])
		if err1 != nil || err2 != nil {
			fmt.Println("skip line", i+2)
			continue
		}
		rows = append(rows, row{rec[0], qty * price})
	}
	slices.SortStableFunc(rows, func(a, b row) int { return cmp.Compare(b.total, a.total) })
	w := csv.NewWriter(os.Stdout)
	for _, r := range rows {
		w.Write([]string{r.item, strconv.Itoa(r.total)})
	}
	w.Flush()
}
```

```tests
in:
item,qty,price
tea,2,5000
"cake, chocolate",1,18000
out:
"cake, chocolate",18000
tea,10000
---
in:
item,qty,price
rice,x,12000
salt,3,1000
out:
skip line 2
salt,3000
---
in:
item,qty,price
out:

```

<!-- explain -->
**Theory.** `encoding/csv` reads quoted fields correctly and `csv.Writer` quotes fields that need it on the way out, so the output stays valid CSV. `Flush` must be called, because the writer buffers.

**Practice.** Skip the header with `records[1:]` and add 2 to the index for the human line number. `SortStableFunc` keeps equal totals in input order.
<!-- /task -->
