---
title: Idiom dan gaya penulisan yang baik
level: advanced
minutes: 25
summary: gofmt dan penamaan, menangani error lebih awal, membuat nilai nol berguna, menerima interface dan mengembalikan struct, paket kecil, serta alat yang menjaga kode Go tetap konsisten.
---

## Satu format, nama pendek

`gofmt` yang menentukan format, jadi tidak ada yang memperdebatkannya; jalankan setiap menyimpan. Nama dibuat pendek ketika cakupannya pendek (`i`, `r` untuk reader, `err`), deskriptif ketika dipakai jauh. Pakai **MixedCaps**, jangan pernah garis bawah, dan biarkan akronim dalam satu bentuk huruf (`userID`, `ServeHTTP`). Nama paket adalah bagian dari setiap pemanggilan (`strings.Split`), jadi jangan diulang: `bytes.Buffer`, bukan `bytes.ByteBuffer`.

## Tangani error lebih dulu, jaga jalur normal di kiri

Periksa setiap error saat itu juga dan kembali lebih awal. Alur normal lalu terbaca lurus ke bawah di tepi kiri, tanpa cabang `else` yang makin lama makin dalam. Tambahkan konteks ketika meneruskan error ke atas (`fmt.Errorf("load %s: %w", name, err)`).

```go run
package main

import (
	"fmt"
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
	for _, line := range []string{"tea: 2", "cake", "rice: x", "milk: 0"} {
		o, err := parseOrder(line)
		if err != nil {
			fmt.Println("error:", err)
			continue
		}
		fmt.Printf("%+v\n", o)
	}
}
```
```output
{Item:tea Qty:2}
error: parse "cake": missing ':'
error: parse "rice: x": strconv.Atoi: parsing "x": invalid syntax
error: parse "milk: 0": quantity must be positive
```

`strings.Cut` memecah di sekitar pemisah pertama dan melaporkan apakah pemisahnya ditemukan, helper kecil yang menggantikan banyak urusan `Index` ditambah memotong slice.

## Buat nilai nol berguna

Rancang tipe agar nilai nolnya bisa langsung dipakai tanpa konstruktor: `sync.Mutex` bernilai nol tidak terkunci, `bytes.Buffer` bernilai nol kosong dan siap, slice `nil` bisa di-append. Dengan begitu `var x T` selalu aman.

```go run
package main

import (
	"bytes"
	"fmt"
)

type Tally struct {
	counts map[string]int
}

func (t *Tally) Add(key string) {
	if t.counts == nil {
		t.counts = map[string]int{} // created on first use
	}
	t.counts[key]++
}

func main() {
	var t Tally // no constructor needed
	t.Add("go")
	t.Add("go")
	fmt.Println(t.counts)

	var buf bytes.Buffer
	buf.WriteString("ready ")
	buf.WriteString("to use")
	fmt.Println(buf.String())
}
```
```output
map[go:2]
ready to use
```

## Terima interface, kembalikan struct

Fungsi sebaiknya meminta **interface terkecil** yang dibutuhkannya (`io.Reader`, `fmt.Stringer`, atau yang kamu definisikan di samping fungsinya) dan mengembalikan tipe konkret. Pemanggil lalu bisa mengoper apa pun yang cocok, dan mereka mendapat kembali tipe konkret yang lengkap. Definisikan interface di tempat ia dipakai, bukan di samping implementasinya.

## Konkurensi dengan hati-hati

Mulai goroutine hanya kalau ada alasannya, pastikan setiap goroutine bisa selesai (atau dibatalkan dengan `context`), dan utamakan channel untuk menyerahkan pekerjaan serta mutex untuk menjaga state bersama.

## Alat

- `gofmt` / `goimports` untuk format dan daftar import,
- `go vet` untuk kode yang mencurigakan, `staticcheck` atau `golangci-lint` untuk pemeriksaan tambahan,
- `go test -race -cover ./...` di continuous integration,
- *Effective Go* dan wiki Go Code Review Comments untuk konvensi komunitas.

```go run
package main

import (
	"fmt"
	"strings"
)

// Namer is defined where it is used, and asks for only one method.
type Namer interface{ Name() string }

type Customer struct{ First, Last string }

func (c Customer) Name() string { return c.First + " " + c.Last }

type Shop struct{ Title string }

func (s Shop) Name() string { return s.Title }

func Greet(people ...Namer) string {
	names := make([]string, len(people))
	for i, p := range people {
		names[i] = p.Name()
	}
	return "Hello, " + strings.Join(names, " and ") + "!"
}

func main() {
	fmt.Println(Greet(Customer{"Ana", "Putri"}, Shop{"Warung Sari"}))
}
```
```output
Hello, Ana Putri and Warung Sari!
```

<!-- quiz -->
1. Nama mana yang mengikuti gaya Go?
   - [ ] `user_id`
   - [x] `userID`
   - [ ] `UserId`
   > MixedCaps, akronim dalam satu bentuk huruf.
2. Apa arti "jaga jalur normal di kiri"?
   - [ ] Taruh kode normal di cabang else
   - [x] Kembali lebih awal saat error agar kode normal tidak bersarang
   - [ ] Pakai tab
   > Guard clause menjaga indentasi tetap dangkal.
3. Mengapa nilai nol yang berguna adalah desain yang baik?
   - [x] `var x T` bisa dipakai tanpa konstruktor
   - [ ] Menghemat memori
   - [ ] Diwajibkan
   > Seperti sync.Mutex dan bytes.Buffer.
4. Di mana interface kecil biasanya didefinisikan?
   - [ ] Di samping setiap implementasi
   - [x] Di tempat ia dipakai
   - [ ] Di paket interfaces global
   > Pemakai mendefinisikan apa yang mereka butuhkan.
<!-- /quiz -->
