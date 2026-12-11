---
title: Ujian: Memori, referensi, dan mutabilitas
---

<!-- quiz -->
1. Sebuah fungsi menerima `c Counter` (struct) dan menaikkan `c.N`. Apa yang dilihat pemanggil?
   - [ ] Nilai baru
   - [x] Tidak berubah: fungsinya menerima salinan
   - [ ] Error kompilasi
   > Oper `*Counter` untuk mengubah aslinya.
2. Tipe mana yang berbagi datanya ketika disalin?
   - [ ] Array dan struct
   - [x] Slice dan map
   - [ ] Int dan string
   > Keduanya header kecil yang menunjuk penyimpanan bersama.
3. Apa bedanya `s[0:2:2]` dibanding `s[0:2]`?
   - [x] Kapasitasnya 2, jadi append harus menyalin
   - [ ] Panjangnya 4
   - [ ] Tidak ada
   > Ini mencegah append menimpa array bersama.
<!-- /quiz -->

<!-- task -->
## Pointer untuk memperbarui

Definisikan `type Item struct { Name string; Qty int }`. Tulis `restock(items []*Item, name string, n int) bool` yang menambahkan `n` ke item dengan nama itu lewat pointernya dan melaporkan apakah item ditemukan. Input: baris pertama berisi pasangan `nama=jumlah`, lalu baris `nama n`. Cetak `ok` atau `missing nama` per baris, lalu setiap item sebagai `nama jumlah` sesuai urutan input.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

type Item struct {
	Name string
	Qty  int
}

func restock(items []*Item, name string, n int) bool {
	// tulis kodemu di sini
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var items []*Item
	for _, pair := range strings.Fields(sc.Text()) {
		name, q, _ := strings.Cut(pair, "=")
		qty, _ := strconv.Atoi(q)
		items = append(items, &Item{name, qty})
	}
	for sc.Scan() {
		name, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if restock(items, name, n) {
			fmt.Println("ok")
		} else {
			fmt.Println("missing", name)
		}
	}
	for _, it := range items {
		fmt.Println(it.Name, it.Qty)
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

type Item struct {
	Name string
	Qty  int
}

func restock(items []*Item, name string, n int) bool {
	for _, it := range items {
		if it.Name == name {
			it.Qty += n
			return true
		}
	}
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	var items []*Item
	for _, pair := range strings.Fields(sc.Text()) {
		name, q, _ := strings.Cut(pair, "=")
		qty, _ := strconv.Atoi(q)
		items = append(items, &Item{name, qty})
	}
	for sc.Scan() {
		name, nText, _ := strings.Cut(sc.Text(), " ")
		n, _ := strconv.Atoi(nText)
		if restock(items, name, n) {
			fmt.Println("ok")
		} else {
			fmt.Println("missing", name)
		}
	}
	for _, it := range items {
		fmt.Println(it.Name, it.Qty)
	}
}
```

```tests
in:
tea=5 rice=2
tea 3
out:
ok
tea 8
rice 2
---
in:
a=1
b 1
a 1
a 1
out:
missing b
ok
ok
a 3
---
in:
x=0
out:
x 0
```

<!-- explain -->
**Teori.** Slice-nya berisi pointer, jadi variabel loop `it` adalah salinan pointer yang tetap menunjuk ke `Item` bersama; `it.Qty += n` memperbarui item yang asli. Dengan `[]Item`, variabel loop akan menjadi salinan struct dan perubahannya hilang.

**Praktik.** Kembali begitu item ditemukan. `&Item{…}` membuat item dan mengambil alamatnya dalam satu langkah; Go menjaganya tetap hidup selama pointernya ada.
<!-- /task -->

<!-- task -->
## Sub-slice yang aman

Input berisi angka-angka. Pecah menjadi `left` (separuh pertama, dibulatkan ke bawah) dan `right` (sisanya) sehingga menambah ke `left` tidak pernah menimpa `right`. Tambahkan `-1` ke `left` dan `-2` ke `right`, lalu cetak `left`, `right`, dan angka-angka aslinya dengan `fmt.Println`.

```go starter
package main

import "fmt"

func split(nums []int) (left, right []int) {
	// tulis kodemu di sini
	half := len(nums) / 2
	return nums[:half], nums[half:]
}

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	orig := append([]int(nil), nums...)
	left, right := split(nums)
	left = append(left, -1)
	right = append(right, -2)
	fmt.Println(left)
	fmt.Println(right)
	fmt.Println(orig)
}
```

```go solution
package main

import "fmt"

func split(nums []int) (left, right []int) {
	half := len(nums) / 2
	return nums[:half:half], nums[half:]
}

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	orig := append([]int(nil), nums...)
	left, right := split(nums)
	left = append(left, -1)
	right = append(right, -2)
	fmt.Println(left)
	fmt.Println(right)
	fmt.Println(orig)
}
```

```tests
in:
1 2 3 4
out:
[1 2 -1]
[3 4 -2]
[1 2 3 4]
---
in:
5 6 7
out:
[5 -1]
[6 7 -2]
[5 6 7]
---
in:
9
out:
[-1]
[9 -2]
[9]
```

<!-- explain -->
**Teori.** `nums[:half]` punya kapasitas sisa yang menjangkau elemen-elemen `right`, sehingga `append(left, -1)` akan menimpa `right[0]`. Full slice expression `nums[:half:half]` membatasi kapasitasnya, memaksa `append` mengalokasikan array baru.

**Praktik.** Kode awal memperlihatkan bug-nya: jalankan dan lihat `right` berubah. Satu indeks tambahan memperbaikinya; `slices.Clone` juga bisa, tetapi selalu menyalin.
<!-- /task -->
