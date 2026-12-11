---
title: Ujian: Interface dan generic
---

<!-- quiz -->
1. Apa yang dibutuhkan sebuah tipe untuk memenuhi `fmt.Stringer`?
   - [ ] `implements fmt.Stringer`
   - [x] Method `String() string`
   - [ ] Field `Name`
   > Interface dipenuhi secara implisit.
2. Constraint mana yang mengizinkan `==` pada parameter tipe T?
   - [ ] `any`
   - [x] `comparable`
   - [ ] `fmt.Stringer`
   > `cmp.Ordered` juga mengizinkan `<`.
3. Apa yang dilakukan `x.(int)` ketika x berisi string?
   - [ ] Mengembalikan 0
   - [x] Panic
   - [ ] Mengonversinya
   > Pakai `v, ok := x.(int)` untuk menghindari panic.
<!-- /quiz -->

<!-- task -->
## Stack generic

Implementasikan `type Stack[T any] struct` dengan `Push(T)`, `Pop() (T, bool)`, `Peek() (T, bool)`, dan `Len() int`. Perintah: `push x`, `pop`, `peek`, `size`. Cetak hasil setiap perintah kecuali `push`; cetak `empty` ketika pop atau peek tidak menemukan apa pun.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Stack[T any] struct {
	// tulis kodemu di sini
}

func (s *Stack[T]) Push(v T) {}

func (s *Stack[T]) Pop() (T, bool) {
	var zero T
	return zero, false
}

func (s *Stack[T]) Peek() (T, bool) {
	var zero T
	return zero, false
}

func (s *Stack[T]) Len() int { return 0 }

func main() {
	var s Stack[string]
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		cmd, arg, _ := strings.Cut(sc.Text(), " ")
		switch cmd {
		case "push":
			s.Push(arg)
		case "pop", "peek":
			var v string
			var ok bool
			if cmd == "pop" {
				v, ok = s.Pop()
			} else {
				v, ok = s.Peek()
			}
			if !ok {
				v = "empty"
			}
			fmt.Println(v)
		case "size":
			fmt.Println(s.Len())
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
	"strings"
)

type Stack[T any] struct {
	items []T
}

func (s *Stack[T]) Push(v T) { s.items = append(s.items, v) }

func (s *Stack[T]) Pop() (T, bool) {
	v, ok := s.Peek()
	if ok {
		s.items = s.items[:len(s.items)-1]
	}
	return v, ok
}

func (s *Stack[T]) Peek() (T, bool) {
	var zero T
	if len(s.items) == 0 {
		return zero, false
	}
	return s.items[len(s.items)-1], true
}

func (s *Stack[T]) Len() int { return len(s.items) }

func main() {
	var s Stack[string]
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		cmd, arg, _ := strings.Cut(sc.Text(), " ")
		switch cmd {
		case "push":
			s.Push(arg)
		case "pop", "peek":
			var v string
			var ok bool
			if cmd == "pop" {
				v, ok = s.Pop()
			} else {
				v, ok = s.Peek()
			}
			if !ok {
				v = "empty"
			}
			fmt.Println(v)
		case "size":
			fmt.Println(s.Len())
		}
	}
}
```

```tests
in:
push a
push b
peek
pop
size
out:
b
b
1
---
in:
pop
peek
size
out:
empty
empty
0
---
in:
push x
pop
pop
out:
x
empty
```

<!-- explain -->
**Teori.** `Stack[T]` ditulis sekali untuk setiap tipe elemen; `var zero T` menyediakan "tidak ada nilai" untuk apa pun `T` itu, berpasangan dengan flag `ok`. `Stack` bernilai nol (slice nil) siap dipakai.

**Praktik.** Implementasikan `Pop` dengan `Peek` agar pemeriksaan kosong hanya ada di satu tempat. Receiver pointer dibutuhkan karena `Push` dan `Pop` mengubah slice-nya.
<!-- /task -->

<!-- task -->
## Jelaskan apa saja

Tulis `describe(v any) string` dengan type switch: `int` → `int <v> (even|odd)`, `string` → `string "<v>" (<n> runes)`, `bool` → `bool <v>`, sebuah `fmt.Stringer` → `stringer <String()>`, `nil` → `nil`, lainnya → `other <tipe>` (dengan `%T`). `parse` yang sudah disediakan mengubah setiap baris input menjadi nilai dengan tipe yang sesuai.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
)

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func describe(v any) string {
	// tulis kodemu di sini
	return "other"
}

func parse(s string) any {
	if s == "nil" {
		return nil
	}
	if s == "true" || s == "false" {
		return s == "true"
	}
	if len(s) > 2 && s[:2] == "Rp" {
		n, _ := strconv.Atoi(s[2:])
		return Money(n)
	}
	if n, err := strconv.Atoi(s); err == nil {
		return n
	}
	if f, err := strconv.ParseFloat(s, 64); err == nil {
		return f
	}
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(parse(sc.Text())))
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"unicode/utf8"
)

type Money int

func (m Money) String() string { return fmt.Sprintf("Rp%d", int(m)) }

func describe(v any) string {
	switch x := v.(type) {
	case nil:
		return "nil"
	case int:
		parity := "even"
		if x%2 != 0 {
			parity = "odd"
		}
		return fmt.Sprintf("int %d (%s)", x, parity)
	case string:
		return fmt.Sprintf("string %q (%d runes)", x, utf8.RuneCountInString(x))
	case bool:
		return fmt.Sprintf("bool %t", x)
	case fmt.Stringer:
		return "stringer " + x.String()
	default:
		return fmt.Sprintf("other %T", x)
	}
}

func parse(s string) any {
	if s == "nil" {
		return nil
	}
	if s == "true" || s == "false" {
		return s == "true"
	}
	if len(s) > 2 && s[:2] == "Rp" {
		n, _ := strconv.Atoi(s[2:])
		return Money(n)
	}
	if n, err := strconv.Atoi(s); err == nil {
		return n
	}
	if f, err := strconv.ParseFloat(s, 64); err == nil {
		return f
	}
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(parse(sc.Text())))
	}
}
```

```tests
in:
42
out:
int 42 (even)
---
in:
-7
hai
true
out:
int -7 (odd)
string "hai" (3 runes)
bool true
---
in:
Rp500
nil
2.5
café
out:
stringer Rp500
nil
other float64
string "café" (4 runes)
```

<!-- explain -->
**Teori.** Type switch `switch x := v.(type)` memeriksa tipe dinamis dari nilai `any`; di dalam setiap case `x` sudah bertipe itu. Case berupa interface seperti `fmt.Stringer` cocok dengan tipe apa pun yang punya method yang tepat.

**Praktik.** Urutan hanya penting di antara case yang tumpang tindih; `Money` bukan `int` (ia tipe bernama tersendiri), jadi ia jatuh ke case `Stringer`. `%T` mencetak nama tipe untuk case bawaan.
<!-- /task -->
