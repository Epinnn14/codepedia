---
title: Ujian: List, array, dan tuple
---

<!-- quiz -->
1. Apa yang dikembalikan `append`?
   - [ ] Tidak ada
   - [x] Slice yang diperbarui, mungkin dengan array baru
   - [ ] Error
   > Selalu tulis `s = append(s, …)`.
2. Apa yang dibagi `s[1:3]` dengan `s`?
   - [ ] Tidak ada
   - [x] Array dasar yang sama
   - [ ] Hanya panjangnya
   > Pakai slices.Clone untuk salinan mandiri.
3. Apa yang dikembalikan `cmp.Compare(a, b)` ketika a < b?
   - [x] -1
   - [ ] 0
   - [ ] 1
   > Negatif, nol, atau positif, seperti yang diharapkan SortFunc.
<!-- /quiz -->

<!-- task -->
## Tiga teratas

Setiap baris berisi `nama skor`. Cetak tiga skor tertinggi sebagai `peringkat. nama skor` (lebih sedikit jika pemainnya lebih sedikit); skor seri diurutkan menurut nama A sampai Z. Pakai struct dan `slices.SortFunc`.

```go starter
package main

import "fmt"

type Entry struct {
	Name  string
	Score int
}

func main() {
	var entries []Entry
	for {
		var e Entry
		if _, err := fmt.Scan(&e.Name, &e.Score); err != nil {
			break
		}
		entries = append(entries, e)
	}
	// tulis kodemu di sini
	fmt.Println(len(entries))
}
```

```go solution
package main

import (
	"cmp"
	"fmt"
	"slices"
)

type Entry struct {
	Name  string
	Score int
}

func main() {
	var entries []Entry
	for {
		var e Entry
		if _, err := fmt.Scan(&e.Name, &e.Score); err != nil {
			break
		}
		entries = append(entries, e)
	}
	slices.SortFunc(entries, func(a, b Entry) int {
		return cmp.Or(cmp.Compare(b.Score, a.Score), cmp.Compare(a.Name, b.Name))
	})
	for i, e := range entries[:min(3, len(entries))] {
		fmt.Printf("%d. %s %d\n", i+1, e.Name, e.Score)
	}
}
```

```tests
in:
ana 70
budi 95
cici 80
dedi 60
out:
1. budi 95
2. cici 80
3. ana 70
---
in:
zaki 50
adi 50
out:
1. adi 50
2. zaki 50
---
in:
x 1
y 3
z 3
w 3
out:
1. w 3
2. y 3
3. z 3
```

<!-- explain -->
**Teori.** `slices.SortFunc` mengurutkan di tempat dengan pembanding yang mengembalikan negatif, nol, atau positif. Menukar `a` dan `b` pada perbandingan skor mengurutkan menurun; `cmp.Or` beralih ke nama ketika seri.

**Praktik.** `fmt.Scan` bisa mengisi field struct langsung lewat alamatnya. `entries[:min(3, len(entries))]` menghindari pemotongan melewati ujung ketika pemainnya kurang dari tiga.
<!-- /task -->

<!-- task -->
## Putar dan potong

Baris pertama berisi angka-angka, baris kedua `k size`. Tulis `Rotate[T any](xs []T, k int) []T` (ke kiri sebanyak k, k boleh melebihi panjangnya, slice baru) dan `Chunk[T any](xs []T, size int) [][]T` yang generic. Cetak slice hasil putaran dan potongannya dengan `fmt.Println`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func Rotate[T any](xs []T, k int) []T {
	// tulis kodemu di sini
	return xs
}

func Chunk[T any](xs []T, size int) [][]T {
	return nil
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var nums []int
	for _, f := range strings.Fields(sc.Text()) {
		n, _ := strconv.Atoi(f)
		nums = append(nums, n)
	}
	var k, size int
	sc.Scan()
	fmt.Sscan(sc.Text(), &k, &size)
	r := Rotate(nums, k)
	fmt.Println(r)
	fmt.Println(Chunk(r, size))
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

func Rotate[T any](xs []T, k int) []T {
	if len(xs) == 0 {
		return nil
	}
	k %= len(xs)
	out := make([]T, 0, len(xs))
	out = append(out, xs[k:]...)
	return append(out, xs[:k]...)
}

func Chunk[T any](xs []T, size int) [][]T {
	var out [][]T
	for i := 0; i < len(xs); i += size {
		out = append(out, xs[i:min(i+size, len(xs))])
	}
	return out
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var nums []int
	for _, f := range strings.Fields(sc.Text()) {
		n, _ := strconv.Atoi(f)
		nums = append(nums, n)
	}
	var k, size int
	sc.Scan()
	fmt.Sscan(sc.Text(), &k, &size)
	r := Rotate(nums, k)
	fmt.Println(r)
	fmt.Println(Chunk(r, size))
}
```

```tests
in:
1 2 3 4 5
2 2
out:
[3 4 5 1 2]
[[3 4] [5 1] [2]]
---
in:
7 8 9
4 3
out:
[8 9 7]
[[8 9 7]]
---
in:
1 2 3 4
0 1
out:
[1 2 3 4]
[[1] [2] [3] [4]]
```

<!-- explain -->
**Teori.** Parameter tipe membuat `Rotate` dan `Chunk` bekerja untuk slice dengan tipe elemen apa pun. Membangun slice baru dengan `append(out, xs[k:]...)` membiarkan input tidak berubah; memotong saja akan berbagi array dengannya.

**Praktik.** `k %= len(xs)` menangani pergeseran besar (jaga kasus kosong lebih dulu, kalau tidak `%` dengan nol akan panic). Potongan terakhir memakai `min(i+size, len(xs))` sehingga boleh lebih pendek.
<!-- /task -->
