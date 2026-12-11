---
title: Errors and exceptions
level: intermediate
minutes: 25
summary: Errors as ordinary values, errors.New and fmt.Errorf, wrapping with %w, errors.Is and errors.As, custom error types, and panic and recover for the truly exceptional.
---

## Errors are values

Go has no exceptions for ordinary failures. A function that can fail returns an `error` as its last result; `nil` means success. The caller checks it right away. This makes every failure point visible in the code, at the cost of the familiar `if err != nil` lines.

<!-- diagram: exception-flow -->

```go run
package main

import (
	"errors"
	"fmt"
	"strconv"
)

func parseAge(text string) (int, error) {
	n, err := strconv.Atoi(text)
	if err != nil {
		return 0, fmt.Errorf("age %q: %w", text, err)
	}
	if n < 0 || n > 150 {
		return 0, errors.New("age out of range")
	}
	return n, nil
}

func main() {
	for _, t := range []string{"42", "abc", "200"} {
		age, err := parseAge(t)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Println("age", age)
	}
}
```
```output
age 42
error: age "abc": strconv.Atoi: parsing "abc": invalid syntax
error: age out of range
```

## Wrapping, errors.Is and errors.As

`fmt.Errorf("context: %w", err)` **wraps** an error: the message gains context while the original stays inside. `errors.Is(err, target)` looks through the wrapping for a specific error value (a **sentinel** such as `fs.ErrNotExist`), and `errors.As(err, &target)` finds an error of a specific type and fills `target` with it.

```go run
package main

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
)

var ErrEmpty = errors.New("config is empty")

func loadConfig(path string) ([]byte, error) {
	data, err := os.ReadFile(path)
	if err != nil {
		return nil, fmt.Errorf("load config: %w", err)
	}
	if len(data) == 0 {
		return nil, ErrEmpty
	}
	return data, nil
}

func main() {
	_, err := loadConfig("settings.json")
	fmt.Println(err)
	fmt.Println(errors.Is(err, fs.ErrNotExist), errors.Is(err, ErrEmpty))

	var pathErr *fs.PathError
	if errors.As(err, &pathErr) {
		fmt.Println("operation:", pathErr.Op, "path:", pathErr.Path)
	}
}
```
```output
load config: open settings.json: No such file or directory
true false
operation: open path: settings.json
```

Never compare error **messages** as strings; compare with `errors.Is` or inspect with `errors.As`, which keep working when someone adds more context.

## Custom error types

Any type with an `Error() string` method is an `error`. A struct lets the error carry data the caller can use, such as which field failed.

```go run
package main

import (
	"errors"
	"fmt"
)

type ValidationError struct {
	Field string
	Msg   string
}

func (e *ValidationError) Error() string {
	return e.Field + ": " + e.Msg
}

type Signup struct {
	Email string
	Age   int
}

func validate(s Signup) error {
	if s.Email == "" {
		return &ValidationError{"email", "is required"}
	}
	if s.Age < 13 {
		return &ValidationError{"age", fmt.Sprintf("must be at least 13, got %d", s.Age)}
	}
	return nil
}

func main() {
	for _, s := range []Signup{{"ana@example.com", 20}, {"", 30}, {"b@example.com", 9}} {
		err := validate(s)
		var ve *ValidationError
		switch {
		case err == nil:
			fmt.Println("ok", s.Email)
		case errors.As(err, &ve):
			fmt.Printf("invalid %s (%v)\n", ve.Field, err)
		}
	}
}
```
```output
ok ana@example.com
invalid email (email: is required)
invalid age (age: must be at least 13, got 9)
```

## panic and recover

`panic` is for situations that should never happen (a programming bug, a broken invariant), not for expected failures. It unwinds the stack running deferred calls. A deferred function can call `recover()` to stop the panic and turn it into an error, which servers use so one bad request does not crash the whole program.

```go run
package main

import "fmt"

func safeDivide(a, b int) (result int, err error) {
	defer func() {
		if r := recover(); r != nil {
			err = fmt.Errorf("recovered: %v", r)
		}
	}()
	return a / b, nil
}

func main() {
	fmt.Println(safeDivide(10, 2))
	fmt.Println(safeDivide(1, 0))
	fmt.Println("still running")
}
```
```output
5 <nil>
0 recovered: runtime error: integer divide by zero
still running
```

The named result `err` lets the deferred function change what `safeDivide` returns. Reach for this pattern at boundaries (a request handler, a worker); inside ordinary code, return errors.

<!-- quiz -->
1. How does a Go function usually report failure?
   - [ ] By throwing an exception
   - [x] By returning an `error` as its last result
   - [ ] By printing a message
   > `nil` means success.
2. What does `%w` in `fmt.Errorf` do?
   - [ ] Prints a warning
   - [x] Wraps the error so `errors.Is`/`As` can still find it
   - [ ] Formats a width
   > `%v` would only copy the text.
3. How should you check for "file not found"?
   - [ ] `strings.Contains(err.Error(), "no such file")`
   - [x] `errors.Is(err, fs.ErrNotExist)`
   - [ ] `err == "not found"`
   > Messages can change; sentinel values do not.
4. When is `panic` appropriate?
   - [ ] For invalid user input
   - [x] For bugs and broken invariants that should never happen
   - [ ] For every error
   > Expected failures are returned as errors.
<!-- /quiz -->
