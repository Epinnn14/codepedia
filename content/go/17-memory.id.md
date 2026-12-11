---
title: Memori, referensi, dan mutabilitas
level: advanced
minutes: 25
summary: Nilai dan pointer, & dan *, kapan Go menyalin, slice dan map sebagai referensi ke data bersama, jebakan aliasing pada append, dan garbage collector.
---

## Nilai dan pointer

Setiap penugasan dan pemanggilan fungsi di Go menyalin nilainya: angka, string, struct, dan array semuanya. **Pointer** menyimpan alamat sebuah nilai. `&x` mengambil alamat `x`, menghasilkan `*T`; `*p` membaca atau menulis nilai yang ditunjuknya. Lewat pointer, sebuah fungsi bisa mengubah variabel milik pemanggil.

<!-- diagram: names-objects -->

```go run
package main

import "fmt"

type Counter struct{ N int }

func incValue(c Counter)    { c.N++ }
func incPointer(c *Counter) { c.N++ }

func main() {
	x := 5
	p := &x
	*p = 10
	fmt.Println(x, *p, p != nil)

	c := Counter{}
	incValue(c)
	fmt.Println(c.N)
	incPointer(&c)
	fmt.Println(c.N)

	var missing *Counter
	fmt.Println(missing == nil)
}
```
```output
10 10 true
0
1
true
```

Nilai nol dari pointer adalah `nil`; membaca lewat pointer `nil` akan panic. Tidak ada aritmetika pointer, dan aman mengembalikan pointer ke variabel lokal: compiler memindahkannya ke heap ketika ia hidup lebih lama dari fungsinya (ini disebut **escape analysis**).

## Tipe yang berbagi data

Beberapa tipe adalah header kecil yang menunjuk ke data bersama, sehingga menyalinnya **tidak** menyalin datanya:

- **slice** menunjuk ke array dasar,
- **map** menunjuk ke tabel hash-nya,
- nilai **channel**, **fungsi**, dan **interface** juga merujuk ke sesuatu yang lain.

Mengoper slice ke fungsi memungkinkannya mengubah elemen (tetapi tidak panjang milik pemanggil). Mengoper map memungkinkannya menambah dan menghapus kunci.

<!-- diagram: shallow-copy -->

```go run
package main

import (
	"fmt"
	"maps"
	"slices"
)

func double(xs []int) {
	for i := range xs {
		xs[i] *= 2
	}
	xs = append(xs, 999) // only the local slice grows
}

func addTag(tags map[string]bool) { tags["new"] = true }

func main() {
	nums := []int{1, 2, 3}
	double(nums)
	fmt.Println(nums)

	tags := map[string]bool{"go": true}
	addTag(tags)
	fmt.Println(tags)

	safe := slices.Clone(nums)
	safe[0] = -1
	tagsCopy := maps.Clone(tags)
	delete(tagsCopy, "go")
	fmt.Println(nums, safe, tags, tagsCopy)
}
```
```output
[2 4 6]
map[go:true new:true]
[2 4 6] [-1 4 6] map[go:true new:true] map[new:true]
```

## Jebakan append

Dua slice yang diambil dari array yang sama bisa saling menimpa: jika slice pertama masih punya kapasitas sisa, `append` menulis ke array bersama alih-alih mengalokasikan yang baru. Pakai **full slice expression** `s[low:high:max]` untuk membatasi kapasitas, atau clone, ketika memberikan sub-slice yang mungkin akan di-append.

```go run
package main

import "fmt"

func main() {
	base := make([]int, 3, 10)
	a := base[:2]
	b := base[:2]
	a = append(a, 100)
	b = append(b, 200) // overwrites a's 100
	fmt.Println(a, b, base)

	c := base[:2:2] // capacity 2: append must copy
	c = append(c, 300)
	fmt.Println(c, base)
}
```
```output
[0 0 200] [0 0 200] [0 0 200]
[0 0 300] [0 0 200]
```

## Garbage collection

Go membebaskan memori secara otomatis: garbage collector berjalan berdampingan dengan programmu dan mengambil kembali nilai yang tidak lagi dirujuk apa pun. Kamu tetap memengaruhi pemakaian memori: alokasikan lebih dulu dengan `make([]T, 0, n)` ketika ukurannya sudah diketahui, hindari menjaga slice raksasa tetap hidup lewat sub-slice kecil (clone bagian yang kamu butuhkan), dan hentikan goroutine yang tidak lagi dibutuhkan, karena goroutine yang terblokir tetap menyimpan memorinya.

```go run
package main

import "fmt"

func firstWords(text []string, n int) []string {
	out := make([]string, 0, n) // one allocation
	for _, w := range text[:n] {
		out = append(out, w)
	}
	return out // does not keep text's array alive
}

func main() {
	words := make([]string, 0, 1000)
	for i := range 1000 {
		words = append(words, fmt.Sprint("w", i))
	}
	top := firstWords(words, 3)
	fmt.Println(top, len(top), cap(top))
}
```
```output
[w0 w1 w2] 3 3
```

<!-- quiz -->
1. Apa yang kamu dapat dari `&x`?
   - [ ] Salinan x
   - [x] Pointer ke x
   - [ ] Tipe x
   > `*p` lalu membaca atau menulis x.
2. Sebuah fungsi menerima slice dan mengatur `xs[0] = 9`. Apakah pemanggil melihatnya?
   - [x] Ya, elemennya dipakai bersama
   - [ ] Tidak, slice disalin sampai ke dalam
   - [ ] Hanya untuk map
   > Header slice disalin; array-nya dipakai bersama.
3. Apa yang membatasi kapasitas sub-slice agar append harus menyalin?
   - [x] `s[a:b:c]`
   - [ ] `s.Freeze()`
   - [ ] `copy(s)`
   > Indeks ketiga mengatur kapasitasnya.
4. Apakah aman mengembalikan `&local` dari sebuah fungsi?
   - [ ] Tidak, ia menggantung
   - [x] Ya, compiler memindahkannya ke heap
   - [ ] Hanya untuk int
   > Escape analysis yang menanganinya.
<!-- /quiz -->
