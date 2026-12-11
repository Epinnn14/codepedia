---
title: Interface dan generic
level: intermediate
minutes: 30
summary: Interface implisit, interface kecil dari pustaka standar, any, type assertion dan type switch, fungsi dan tipe generic, serta batasan (constraint).
---

## Interface implisit

Interface mendaftar signature method. Sebuah tipe **memenuhi** interface cukup dengan memiliki method-method itu; tidak ada kata kunci `implements`. Ini memungkinkanmu mendefinisikan interface di tempat ia dipakai, bahkan untuk tipe yang ditulis orang lain, jauh setelah tipe itu ditulis.

```go run
package main

import (
	"fmt"
	"math"
)

type Shape interface {
	Area() float64
	Perimeter() float64
}

type Rect struct{ W, H float64 }
type Circle struct{ R float64 }

func (r Rect) Area() float64        { return r.W * r.H }
func (r Rect) Perimeter() float64   { return 2 * (r.W + r.H) }
func (c Circle) Area() float64      { return math.Pi * c.R * c.R }
func (c Circle) Perimeter() float64 { return 2 * math.Pi * c.R }

func describe(s Shape) string {
	return fmt.Sprintf("%T area %.2f perimeter %.2f", s, s.Area(), s.Perimeter())
}

func main() {
	shapes := []Shape{Rect{2, 3}, Circle{1}}
	total := 0.0
	for _, s := range shapes {
		fmt.Println(describe(s))
		total += s.Area()
	}
	fmt.Printf("total %.2f\n", total)
}
```
```output
main.Rect area 6.00 perimeter 10.00
main.Circle area 3.14 perimeter 6.28
total 9.14
```

## Interface kecil

Pustaka standar dibangun di atas interface yang sangat kecil: `fmt.Stringer` (`String() string`), `error` (`Error() string`), `io.Reader` (`Read([]byte) (int, error)`), dan `io.Writer`. Apa pun yang membaca byte, file, koneksi jaringan, atau string, adalah `io.Reader`, sehingga satu fungsi bisa memproses semuanya. Pepatah Go: *semakin besar interface-nya, semakin lemah abstraksinya*.

```go run stdin="one\ntwo\n"
package main

import (
	"bufio"
	"fmt"
	"io"
	"os"
	"strings"
)

func countLines(r io.Reader) int {
	sc := bufio.NewScanner(r)
	n := 0
	for sc.Scan() {
		n++
	}
	return n
}

func main() {
	fmt.Println(countLines(strings.NewReader("a\nb\nc\n")))
	fmt.Println(countLines(os.Stdin))
	fmt.Fprintln(os.Stdout, "Fprintln works with any io.Writer")
}
```
```output
3
2
Fprintln works with any io.Writer
```

## any, type assertion, dan type switch

`any` (interface kosong `interface{}`) menampung nilai bertipe apa saja. Untuk mendapatkan kembali nilai konkretnya, pakai **type assertion** `v, ok := x.(string)` atau **type switch**, yang memeriksa beberapa tipe bergiliran.

```go run
package main

import "fmt"

func describe(v any) string {
	switch x := v.(type) {
	case nil:
		return "nothing"
	case int:
		return fmt.Sprintf("int %d, doubled %d", x, x*2)
	case string:
		return fmt.Sprintf("string %q of length %d", x, len(x))
	case fmt.Stringer:
		return "a Stringer: " + x.String()
	default:
		return fmt.Sprintf("something else: %T", x)
	}
}

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func main() {
	for _, v := range []any{42, "hai", Money(500), 3.5, nil} {
		fmt.Println(describe(v))
	}
	var x any = "text"
	n, ok := x.(int)
	fmt.Println(n, ok)
}
```
```output
int 42, doubled 84
string "hai" of length 3
a Stringer: Rp500
something else: float64
nothing
0 false
```

Assertion dengan dua nilai tidak pernah panic; `x.(int)` tanpa `ok` akan panic ketika `x` bukan `int`.

## Generic

Sejak Go 1.18, fungsi dan tipe bisa menerima **parameter tipe** di dalam kurung siku. **Constraint** menyatakan apa yang harus didukung tipe itu: `any` untuk apa saja, `comparable` untuk tipe yang bisa dipakai dengan `==`, `cmp.Ordered` untuk tipe yang punya `<`. Constraint juga bisa berupa union seperti `~int | ~float64`.

```go run
package main

import (
	"cmp"
	"fmt"
)

func Max[T cmp.Ordered](values ...T) T {
	best := values[0]
	for _, v := range values[1:] {
		if v > best {
			best = v
		}
	}
	return best
}

type Number interface {
	~int | ~int64 | ~float64
}

func Sum[T Number](values []T) T {
	var total T
	for _, v := range values {
		total += v
	}
	return total
}

func Index[T comparable](values []T, target T) int {
	for i, v := range values {
		if v == target {
			return i
		}
	}
	return -1
}

func main() {
	fmt.Println(Max(3, 9, 4), Max("kiwi", "apple"), Max(2.5, 1.5))
	fmt.Println(Sum([]int{1, 2, 3}), Sum([]float64{0.5, 0.25}))
	fmt.Println(Index([]string{"a", "b"}, "b"), Index([]int{1}, 7))
}
```
```output
9 kiwi 2.5
6 0.75
1 -1
```

## Tipe generic

Tipe juga bisa menerima parameter tipe. `Stack[T]` di bawah bekerja untuk tipe elemen apa pun, dan compiler memeriksa bahwa kamu hanya mendorong nilai `T`.

```go run
package main

import "fmt"

type Stack[T any] struct {
	items []T
}

func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

func (s *Stack[T]) Pop() (T, bool) {
	var zero T
	if len(s.items) == 0 {
		return zero, false
	}
	v := s.items[len(s.items)-1]
	s.items = s.items[:len(s.items)-1]
	return v, true
}

type Pair[K comparable, V any] struct {
	Key K
	Val V
}

func main() {
	var s Stack[string]
	s.Push("a")
	s.Push("b")
	v, ok := s.Pop()
	fmt.Println(v, ok, len(s.items))
	p := Pair[string, int]{"age", 30}
	fmt.Printf("%+v\n", p)
}
```
```output
b true 1
{Key:age Val:30}
```

`var zero T` memberikan nilai nol dari apa pun `T` itu, cara idiomatik untuk mengembalikan "tidak ada" dari fungsi generic, bersama flag `ok`.

<!-- quiz -->
1. Bagaimana sebuah tipe menyatakan bahwa ia mengimplementasikan interface?
   - [ ] Dengan `implements`
   - [x] Tidak perlu; memiliki method-nya sudah cukup
   - [ ] Dengan komentar
   > Interface dipenuhi secara implisit.
2. Apa yang dilakukan `v, ok := x.(string)` ketika `x` berisi int?
   - [ ] Panic
   - [x] Mengatur `ok` menjadi false dan `v` menjadi ""
   - [ ] Mengonversi int-nya
   > Bentuk dua nilai tidak pernah panic.
3. Constraint mana yang mengizinkan `<` pada parameter tipe?
   - [ ] `any`
   - [ ] `comparable`
   - [x] `cmp.Ordered`
   > `comparable` hanya mengizinkan `==` dan `!=`.
4. Mengapa `io.Reader` begitu berguna?
   - [ ] Cepat
   - [x] Method tunggalnya memungkinkan file, jaringan, dan string ditangani kode yang sama
   - [ ] Ia generic
   > Interface kecil mudah dipenuhi.
<!-- /quiz -->
