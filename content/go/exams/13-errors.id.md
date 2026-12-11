---
title: Ujian: Error dan exception
---

<!-- quiz -->
1. Apa yang diperiksa `errors.Is(err, fs.ErrNotExist)`?
   - [ ] Apakah pesannya mengandung "not exist"
   - [x] Apakah err adalah atau membungkus error sentinel itu
   - [ ] Apakah err bernilai nil
   > Ia menelusuri pembungkusan `%w`.
2. Apa yang membuat sebuah nilai menjadi `error`?
   - [x] Method `Error() string`
   - [ ] Menyematkan `error`
   - [ ] Namanya berakhiran Error
   > `error` adalah interface dengan satu method.
3. Di mana `recover()` bekerja?
   - [ ] Di mana saja
   - [x] Di dalam fungsi yang di-defer selama panic
   - [ ] Hanya di main
   > Di tempat lain ia mengembalikan nil.
<!-- /quiz -->

<!-- task -->
## Mengurai tanggal

Tulis `parseDate(s string) (y, m, d int, err error)` untuk teks `YYYY-MM-DD`. Kembalikan error `bad format`, `bad month` (bukan 1 sampai 12), atau `bad day` (tidak sah untuk bulan itu, dengan 29 Februari hanya di tahun kabisat). Cetak `ok y/m/d` atau `error: <pesan>` untuk setiap baris.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func parseDate(s string) (y, m, d int, err error) {
	// tulis kodemu di sini
	return
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		y, m, d, err := parseDate(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("ok %d/%d/%d\n", y, m, d)
	}
}
```

```go solution
package main

import (
	"bufio"
	"errors"
	"fmt"
	"os"
)

func parseDate(s string) (y, m, d int, err error) {
	var rest string
	if n, _ := fmt.Sscanf(s, "%4d-%2d-%2d%s", &y, &m, &d, &rest); n != 3 || len(s) != 10 {
		return 0, 0, 0, errors.New("bad format")
	}
	if m < 1 || m > 12 {
		return 0, 0, 0, errors.New("bad month")
	}
	leap := y%4 == 0 && (y%100 != 0 || y%400 == 0)
	days := []int{31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31}[m-1]
	if m == 2 && leap {
		days = 29
	}
	if d < 1 || d > days {
		return 0, 0, 0, errors.New("bad day")
	}
	return y, m, d, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		y, m, d, err := parseDate(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("ok %d/%d/%d\n", y, m, d)
	}
}
```

```tests
in:
2026-08-17
out:
ok 2026/8/17
---
in:
2024-02-29
2026-02-29
2026-13-01
out:
ok 2024/2/29
error: bad day
error: bad month
---
in:
17/08/2026
1900-02-29
2000-02-29
out:
error: bad format
error: bad day
ok 2000/2/29
```

<!-- explain -->
**Teori.** Mengembalikan `error` sebagai hasil terakhir menjadikan kegagalan bagian dari signature; pemanggil langsung menanganinya. Setiap pemeriksaan kembali di masalah pertama, sehingga pemeriksaan berikutnya bisa menganggap yang sebelumnya sudah lolos.

**Praktik.** `fmt.Sscanf` dengan `%4d-%2d-%2d` membaca ketiga angka dan melaporkan berapa yang cocok; memeriksa panjangnya menolak teks tambahan. Tahun kabisat: habis dibagi 4, kecuali tahun abad yang tidak habis dibagi 400.
<!-- /task -->

<!-- task -->
## Error stok

Definisikan `type StockError struct { Item string; Left int }` dengan `Error()` yang mengembalikan `only <Left> left`, serta sentinel `ErrUnknown = errors.New("unknown item")`. `take` mengembalikan keduanya (bungkus sentinel dengan `fmt.Errorf("take %s: %w", item, ErrUnknown)`). Baris pertama berisi pasangan `item=jumlah`, lalu baris `item n`. Cetak `took n item`, `stock error (item): pesan` lewat `errors.As`, atau `unknown: pesan` lewat `errors.Is`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func take(stock map[string]int, item string, n int) error {
	// tulis kodemu di sini
	return nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	stock := map[string]int{}
	for _, pair := range strings.Fields(sc.Text()) {
		k, v, _ := strings.Cut(pair, "=")
		stock[k], _ = strconv.Atoi(v)
	}
	for sc.Scan() {
		item, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if err := take(stock, item, n); err != nil {
			fmt.Println(err)
			continue
		}
		fmt.Printf("took %d %s\n", n, item)
	}
}
```

```go solution
package main

import (
	"bufio"
	"errors"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type StockError struct {
	Item string
	Left int
}

func (e *StockError) Error() string { return fmt.Sprintf("only %d left", e.Left) }

var ErrUnknown = errors.New("unknown item")

func take(stock map[string]int, item string, n int) error {
	have, ok := stock[item]
	if !ok {
		return fmt.Errorf("take %s: %w", item, ErrUnknown)
	}
	if have < n {
		return &StockError{Item: item, Left: have}
	}
	stock[item] = have - n
	return nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	stock := map[string]int{}
	for _, pair := range strings.Fields(sc.Text()) {
		k, v, _ := strings.Cut(pair, "=")
		stock[k], _ = strconv.Atoi(v)
	}
	for sc.Scan() {
		item, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		err := take(stock, item, n)
		var se *StockError
		switch {
		case err == nil:
			fmt.Printf("took %d %s\n", n, item)
		case errors.As(err, &se):
			fmt.Printf("stock error (%s): %v\n", se.Item, err)
		case errors.Is(err, ErrUnknown):
			fmt.Println("unknown:", err)
		}
	}
}
```

```tests
in:
tea=5 cake=1
tea 3
tea 3
out:
took 3 tea
stock error (tea): only 2 left
---
in:
rice=2
milk 1
rice 2
out:
unknown: take milk: unknown item
took 2 rice
---
in:
a=0
a 1
out:
stock error (a): only 0 left
```

<!-- explain -->
**Teori.** Tipe error buatan sendiri membawa data (`Item`, `Left`); `errors.As` menemukannya dan mengisi `se`. Sentinel yang dibungkus dengan `%w` mempertahankan identitasnya, sehingga `errors.Is` tetap mengenalinya di balik konteks tambahan.

**Praktik.** Pakai lookup comma-ok untuk membedakan item yang tidak ada dari stok 0. Ubah map hanya setelah kedua pemeriksaan lolos.
<!-- /task -->
