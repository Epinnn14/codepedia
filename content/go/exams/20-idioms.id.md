---
title: Ujian: Idiom dan gaya penulisan yang baik
---

<!-- quiz -->
1. Nama mana yang mengikuti gaya Go untuk helper URL HTTP?
   - [ ] `parseHttpUrl`
   - [x] `parseHTTPURL`
   - [ ] `parse_http_url`
   > Akronim memakai satu bentuk huruf.
2. Apa arti "terima interface, kembalikan struct"?
   - [x] Parameter meminta perilaku terkecil yang dibutuhkan; hasil berupa tipe konkret
   - [ ] Jangan pernah memakai struct
   - [ ] Kembalikan `any`
   > Pemanggil tetap fleksibel dan mendapat tipe lengkap.
3. Mengapa nilai nol yang bisa langsung dipakai adalah desain yang baik?
   - [x] `var x T` bisa dipakai tanpa konstruktor
   - [ ] Lebih cepat
   - [ ] gofmt mewajibkannya
   > Seperti `sync.Mutex` dan `bytes.Buffer`.
<!-- /quiz -->

<!-- task -->
## Mengurai pesanan

Tulis `parseOrder(line string) (Order, error)` untuk baris seperti `tea: 2`. Error (dibungkus dengan barisnya dalam `%q`): `parse "<baris>": missing ':'`, `parse "<baris>": <error strconv>`, dan `parse "<baris>": quantity must be positive`. Tangani error lebih dulu dan kembali lebih awal. Cetak `%+v` dari setiap pesanan atau `error: <err>`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

type Order struct {
	Item string
	Qty  int
}

func parseOrder(line string) (Order, error) {
	// tulis kodemu di sini
	return Order{Item: line}, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		o, err := parseOrder(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type Order struct {
	Item string
	Qty  int
}

func parseOrder(line string) (Order, error) {
	item, qtyText, ok := strings.Cut(line, ":")
	if !ok {
		return Order{}, fmt.Errorf("parse %q: missing ':'", line)
	}
	qty, err := strconv.Atoi(strings.TrimSpace(qtyText))
	if err != nil {
		return Order{}, fmt.Errorf("parse %q: %w", line, err)
	}
	if qty <= 0 {
		return Order{}, fmt.Errorf("parse %q: quantity must be positive", line)
	}
	return Order{Item: strings.TrimSpace(item), Qty: qty}, nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		o, err := parseOrder(sc.Text())
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```

```tests
in:
tea: 2
out:
{Item:tea Qty:2}
---
in:
cake
rice: x
out:
error: parse "cake": missing ':'
error: parse "rice: x": strconv.Atoi: parsing "x": invalid syntax
---
in:
milk: 0
  coffee :3
out:
error: parse "milk: 0": quantity must be positive
{Item:coffee Qty:3}
```

<!-- explain -->
**Teori.** Kode Go menangani setiap kegagalan tepat setelah pemanggilan yang bisa gagal dan kembali lebih awal, sehingga jalur sukses terbaca lurus di tepi kiri. Membungkus dengan `%w` menambah konteks tanpa menyembunyikan penyebabnya.

**Praktik.** `strings.Cut` memecah di `:` pertama dan melaporkan apakah ada; `strings.TrimSpace` membersihkan kedua bagian. Kembalikan `Order{}` bernilai nol bersama setiap error.
<!-- /task -->

<!-- task -->
## Nilai nol yang langsung bekerja

Implementasikan `type Tally struct` yang nilai nolnya siap dipakai (buat map-nya saat `Add` pertama), dengan `Add(word string)` dan `Top(n int) []string` yang mengembalikan paling banyak `n` kata sebagai `kata:jumlah`, dari yang paling sering dan A sampai Z jika seri. Baca kata dari input lalu cetak `Top(3)` digabung spasi.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Tally struct {
	// tulis kodemu di sini
}

func (t *Tally) Add(word string) {}

func (t *Tally) Top(n int) []string { return nil }

func main() {
	var t Tally
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	for sc.Scan() {
		t.Add(sc.Text())
	}
	fmt.Println(strings.Join(t.Top(3), " "))
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

type Tally struct {
	counts map[string]int
}

func (t *Tally) Add(word string) {
	if t.counts == nil {
		t.counts = map[string]int{}
	}
	t.counts[word]++
}

func (t *Tally) Top(n int) []string {
	words := slices.Collect(maps.Keys(t.counts))
	slices.SortFunc(words, func(a, b string) int {
		return cmp.Or(cmp.Compare(t.counts[b], t.counts[a]), cmp.Compare(a, b))
	})
	out := make([]string, 0, n)
	for _, w := range words[:min(n, len(words))] {
		out = append(out, fmt.Sprintf("%s:%d", w, t.counts[w]))
	}
	return out
}

func main() {
	var t Tally
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	for sc.Scan() {
		t.Add(sc.Text())
	}
	fmt.Println(strings.Join(t.Top(3), " "))
}
```

```tests
in:
go is fun and go is fast
out:
go:2 is:2 and:1
---
in:
b a
out:
a:1 b:1
---
in:
out:

```

<!-- explain -->
**Teori.** Tipe yang nilai nolnya bekerja tidak butuh konstruktor: `var t Tally` sudah siap. Membaca dari map nil diizinkan (ia mengembalikan nilai nol), jadi hanya `Add`, yang menulis, yang harus membuat map-nya.

**Praktik.** `maps.Keys` pada map nil tidak menghasilkan apa pun, sehingga `Top` juga bekerja pada tally kosong. Batasi slice dengan `min(n, len(words))` agar tidak memotong melewati ujung.
<!-- /task -->
