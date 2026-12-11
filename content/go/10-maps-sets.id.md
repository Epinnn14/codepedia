---
title: Map, dictionary, dan set
level: intermediate
minutes: 20
summary: map[K]V, idiom comma-ok, delete, menghitung dan mengelompokkan, iterasi dengan urutan stabil, dan set sebagai map.
---

## Map

`map[string]int` memetakan kunci string ke nilai int. Buat dengan literal atau `make`. Membaca kunci yang tidak ada mengembalikan **nilai nol** dari tipe nilainya, yang sering kali memang kamu inginkan untuk penghitung. Untuk membedakan "tidak ada" dari "nol", pakai bentuk **comma-ok**: `v, ok := m[kunci]`.

<!-- diagram: hash-buckets -->

```go run
package main

import "fmt"

func main() {
	stock := map[string]int{"rice": 25, "salt": 4}
	stock["coffee"] = 7
	stock["salt"]--
	fmt.Println(stock, len(stock))

	fmt.Println(stock["tea"])
	if qty, ok := stock["tea"]; !ok {
		fmt.Println("no tea in stock", qty)
	}
	delete(stock, "rice")
	fmt.Println(stock)

	prices := make(map[string]float64)
	prices["tea"] = 4.5
	fmt.Println(prices)
}
```
```output
map[coffee:7 rice:25 salt:3] 3
0
no tea in stock 0
map[coffee:7 salt:3]
map[tea:4.5]
```

`fmt` mencetak map dengan kunci terurut, sehingga outputnya stabil. Map `nil` (dideklarasikan dengan `var m map[string]int` dan tidak pernah dibuat) bisa dibaca tetapi panic ketika ditulisi; selalu buat map dengan literal atau `make`.

## Menghitung dan mengelompokkan

Nilai nol membuat penghitungan cukup satu baris: `counts[word]++`. Pengelompokan menambahkan ke slice yang disimpan di map; `append` pada kunci yang tidak ada dimulai dari slice `nil`, dan itu berhasil.

```go run
package main

import (
	"cmp"
	"fmt"
	"maps"
	"slices"
	"strings"
)

func main() {
	words := strings.Fields("the cat and the hat and the bat")
	counts := map[string]int{}
	for _, w := range words {
		counts[w]++
	}
	keys := slices.Collect(maps.Keys(counts))
	slices.SortFunc(keys, func(a, b string) int {
		return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
	})
	for _, k := range keys[:3] {
		fmt.Println(k, counts[k])
	}

	byLetter := map[byte][]string{}
	for _, w := range words {
		byLetter[w[0]] = append(byLetter[w[0]], w)
	}
	fmt.Println(len(byLetter), byLetter['t'])
}
```
```output
the 3
and 2
bat 1
5 [the the the]
```

`cmp.Or` mengembalikan perbandingan pertama yang bukan nol: menurut jumlah (menurun), lalu menurut abjad. `slices.Collect(maps.Keys(m))` mengumpulkan kunci ke dalam slice; `slices.Sorted(maps.Keys(m))` melakukannya sekaligus mengurutkan dalam satu langkah.

## Set

Go tidak punya tipe set. `map[T]bool` atau, agar nilai tidak memakai memori, `map[T]struct{}` berfungsi sebagai set: tambah dengan `s[x] = struct{}{}`, uji dengan `_, ok := s[x]`.

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

type Set map[string]struct{}

func (s Set) Add(v string)      { s[v] = struct{}{} }
func (s Set) Has(v string) bool { _, ok := s[v]; return ok }
func (s Set) Sorted() []string  { return slices.Sorted(maps.Keys(s)) }

func main() {
	morning, evening := Set{}, Set{}
	for _, n := range []string{"Ana", "Budi", "Cici", "Ana"} {
		morning.Add(n)
	}
	evening.Add("Cici")
	evening.Add("Dedi")

	both := Set{}
	for n := range morning {
		if evening.Has(n) {
			both.Add(n)
		}
	}
	fmt.Println(len(morning), morning.Has("Budi"), both.Sorted(), morning.Sorted())
}
```
```output
3 true [Cici] [Ana Budi Cici]
```

Method pada tipe map bernama (`Set`) dibahas di pelajaran 11; di sini method itu hanya membuat set-nya enak dibaca.

## Kunci

Tipe apa pun yang **comparable** bisa menjadi kunci: angka, string, boolean, array, dan struct yang field-nya comparable. Slice, map, dan fungsi tidak bisa. Kunci berupa struct adalah cara rapi untuk mengindeks dengan dua nilai sekaligus.

```go run
package main

import "fmt"

type Cell struct{ Row, Col int }

func main() {
	board := map[Cell]string{}
	board[Cell{0, 0}] = "X"
	board[Cell{1, 1}] = "O"
	fmt.Println(board[Cell{1, 1}], board[Cell{2, 2}] == "", len(board))
}
```
```output
O true 2
```

<!-- quiz -->
1. Apa hasil membaca `m["missing"]` dari `map[string]int`?
   - [ ] Panic
   - [x] `0`
   - [ ] `nil`
   > Kunci yang tidak ada menghasilkan nilai nol.
2. Bagaimana mengetahui apakah sebuah kunci ada?
   - [x] `v, ok := m[k]`
   - [ ] `m.has(k)`
   - [ ] `k in m`
   > `ok` bernilai false ketika kuncinya tidak ada.
3. Apa yang terjadi ketika menulis ke map nil?
   - [ ] Dibuat otomatis
   - [x] Panic
   - [ ] Tidak ada
   > Buat map dengan `make` atau literal.
4. Tipe mana yang umum dipakai sebagai set string?
   - [ ] `[]string`
   - [x] `map[string]struct{}`
   - [ ] `set[string]`
   > Nilai struct kosong tidak memakai memori.
<!-- /quiz -->
