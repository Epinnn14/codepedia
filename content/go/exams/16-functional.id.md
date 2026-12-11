---
title: Ujian: Gaya fungsional dan iterator
---

<!-- quiz -->
1. Apa yang dibutuhkan `func Map[T, U any](xs []T, f func(T) U) []U` dari pemanggil?
   - [ ] Argumen tipe eksplisit selalu
   - [x] Biasanya tidak ada tambahan: T dan U disimpulkan
   - [ ] Sebuah interface
   > Inferensi bekerja dari argumen.
2. Apa itu `iter.Seq[int]`?
   - [ ] Slice berisi int
   - [x] Fungsi yang menghasilkan int untuk loop `range`
   - [ ] Sebuah channel
   > Tipenya `func(yield func(int) bool)`.
3. Apa yang harus dilakukan iterator ketika `yield` mengembalikan false?
   - [ ] Terus menghasilkan nilai
   - [x] Berhenti dan kembali
   - [ ] Panic
   > Loop-nya memakai `break`.
<!-- /quiz -->

<!-- task -->
## Penjualan per wilayah

Setiap baris berisi `wilayah produk nominal`. Tulis helper generic `Filter` dan `GroupSum` (boleh memakai loop di dalamnya) untuk menyimpan penjualan minimal 100 dan menjumlahkannya per wilayah. Cetak `wilayah total`, dari yang tertinggi dan A sampai Z jika seri.

```go starter
package main

import "fmt"

type Sale struct {
	Region, Product string
	Amount          int
}

// tulis kodemu di sini

func main() {
	var sales []Sale
	for {
		var s Sale
		if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
			break
		}
		sales = append(sales, s)
	}
	fmt.Print("")
	_ = sales
}
```

```go solution
package main

import (
	"cmp"
	"fmt"
	"maps"
	"slices"
)

type Sale struct {
	Region, Product string
	Amount          int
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

func GroupSum[T any, K comparable](xs []T, key func(T) K, val func(T) int) map[K]int {
	out := map[K]int{}
	for _, x := range xs {
		out[key(x)] += val(x)
	}
	return out
}

func main() {
	var sales []Sale
	for {
		var s Sale
		if _, err := fmt.Scan(&s.Region, &s.Product, &s.Amount); err != nil {
			break
		}
		sales = append(sales, s)
	}
	big := Filter(sales, func(s Sale) bool { return s.Amount >= 100 })
	totals := GroupSum(big, func(s Sale) string { return s.Region }, func(s Sale) int { return s.Amount })
	regions := slices.Collect(maps.Keys(totals))
	slices.SortFunc(regions, func(a, b string) int {
		return cmp.Or(cmp.Compare(totals[b], totals[a]), cmp.Compare(a, b))
	})
	for _, r := range regions {
		fmt.Println(r, totals[r])
	}
}
```

```tests
in:
west tea 150
east cake 90
west rice 200
east tea 300
out:
west 350
east 300
---
in:
north a 50
out:

---
in:
b x 100
a y 100
out:
a 100
b 100
```

<!-- explain -->
**Teori.** Helper generic menerima fungsi yang memilih bagian yang berbeda-beda (kondisi, kunci, nilai), sehingga kode yang sama bisa menyaring dan mengelompokkan data apa pun. `K comparable` diperlukan karena `K` dipakai sebagai kunci map.

**Praktik.** Menyaring lebih dulu berarti wilayah yang hanya punya penjualan kecil tidak pernah muncul. Urutkan kuncinya dengan `cmp.Or` untuk "total menurun, lalu nama".
<!-- /task -->

<!-- task -->
## Bilangan prima yang malas

Tulis `Primes() iter.Seq[int]` yang menghasilkan 2, 3, 5, 7, … tanpa akhir, serta adapter generic `Drop` dan `Take` pada `iter.Seq`. Input berisi `skip take`; cetak bilangan prima yang terpilih dipisah spasi, memakai `slices.Collect` dan `fmt.Println`.

```go starter
package main

import (
	"fmt"
	"iter"
)

func Primes() iter.Seq[int] {
	return func(yield func(int) bool) {
		// tulis kodemu di sini
	}
}

func main() {
	var skip, take int
	fmt.Scan(&skip, &take)
	for p := range Primes() {
		fmt.Println(p, skip, take)
		break
	}
}
```

```go solution
package main

import (
	"fmt"
	"iter"
	"slices"
	"strings"
)

func Primes() iter.Seq[int] {
	return func(yield func(int) bool) {
		var found []int
		for n := 2; ; n++ {
			isPrime := true
			for _, p := range found {
				if p*p > n {
					break
				}
				if n%p == 0 {
					isPrime = false
					break
				}
			}
			if isPrime {
				found = append(found, n)
				if !yield(n) {
					return
				}
			}
		}
	}
}

func Drop[V any](seq iter.Seq[V], n int) iter.Seq[V] {
	return func(yield func(V) bool) {
		i := 0
		for v := range seq {
			if i++; i <= n {
				continue
			}
			if !yield(v) {
				return
			}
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
			if i++; i == n {
				return
			}
		}
	}
}

func main() {
	var skip, take int
	fmt.Scan(&skip, &take)
	primes := slices.Collect(Take(Drop(Primes(), skip), take))
	fmt.Println(strings.Trim(fmt.Sprint(primes), "[]"))
}
```

```tests
in:
0 5
out:
2 3 5 7 11
---
in:
10 3
out:
31 37 41
---
in:
99 1
out:
541
```

<!-- explain -->
**Teori.** `iter.Seq` hanya menghasilkan nilai selama pemakainya terus meminta; ketika `yield` mengembalikan `false`, iterator harus kembali. Itulah sebabnya `for` tanpa akhir di dalam `Primes` aman.

**Praktik.** Adapter membungkus satu barisan di dalam barisan lain: `Drop` melewati `n` yang pertama, `Take` berhenti setelah `n`. `slices.Collect` menarik tepat nilai yang dibutuhkan; `strings.Trim(fmt.Sprint(s), "[]")` mencetaknya dipisah spasi.
<!-- /task -->
