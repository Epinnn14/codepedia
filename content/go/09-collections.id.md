---
title: List, array, dan tuple
level: intermediate
minutes: 25
summary: Array berukuran tetap, slice dengan len, cap, dan append, memotong slice dan array dasar yang dipakai bersama, copy, paket slices, dan slice dua dimensi.
---

## Array dan slice

**Array** punya panjang tetap yang menjadi bagian dari tipenya: `[3]int` dan `[4]int` adalah tipe yang berbeda, dan memberikan array menyalin seluruh isinya. Array jarang dipakai secara langsung. **Slice** (`[]int`) adalah tampilan fleksibel atas sebuah array dasar: ia punya panjang (`len`), kapasitas (`cap`, ruang sebelum harus membesar), dan bertambah dengan `append`.

<!-- diagram: list-index -->

```go run
package main

import "fmt"

func main() {
	week := [7]string{"Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"}
	copyOfWeek := week // arrays are copied
	copyOfWeek[0] = "Monday"
	fmt.Println(week[0], copyOfWeek[0], len(week))

	var scores []int // nil slice, ready to append
	scores = append(scores, 78, 92)
	scores = append(scores, 85)
	fmt.Println(scores, len(scores), cap(scores), scores[len(scores)-1])

	names := make([]string, 0, 10) // length 0, room for 10
	names = append(names, "Ana")
	fmt.Println(names, len(names), cap(names))
}
```
```output
Mon Monday 7
[78 92 85] 3 4 85
[Ana] 1 10
```

Selalu berikan kembali hasil `append` (`s = append(s, x)`): ketika kapasitasnya habis, `append` mengalokasikan array yang lebih besar dan mengembalikan slice darinya.

## Memotong slice berbagi memori

`s[a:b]` membuat slice baru berisi elemen `a` sampai (tidak termasuk) `b`, yang **berbagi** array dasar yang sama. Mengubah sebuah elemen lewat satu slice terlihat lewat slice lainnya. Pakai `copy` atau `slices.Clone` ketika kamu butuh data yang mandiri.

```go run
package main

import (
	"fmt"
	"slices"
)

func main() {
	nums := []int{10, 20, 30, 40, 50}
	middle := nums[1:4]
	middle[0] = 99
	fmt.Println(nums, middle, len(middle), cap(middle))

	independent := slices.Clone(nums[:2])
	independent[0] = -1
	fmt.Println(nums[:2], independent)

	dst := make([]int, 3)
	n := copy(dst, nums)
	fmt.Println(dst, n)
}
```
```output
[10 99 30 40 50] [99 30 40] 3 4
[10 99] [-1 99]
[10 99 30] 3
```

## Paket slices

`slices` menyediakan operasi sehari-hari: `Contains`, `Index`, `Sort`, `SortFunc`, `Reverse`, `Max`, `Min`, `Insert`, `Delete`, `Equal`, dan lainnya. Semuanya bekerja pada slice dengan tipe elemen apa pun (generic, pelajaran 12). Menghapus satu elemen ditulis `slices.Delete(s, i, i+1)`.

```go run
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Product struct {
	Name  string
	Price int
}

func main() {
	nums := []int{10, 9, 1, 25}
	slices.Sort(nums)
	fmt.Println(nums, slices.Contains(nums, 9), slices.Index(nums, 25), slices.Max(nums))

	queue := []string{"Ana", "Budi", "Cici", "Dedi"}
	queue = slices.Delete(queue, 1, 2)
	queue = slices.Insert(queue, 0, "Eka")
	fmt.Println(queue)

	products := []Product{{"tea", 5000}, {"cake", 18000}, {"rice", 12000}}
	slices.SortFunc(products, func(a, b Product) int { return cmp.Compare(a.Price, b.Price) })
	fmt.Println(products)
}
```
```output
[1 9 10 25] true 3 25
[Eka Ana Cici Dedi]
[{tea 5000} {rice 12000} {cake 18000}]
```

`cmp.Compare(a, b)` mengembalikan -1, 0, atau 1, persis yang diharapkan `SortFunc`. Untuk mengurutkan menurun, tukar argumennya.

## Tuple?

Go tidak punya tipe tuple. Fungsi mengembalikan beberapa nilai secara langsung, dan untuk mengelompokkan nilai kamu mendefinisikan `struct` kecil (pelajaran 11). Array dengan panjang tetap, seperti `[2]int`, bisa dipakai sebagai pasangan sederhana.

## Dua dimensi

Grid adalah slice berisi slice, `[][]int`. Setiap baris dibuat secara terpisah.

```go run
package main

import "fmt"

func main() {
	rows, cols := 3, 4
	grid := make([][]int, rows)
	for r := range grid {
		grid[r] = make([]int, cols)
		for c := range grid[r] {
			grid[r][c] = r*cols + c
		}
	}
	for _, row := range grid {
		for _, v := range row {
			fmt.Printf("%3d", v)
		}
		fmt.Println()
	}
	point := [2]int{3, 4}
	fmt.Println(point[0]*point[0] + point[1]*point[1])
}
```
```output
  0  1  2  3
  4  5  6  7
  8  9 10 11
25
```

<!-- quiz -->
1. Apa perbedaan `[3]int` dan `[]int`?
   - [ ] Tidak ada
   - [x] Yang pertama array dengan panjang tetap, yang kedua slice yang bisa bertambah
   - [ ] Yang pertama pointer
   > Slice adalah tampilan atas array.
2. Mengapa menulis `s = append(s, x)`?
   - [ ] Hanya gaya
   - [x] append bisa mengembalikan slice dari array baru yang lebih besar
   - [ ] append mengembalikan error
   > Mengabaikan hasilnya bisa kehilangan elemen baru.
3. Setelah `m := nums[1:3]; m[0] = 99`, apa yang terjadi pada `nums`?
   - [ ] Tidak ada
   - [x] `nums[1]` sekarang 99
   - [ ] `nums[0]` sekarang 99
   > Slice berbagi array dasarnya.
4. Bagaimana mengurutkan slice berisi struct menurut sebuah field?
   - [ ] `slices.Sort(s)`
   - [x] `slices.SortFunc(s, func(a, b T) int { … })`
   - [ ] `sort(s.Field)`
   > Fungsinya mengembalikan negatif, nol, atau positif.
<!-- /quiz -->
