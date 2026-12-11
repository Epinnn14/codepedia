---
title: Ujian: Modul dan pustaka standar
---

<!-- quiz -->
1. File mana yang mendaftar path dan dependensi sebuah modul?
   - [x] `go.mod`
   - [ ] `package.json`
   - [ ] `main.go`
   > `go.sum` menyimpan checksum.
2. Apakah `cart.total` (huruf kecil) bisa dipakai dari paket main?
   - [ ] Ya
   - [x] Tidak, ia tidak diekspor
   - [ ] Hanya dengan import _
   > Awali dengan huruf kapital untuk mengekspor.
3. Apa yang dipakai `time.Format("02 Jan 2006")` sebagai tata letak?
   - [ ] Kode seperti %d %b %Y
   - [x] Tanggal acuan Mon Jan 2 15:04:05 2006
   - [ ] Regular expression
   > Tulis bagaimana tanggal acuan itu seharusnya terlihat.
<!-- /quiz -->

<!-- task -->
## Tanggal jatuh tempo

Setiap baris berisi `YYYY-MM-DD hari`. Pakai paket `time`: urai tanggalnya dengan `time.Parse("2006-01-02", …)`, tambahkan harinya dengan `AddDate`, lalu cetak `<jatuh tempo sebagai 02 Jan 2006> (<hari>)`. Cetak `invalid date` jika penguraian gagal.

```go starter
package main

import "fmt"

func due(date string, days int) string {
	// tulis kodemu di sini
	return date
}

func main() {
	for {
		var date string
		var days int
		if _, err := fmt.Scan(&date, &days); err != nil {
			break
		}
		fmt.Println(due(date, days))
	}
}
```

```go solution
package main

import (
	"fmt"
	"time"
)

func due(date string, days int) string {
	t, err := time.Parse("2006-01-02", date)
	if err != nil {
		return "invalid date"
	}
	d := t.AddDate(0, 0, days)
	return fmt.Sprintf("%s (%s)", d.Format("02 Jan 2006"), d.Weekday())
}

func main() {
	for {
		var date string
		var days int
		if _, err := fmt.Scan(&date, &days); err != nil {
			break
		}
		fmt.Println(due(date, days))
	}
}
```

```tests
in:
2026-08-17 30
out:
16 Sep 2026 (Wednesday)
---
in:
2026-12-25 7
2024-02-28 1
out:
01 Jan 2027 (Friday)
29 Feb 2024 (Thursday)
---
in:
2026-02-30 1
out:
invalid date
```

<!-- explain -->
**Teori.** Paket `time` dari pustaka standar menangani kalender, tahun kabisat, dan panjang bulan; tata letak ditulis dengan tanggal acuan `2006-01-02`. `time.Parse` mengembalikan error untuk tanggal yang mustahil seperti 30 Februari.

**Praktik.** `AddDate(0, 0, days)` berpindah antarbulan dan antartahun dengan benar. `Weekday()` mencetak nama bahasa Inggrisnya lewat method `String`.
<!-- /task -->

<!-- task -->
## Alat path

Setiap baris adalah path file. Cetak `<dir> | <base> | <ext>` dengan `path.Dir`, `path.Base`, dan `path.Ext` (garis miring maju), dan hasil bergaya `.` apa adanya seperti yang dikembalikan fungsi-fungsi itu. Lalu cetak `<base tanpa ekstensi>` di baris kedua.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func describe(p string) (string, string) {
	// tulis kodemu di sini
	return p, p
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		a, b := describe(sc.Text())
		fmt.Println(a)
		fmt.Println(b)
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"path"
	"strings"
)

func describe(p string) (string, string) {
	base := path.Base(p)
	ext := path.Ext(p)
	return fmt.Sprintf("%s | %s | %s", path.Dir(p), base, ext), strings.TrimSuffix(base, ext)
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		a, b := describe(sc.Text())
		fmt.Println(a)
		fmt.Println(b)
	}
}
```

```tests
in:
data/2026/report.csv
out:
data/2026 | report.csv | .csv
report
---
in:
photo.jpg
out:
. | photo.jpg | .jpg
photo
---
in:
/etc/hosts
archive.tar.gz
out:
/etc | hosts | 
hosts
. | archive.tar.gz | .gz
archive.tar
```

<!-- explain -->
**Teori.** `path` (path dengan garis miring, seperti di URL) dan `path/filepath` (pemisah milik sistem operasi) menghindarkanmu dari memecah string dengan tangan dan menangani kasus tepian seperti file tanpa direktori.

**Praktik.** `path.Ext` hanya mengembalikan ekstensi terakhir (`.gz`), atau `""` jika tidak ada. `strings.TrimSuffix` membuangnya dari nama base.
<!-- /task -->
