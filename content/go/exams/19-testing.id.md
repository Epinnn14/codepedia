---
title: Ujian: Testing dan debugging
---

<!-- quiz -->
1. Apa signature sebuah tes Go?
   - [x] `func TestX(t *testing.T)`
   - [ ] `func test_x()`
   - [ ] `@Test func X()`
   > Ia berada di file `_test.go`.
2. Seperti apa tes berbasis tabel?
   - [ ] Satu fungsi tes per kasus
   - [x] Slice berisi kasus yang diulang dengan `t.Run`
   - [ ] File CSV
   > Menambah kasus berarti menambah satu baris.
3. Perintah mana yang menemukan kode mencurigakan seperti verb Printf yang salah?
   - [x] `go vet`
   - [ ] `go fmt`
   - [ ] `go mod tidy`
   > `go test` juga menjalankan sebagian pemeriksaan vet.
<!-- /quiz -->

<!-- task -->
## Buat tesnya lolos

Kode awal berisi tabel kasus dan `Slugify` yang punya bug. Slug berhuruf kecil, setiap rangkaian karakter selain `a`–`z` dan `0`–`9` diganti satu `-`, dan tidak ada `-` di kedua ujung. Perbaiki `Slugify`; program mencetak ringkasan tes, lalu slug dari setiap baris input.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func Slugify(title string) string {
	// tulis kodemu di sini
	return strings.ReplaceAll(strings.ToLower(title), " ", "-")
}

func main() {
	cases := []struct{ in, want string }{
		{"Hello World", "hello-world"},
		{"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
		{"!!!", ""},
	}
	failed := 0
	for _, c := range cases {
		if got := Slugify(c.in); got != c.want {
			failed++
			fmt.Printf("FAIL %q: got %q\n", c.in, got)
		}
	}
	if failed == 0 {
		fmt.Println("all tests pass")
	} else {
		fmt.Println(failed, "failed")
	}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(Slugify(sc.Text()))
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"regexp"
	"strings"
)

var nonAlnum = regexp.MustCompile(`[^a-z0-9]+`)

func Slugify(title string) string {
	return strings.Trim(nonAlnum.ReplaceAllString(strings.ToLower(title), "-"), "-")
}

func main() {
	cases := []struct{ in, want string }{
		{"Hello World", "hello-world"},
		{"  Go 1.26: what's new?  ", "go-1-26-what-s-new"},
		{"!!!", ""},
	}
	failed := 0
	for _, c := range cases {
		if got := Slugify(c.in); got != c.want {
			failed++
			fmt.Printf("FAIL %q: got %q\n", c.in, got)
		}
	}
	if failed == 0 {
		fmt.Println("all tests pass")
	} else {
		fmt.Println(failed, "failed")
	}
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(Slugify(sc.Text()))
	}
}
```

```tests
in:
Learn Rust in 2026!
out:
all tests pass
learn-rust-in-2026
---
in:
a--b
out:
all tests pass
a-b
---
in:
Café au lait
out:
all tests pass
caf-au-lait
```

<!-- explain -->
**Teori.** Tabel kasus adalah inti tes Go: setiap baris adalah input dan output yang diharapkan, dan loop-nya melaporkan setiap kegagalan. Kasus tepian (spasi di ujung, tanda baca, tidak ada yang tersisa) adalah tempat versi naif gagal.

**Praktik.** Kompilasi regular expression sekali di tingkat paket dengan `regexp.MustCompile`. Ganti rangkaian karakter yang tidak diinginkan dengan `-`, lalu `strings.Trim(s, "-")` membuang tanda strip di kedua ujung.
<!-- /task -->

<!-- task -->
## Waktu yang bisa diuji

Tulis `IsOpen(t time.Time) bool` untuk toko yang buka Senin sampai Jumat 08:00–17:00 dan Sabtu 09:00–13:00, tutup hari Minggu; tepat di menit tutup sudah dianggap tutup. Baris input berupa `YYYY-MM-DD HH:MM`; cetak `open` atau `closed`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"time"
)

func IsOpen(t time.Time) bool {
	// tulis kodemu di sini
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		t, err := time.Parse("2006-01-02 15:04", sc.Text())
		if err != nil {
			fmt.Println("bad time")
			continue
		}
		if IsOpen(t) {
			fmt.Println("open")
		} else {
			fmt.Println("closed")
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
	"time"
)

func IsOpen(t time.Time) bool {
	minutes := t.Hour()*60 + t.Minute()
	switch t.Weekday() {
	case time.Sunday:
		return false
	case time.Saturday:
		return minutes >= 9*60 && minutes < 13*60
	default:
		return minutes >= 8*60 && minutes < 17*60
	}
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		t, err := time.Parse("2006-01-02 15:04", sc.Text())
		if err != nil {
			fmt.Println("bad time")
			continue
		}
		if IsOpen(t) {
			fmt.Println("open")
		} else {
			fmt.Println("closed")
		}
	}
}
```

```tests
in:
2026-08-17 08:00
out:
open
---
in:
2026-08-21 16:59
2026-08-21 17:00
2026-08-22 12:30
2026-08-22 13:00
out:
open
closed
open
closed
---
in:
2026-08-23 10:00
2026-08-19 07:59
2026-08-22 08:30
out:
closed
closed
closed
```

<!-- explain -->
**Teori.** `IsOpen` menerima waktu sebagai parameter alih-alih memanggil `time.Now()`, sehingga ia fungsi murni: tes bisa memeriksa hari Minggu atau pukul 16:59 kapan saja dan selalu mendapat jawaban yang sama.

**Praktik.** Ubah ke menit sejak tengah malam dan pakai rentang setengah terbuka (`buka <= t < tutup`). Konstanta `time.Weekday` membuat switch terbaca seperti papan jam buka.
<!-- /task -->
