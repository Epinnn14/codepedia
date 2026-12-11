---
title: Fungsi
level: beginner
minutes: 25
summary: Parameter dan hasil, banyak nilai kembali dan hasil bernama, fungsi variadic, fungsi sebagai nilai, closure, dan defer.
---

## Mendeklarasikan fungsi

`func nama(parameter) hasil { … }`. Setiap parameter punya tipe setelah namanya; parameter berurutan dengan tipe sama bisa berbagi tipe (`a, b int`). Argumen dioper **berdasarkan nilai**: fungsi menerima salinannya.

<!-- diagram: call-stack -->

```go run
package main

import "fmt"

func bmi(weightKg, heightM float64) float64 {
	return weightKg / (heightM * heightM)
}

func double(n int) {
	n *= 2 // changes the copy only
}

func main() {
	fmt.Printf("%.1f\n", bmi(60, 1.65))
	x := 5
	double(x)
	fmt.Println(x)
}
```
```output
22.0
5
```

## Banyak hasil

Sebuah fungsi bisa mengembalikan beberapa nilai, paling sering sebuah hasil dan sebuah `error`. **Hasil bernama** berperan sebagai variabel yang dideklarasikan di awal fungsi; `return` tanpa nilai mengembalikan nilai terkininya. Pakai hasil bernama sebagai dokumentasi di fungsi pendek, bukan untuk menghemat ketikan di fungsi panjang.

```go run
package main

import "fmt"

func divmod(a, b int) (int, int) {
	return a / b, a % b
}

func minMax(values []int) (lo, hi int) {
	lo, hi = values[0], values[0]
	for _, v := range values[1:] {
		lo = min(lo, v)
		hi = max(hi, v)
	}
	return
}

func main() {
	q, r := divmod(17, 5)
	fmt.Println(q, r)
	lo, hi := minMax([]int{7, 3, 9, 4})
	fmt.Println(lo, hi)
}
```
```output
3 2
3 9
```

`min` dan `max` sudah bawaan sejak Go 1.21.

## Fungsi variadic

`func sum(nums ...int)` menerima argumen berapa pun, yang tiba sebagai slice. Untuk mengoper slice yang sudah ada, sebar dengan `nums...`.

```go run
package main

import (
	"fmt"
	"strings"
)

func sum(nums ...int) int {
	total := 0
	for _, n := range nums {
		total += n
	}
	return total
}

func joinWith(sep string, parts ...string) string {
	return strings.Join(parts, sep)
}

func main() {
	prices := []int{5000, 12500, 2500}
	fmt.Println(sum(), sum(1, 2), sum(prices...))
	fmt.Println(joinWith("-", "a", "b", "c"))
}
```
```output
0 3 20000
a-b-c
```

## Fungsi adalah nilai

Fungsi bisa disimpan di variabel, dioper sebagai argumen, dan dikembalikan. Tipe fungsi ditulis `func(int) string`. **Closure** adalah function literal yang memakai variabel di sekitarnya; variabel-variabel itu hidup selama closure-nya hidup.

```go run
package main

import "fmt"

func apply(values []int, f func(int) int) []int {
	out := make([]int, len(values))
	for i, v := range values {
		out[i] = f(v)
	}
	return out
}

func counter() func() int {
	count := 0
	return func() int {
		count++
		return count
	}
}

func main() {
	square := func(n int) int { return n * n }
	fmt.Println(apply([]int{1, 2, 3}, square))
	fmt.Println(apply([]int{1, 2, 3}, func(n int) int { return n + 10 }))

	next := counter()
	other := counter()
	fmt.Println(next(), next(), other(), next())
}
```
```output
[1 4 9]
[11 12 13]
1 2 1 3
```

## defer

`defer f()` menjadwalkan pemanggilan yang berjalan ketika fungsi di sekitarnya kembali, apa pun caranya (normal, lebih awal, atau karena panic). Pemanggilan yang di-defer berjalan dari yang terakhir ke yang pertama. Ini menjaga beres-beres tetap di dekat persiapannya: buka file, lalu langsung `defer file.Close()`.

```go run
package main

import "fmt"

func process(name string) {
	fmt.Println("open", name)
	defer fmt.Println("close", name)
	for i := range 3 {
		defer fmt.Println("deferred", i)
	}
	if name == "" {
		return
	}
	fmt.Println("working on", name)
}

func main() {
	process("report.txt")
}
```
```output
open report.txt
working on report.txt
deferred 2
deferred 1
deferred 0
close report.txt
```

Argumen pemanggilan yang di-defer dihitung saat itu juga, itulah sebabnya setiap baris `deferred` mencetak `i` miliknya sendiri.

<!-- quiz -->
1. Bagaimana argumen dioper ke fungsi Go?
   - [ ] Berdasarkan referensi
   - [x] Berdasarkan nilai (salinan)
   - [ ] Tergantung namanya
   > Oper pointer agar fungsi bisa mengubah variabel.
2. Bagaimana mengoper slice `xs` ke `func sum(nums ...int)`?
   - [ ] `sum(xs)`
   - [x] `sum(xs...)`
   - [ ] `sum(*xs)`
   > `...` menyebarkan slice ke parameter variadic.
3. Kapan pemanggilan yang di-defer berjalan?
   - [ ] Seketika
   - [x] Ketika fungsi di sekitarnya kembali
   - [ ] Ketika program selesai
   > Beberapa defer berjalan dalam urutan terbalik.
4. Apa yang dikembalikan `counter()` di pelajaran?
   - [ ] Sebuah int
   - [x] Closure dengan `count` miliknya sendiri
   - [ ] Sebuah pointer
   > Setiap pemanggilan membuat `count` baru.
<!-- /quiz -->
