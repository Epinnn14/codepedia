---
title: Modul dan pustaka standar
level: intermediate
minutes: 25
summary: Paket dan modul, go.mod, import dan nama yang diekspor, menambah dependensi dengan go get, paket internal, dan tur pustaka standar.
---

## Paket

**Paket** adalah folder berisi file `.go` yang diawali baris `package nama` yang sama. Nama yang diawali huruf kapital diekspor; yang lain privat bagi paket itu. **Modul** adalah pohon paket dengan file `go.mod` di akarnya yang menamai modul dan mendaftar dependensinya.

```text
shop/
├── go.mod              module example.com/shop
├── main.go             package main
├── cart/
│   └── cart.go         package cart
└── internal/
    └── tax/tax.go      package tax (only importable inside shop)
```

```go
// cart/cart.go
package cart

import "example.com/shop/internal/tax"

type Item struct {
	Name  string
	Price int
	Qty   int
}

// Total returns the price of all items including tax.
func Total(items []Item) int {
	sub := 0
	for _, it := range items {
		sub += it.Price * it.Qty
	}
	return tax.Add(sub)
}
```

```go
// main.go
package main

import (
	"fmt"

	"example.com/shop/cart"
)

func main() {
	items := []cart.Item{{Name: "tea", Price: 5000, Qty: 2}}
	fmt.Println(cart.Total(items))
}
```

- Path import diawali path modul (`example.com/shop/cart`); kamu lalu merujuk paketnya dengan namanya (`cart.Total`).
- Paket bernama `internal` hanya bisa diimpor oleh kode di dalam folder induknya, cara yang ditegakkan compiler untuk menjaga helper tetap privat.
- Siklus import (a mengimpor b yang mengimpor a) tidak diizinkan; biasanya itu berarti ada paket ketiga yang kurang.

## Dependensi

`go get github.com/google/uuid@latest` menambah dependensi: `go.mod` mencatat versinya dan `go.sum` mencatat checksum agar setiap build memakai kode yang persis sama. `go mod tidy` membuang yang tidak lagi diimpor. Versi mengikuti semantic versioning, dan versi mayor 2 ke atas menjadi bagian dari path (`/v2`).

```text
module example.com/shop

go 1.26

require github.com/google/uuid v1.6.0
```

## Pustaka standar

Pustaka standar Go besar dan terdokumentasi dengan baik (pkg.go.dev/std); banyak program tidak butuh yang lain. Beberapa paket yang akan sering kamu temui:

| Paket | Untuk |
| --- | --- |
| `fmt`, `strings`, `strconv`, `unicode` | teks |
| `slices`, `maps`, `sort`, `cmp` | koleksi |
| `os`, `io`, `bufio`, `path/filepath` | file dan aliran data |
| `encoding/json`, `encoding/csv` | format data |
| `time`, `math`, `math/rand/v2` | waktu, matematika, angka acak |
| `net/http` | klien dan server HTTP |
| `sync`, `context` | konkurensi |
| `testing` | tes |

```go run
package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"path/filepath"
	"strings"
	"time"
	"unicode"
)

func main() {
	day := time.Date(2026, time.August, 17, 9, 30, 0, 0, time.UTC)
	fmt.Println(day.Format("2006-01-02 15:04"), day.Weekday(), day.AddDate(0, 0, 30).Format("02 Jan"))
	fmt.Println(math.Round(2.567*100)/100, math.Floor(-2.5), math.Inf(1))

	r := rand.New(rand.NewPCG(1, 2)) // seeded, so the result repeats
	fmt.Println(r.IntN(100), r.IntN(100))

	fmt.Println(filepath.Join("data", "2026", "report.csv"), filepath.Ext("photo.jpg"))
	fmt.Println(strings.Map(unicode.ToUpper, "go"), unicode.IsDigit('7'))
}
```
```output
2026-08-17 09:30 Monday 16 Sep
2.57 -3 +Inf
76 61
data/2026/report.csv .jpg
GO true
```

Tata letak waktu di Go memakai tanggal acuan alih-alih kode seperti `%Y`: `2006-01-02 15:04:05` berarti "tahun-bulan-hari jam:menit:detik", karena waktu acuannya adalah 01/02 03:04:05PM 2006. Generator acak yang diberi seed menghasilkan angka yang sama setiap kali dijalankan, sehingga tes dan contoh tetap bisa diulang.

<!-- quiz -->
1. Apa yang membuat sebuah nama bisa dipakai dari paket lain?
   - [ ] Kata kunci `export`
   - [x] Diawali huruf kapital
   - [ ] Berada di main.go
   > Nama berhuruf kecil privat bagi paketnya.
2. Apa isi `go.sum`?
   - [ ] Hasil tes
   - [x] Checksum dari versi dependensi
   - [ ] Nama modul
   > Ia membuat build bisa diulang dan perubahan terdeteksi.
3. Siapa yang bisa mengimpor `shop/internal/tax`?
   - [ ] Siapa saja
   - [x] Hanya kode di dalam pohon `shop`
   - [ ] Hanya `main`
   > Compiler menegakkan aturan `internal`.
4. Dalam tata letak waktu Go, `2006` mewakili apa?
   - [x] Tahun
   - [ ] Milidetik
   - [ ] Zona waktu
   > Tata letak ditulis dengan tanggal acuan.
<!-- /quiz -->
