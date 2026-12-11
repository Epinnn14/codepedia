---
title: Perulangan
level: beginner
minutes: 20
summary: Pernyataan for tunggal milik Go dalam tiga bentuknya, range atas slice, string, map, dan bilangan bulat, break, continue, dan label.
---

## Satu kata kunci loop

Go hanya punya `for`, dalam tiga bentuk:

- `for i := 0; i < n; i++ { … }` menghitung,
- `for kondisi { … }` adalah loop while,
- `for { … }` mengulang sampai `break` atau `return`.

```go run
package main

import "fmt"

func main() {
	for i := 1; i <= 3; i++ {
		fmt.Printf("%d x 7 = %d\n", i, i*7)
	}

	n, steps := 27, 0
	for n != 1 {
		if n%2 == 0 {
			n /= 2
		} else {
			n = 3*n + 1
		}
		steps++
	}
	fmt.Println("Collatz steps for 27:", steps)

	tries := 0
	for {
		tries++
		if tries*tries > 50 {
			break
		}
	}
	fmt.Println("first square over 50:", tries*tries)
}
```
```output
1 x 7 = 7
2 x 7 = 14
3 x 7 = 21
Collatz steps for 27: 111
first square over 50: 64
```

## range

`for i, v := range koleksi` mengunjungi setiap elemen beserta indeksnya (atau kuncinya). Pakai `_` untuk bagian yang tidak kamu butuhkan. Range atas bilangan bulat menghitung dari 0: `for i := range 5` menghasilkan 0 sampai 4.

```go run
package main

import "fmt"

func main() {
	fruits := []string{"mango", "salak", "durian"}
	for i, f := range fruits {
		fmt.Println(i+1, f)
	}
	total := 0
	for _, n := range []int{4, 8, 15} {
		total += n
	}
	fmt.Println("total", total)
	for i := range 3 {
		fmt.Print(i, " ")
	}
	fmt.Println()
	for _, r := range "Hai!" {
		fmt.Printf("%c.", r)
	}
	fmt.Println()
}
```
```output
1 mango
2 salak
3 durian
total 27
0 1 2 
H.a.i.!.
```

Nilai pada `for _, v := range s` adalah **salinan** elemennya; memberi nilai ke `v` tidak mengubah slice. Tulis `s[i] = …` dengan indeks untuk mengubahnya.

## Map tidak berurutan

Range atas map mengunjungi kuncinya dalam urutan yang **tidak ditentukan dan sengaja berubah-ubah**, agar tidak ada program yang bergantung padanya. Ketika urutan penting, kumpulkan kuncinya, urutkan, lalu ulang atas kunci yang sudah terurut.

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

func main() {
	stock := map[string]int{"rice": 25, "salt": 4, "coffee": 7}
	for _, item := range slices.Sorted(maps.Keys(stock)) {
		fmt.Printf("%-7s %d\n", item, stock[item])
	}

	scores := []int{70, 80}
	for _, s := range scores {
		s += 10 // changes the copy only
	}
	for i := range scores {
		scores[i] += 10
	}
	fmt.Println(scores)
}
```
```output
coffee  7
rice    25
salt    4
[80 90]
```

Loop pertama atas `scores` tidak mengubah apa pun, dan compiler menerimanya karena `s` dipakai; alat seperti `go vet` dan editor memperingatkan kesalahan semacam ini.

## break, continue, dan label

`break` keluar dari loop terdalam, `continue` melompat ke putaran berikutnya. Label sebelum loop luar memungkinkan `break label` atau `continue label` bekerja padanya dari dalam loop bersarang.

```go run
package main

import "fmt"

func main() {
	grid := [][]int{{3, 8, 1}, {9, -2, 7}, {4, 6, 5}}
	row, col := -1, -1
search:
	for r, cells := range grid {
		for c, v := range cells {
			if v < 0 {
				row, col = r, c
				break search
			}
		}
	}
	fmt.Println("first negative at", row, col)

	for i := 1; i <= 10; i++ {
		if i%3 != 0 {
			continue
		}
		fmt.Print(i, " ")
	}
	fmt.Println()
}
```
```output
first negative at 1 1
3 6 9 
```

<!-- quiz -->
1. Bagaimana menulis loop while di Go?
   - [ ] `while cond { }`
   - [x] `for cond { }`
   - [ ] `loop cond { }`
   > `for` dengan kondisi saja.
2. Apa yang dihasilkan `for i := range 4`?
   - [ ] 1, 2, 3, 4
   - [x] 0, 1, 2, 3
   - [ ] Error kompilasi
   > Range atas int menghitung dari 0.
3. Dalam urutan apa `range` mengunjungi map?
   - [ ] Urutan penambahan
   - [ ] Terurut menurut kunci
   - [x] Tidak ditentukan dan berubah-ubah
   > Urutkan kuncinya ketika urutan penting.
4. Apakah `for _, v := range s { v *= 2 }` mengubah `s`?
   - [ ] Ya
   - [x] Tidak, `v` adalah salinan
   - [ ] Hanya untuk int
   > Pakai indeks: `s[i] *= 2`.
<!-- /quiz -->
