---
title: Gaya fungsional dan iterator
level: advanced
minutes: 25
summary: Fungsi sebagai argumen, Map, Filter, dan Reduce yang generic, mengurutkan dengan fungsi pembanding, serta iterator dengan iter.Seq dan range-over-func.
---

## Fungsi sebagai balok penyusun

Go bukan bahasa fungsional, tetapi fungsi adalah nilai dan generic membuat helper kecil yang bisa dipakai ulang menjadi mudah. Gaya Go tetap lebih menyukai loop `for` biasa ketika itu lebih jelas; pakai helper ketika bentuk yang sama berulang.

<!-- diagram: pipeline -->

```go run
package main

import "fmt"

func Map[T, U any](xs []T, f func(T) U) []U {
	out := make([]U, 0, len(xs))
	for _, x := range xs {
		out = append(out, f(x))
	}
	return out
}

func Filter[T any](xs []T, keep func(T) bool) []T {
	var out []T
	for _, x := range xs {
		if keep(x) {
			out = append(out, x)
		}
	}
	return out
}

func Reduce[T, A any](xs []T, start A, f func(A, T) A) A {
	acc := start
	for _, x := range xs {
		acc = f(acc, x)
	}
	return acc
}

type Order struct {
	Customer string
	Total    int
	Paid     bool
}

func main() {
	orders := []Order{{"Ana", 120000, true}, {"Budi", 45000, false}, {"Cici", 200000, true}}
	paid := Filter(orders, func(o Order) bool { return o.Paid })
	totals := Map(paid, func(o Order) int { return o.Total })
	revenue := Reduce(totals, 0, func(sum, t int) int { return sum + t })
	fmt.Println(totals, revenue)
	fmt.Println(Map([]int{1, 2, 3}, func(n int) string { return fmt.Sprint(n * n) }))
}
```
```output
[120000 200000] 320000
[1 4 9]
```

## Mengurutkan dengan fungsi pembanding

`slices.SortFunc` dan `slices.SortStableFunc` menerima fungsi yang mengembalikan negatif, nol, atau positif. `cmp.Compare` dan `cmp.Or` membangun urutan dengan beberapa kunci; `strings.Compare` melakukan hal yang sama untuk string.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Student struct {
	Name  string
	Score int
}

func main() {
	students := []Student{{"Budi", 80}, {"Ana", 92}, {"Cici", 80}, {"Dedi", 70}}
	slices.SortFunc(students, func(a, b Student) int {
		return cmp.Or(cmp.Compare(b.Score, a.Score), cmp.Compare(a.Name, b.Name))
	})
	fmt.Println(students)
	i := slices.IndexFunc(students, func(s Student) bool { return s.Score < 75 })
	fmt.Println("first below 75:", students[i].Name)
}
```
```output
[{Ana 92} {Budi 80} {Cici 80} {Dedi 70}]
first below 75: Dedi
```

## Iterator

Sejak Go 1.23, fungsi bertipe `iter.Seq[V]` (`func(yield func(V) bool)`) bisa dipakai langsung di `for … range`. Iterator memanggil `yield` untuk setiap nilai dan berhenti ketika `yield` mengembalikan `false` (loop-nya bertemu `break`). Nilai diproduksi satu per satu, sehingga barisannya bisa tanpa akhir. Pustaka standar mengembalikan iterator dari `maps.Keys`, `slices.Values`, `strings.SplitSeq`, dan lainnya.

```go run
package main

import (
	"fmt"
	"iter"
	"slices"
)

func Fibonacci() iter.Seq[int] {
	return func(yield func(int) bool) {
		a, b := 0, 1
		for {
			if !yield(a) {
				return
			}
			a, b = b, a+b
		}
	}
}

func Take[V any](seq iter.Seq[V], n int) iter.Seq[V] {
	return func(yield func(V) bool) {
		if n <= 0 {
			return
		}
		i := 0
		for v := range seq {
			if !yield(v) {
				return
			}
			i++
			if i == n {
				return
			}
		}
	}
}

func main() {
	for f := range Fibonacci() {
		if f > 50 {
			break
		}
		fmt.Print(f, " ")
	}
	fmt.Println()
	fmt.Println(slices.Collect(Take(Fibonacci(), 10)))
}
```
```output
0 1 1 2 3 5 8 13 21 34 
[0 1 1 2 3 5 8 13 21 34]
```

`slices.Collect` mengubah `iter.Seq` apa pun menjadi slice. `iter.Seq2[K, V]` menghasilkan pasangan, seperti `for k, v := range`.

```go run
package main

import (
	"fmt"
	"iter"
	"strings"
)

func Enumerate[V any](xs []V) iter.Seq2[int, V] {
	return func(yield func(int, V) bool) {
		for i, x := range xs {
			if !yield(i+1, x) {
				return
			}
		}
	}
}

func main() {
	for n, word := range Enumerate([]string{"go", "is", "fun"}) {
		fmt.Println(n, word)
	}
	for part := range strings.SplitSeq("a,b,c", ",") {
		fmt.Print("[", part, "]")
	}
	fmt.Println()
}
```
```output
1 go
2 is
3 fun
[a][b][c]
```

<!-- quiz -->
1. Apa yang dimungkinkan `Map[T, U any]` yang generic?
   - [x] Mengubah slice bertipe apa pun menjadi slice bertipe lain
   - [ ] Membuat map
   - [ ] Mengurutkan nilai
   > T adalah tipe elemen input, U outputnya.
2. Apa yang dikembalikan `cmp.Or(a, b)`?
   - [ ] `a || b`
   - [x] Argumen pertama yang bukan nol
   - [ ] Nilai yang lebih besar
   > Ideal untuk "urutkan menurut ini, lalu itu".
3. Kapan `iter.Seq` berhenti menghasilkan nilai?
   - [ ] Tidak pernah
   - [x] Ketika `yield` mengembalikan false atau iterator-nya kembali
   - [ ] Setelah 100 nilai
   > `break` di loop membuat `yield` mengembalikan false.
4. Mana yang mengubah iterator menjadi slice?
   - [x] `slices.Collect`
   - [ ] `append`
   - [ ] `make`
   > `slices.Sorted` mengumpulkan dan mengurutkan.
<!-- /quiz -->
