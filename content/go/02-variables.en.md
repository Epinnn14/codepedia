---
title: Variables, values and types
level: beginner
minutes: 20
summary: var and :=, zero values, the basic types, constants and iota, explicit conversions, and strconv for turning text into numbers.
---

## Declaring variables

`var name type = value` declares a variable. Inside functions the short form `name := value` is more common: the type is inferred from the value. A variable declared without a value gets its type's **zero value**: `0`, `""`, `false`, or `nil` for pointers, slices, maps and similar. There is no "uninitialised" state.

```go run
package main

import "fmt"

func main() {
	var city string = "Bandung"
	count := 3 // inferred int
	var price float64
	var ok bool
	var name string
	count = count + 1
	fmt.Println(city, count, price, ok, len(name))
	a, b := 1, 2
	a, b = b, a // swap
	fmt.Println(a, b)
}
```
```output
Bandung 4 0 false 0
2 1
```

## The basic types

| Type | Holds |
| --- | --- |
| `int`, `int8` … `int64` | signed whole numbers (`int` is 64 bits on modern machines) |
| `uint`, `uint8` (`byte`) … `uint64` | unsigned whole numbers |
| `float64`, `float32` | numbers with a fraction |
| `string` | text, as UTF-8 bytes |
| `rune` | one Unicode code point (an `int32`) |
| `bool` | `true` or `false` |

`%T` in `fmt.Printf` prints a value's type, and `%v` its value.

```go run
package main

import "fmt"

func main() {
	age := 25
	price := 4.5
	initial := 'S'
	var small int8 = 127
	fmt.Printf("%v %T\n", age, age)
	fmt.Printf("%v %T\n", price, price)
	fmt.Printf("%v %c %T\n", initial, initial, initial)
	small++
	fmt.Println(small) // wraps around
}
```
```output
25 int
4.5 float64
83 S int32
-128
```

`int8` holds -128 to 127; adding one to 127 silently wraps around to -128. Choose `int` unless you have a reason for a fixed size.

## Constants and iota

`const` values are fixed at compile time. Untyped constants such as `const Pi = 3.14159` fit wherever they are used. Inside a `const` block, `iota` counts 0, 1, 2 …, the usual way to make enumerations.

```go run
package main

import "fmt"

type Weekday int

const (
	Sunday Weekday = iota
	Monday
	Tuesday
)

const (
	KB = 1 << (10 * (iota + 1))
	MB
	GB
)

func main() {
	const taxRate = 0.11
	fmt.Println(Sunday, Monday, Tuesday)
	fmt.Println(KB, MB, GB)
	fmt.Println(150000 * taxRate)
}
```
```output
0 1 2
1024 1048576 1073741824
16500
```

## Conversions

Go never converts between types silently, not even from `int` to `float64`. Write the conversion as `T(value)`. Converting a float to an integer cuts off the fraction.

```go run
package main

import "fmt"

func main() {
	items := 3
	price := 12500.0
	total := price * float64(items)
	f := 7.9
	fmt.Println(total, int(f), float64(7)/2)
}
```
```output
37500 7 3.5
```

Forgetting the conversion is a compile error that names both types:

```go run
package main

import "fmt"

func main() {
	items := 3
	price := 12500.0
	fmt.Println(price * items)
}
```
```output
main.go:8:14: invalid operation: price * items (mismatched types float64 and int)
```

## Text to numbers: strconv

Converting a `string` to a number can fail, so `strconv.Atoi` and `strconv.ParseFloat` return **two** values: the number and an `error`. Check the error before using the number; lesson 13 covers errors in depth.

```go run
package main

import (
	"fmt"
	"strconv"
)

func main() {
	n, err := strconv.Atoi("42")
	fmt.Println(n+1, err)

	_, err = strconv.Atoi("4x2")
	fmt.Println(err)

	x, _ := strconv.ParseFloat("3.5", 64)
	s := strconv.Itoa(99) + "!"
	fmt.Println(x*2, s, fmt.Sprint(12.5))
}
```
```output
43 <nil>
strconv.Atoi: parsing "4x2": invalid syntax
7 99! 12.5
```

The blank identifier `_` discards a value you do not need, which keeps the "unused variable" rule happy.

<!-- quiz -->
1. What value does `var n int` hold before any assignment?
   - [ ] Nothing, it is uninitialised
   - [x] `0`, the zero value
   - [ ] `nil`
   > Every type has a zero value.
2. Which compiles: `price * items` with `price float64` and `items int`?
   - [ ] As written
   - [x] `price * float64(items)`
   - [ ] Neither
   > Go has no implicit numeric conversion.
3. What does `strconv.Atoi` return?
   - [ ] An int
   - [x] An int and an error
   - [ ] A string
   > Check the error before trusting the number.
4. What does `iota` do in a `const` block?
   - [x] Counts 0, 1, 2 … for each constant
   - [ ] Generates random numbers
   - [ ] Marks a constant as private
   > Each line of the block repeats the last expression with the next iota.
<!-- /quiz -->
