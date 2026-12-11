---
title: Ujian: Operator dan ekspresi
---

<!-- quiz -->
1. Berapa `-7 / 2` untuk int?
   - [ ] -4
   - [x] -3
   - [ ] -3,5
   > Pembagian bilangan bulat dipotong ke arah nol.
2. Apakah `x := y++` Go yang sah?
   - [ ] Ya
   - [x] Tidak, `++` adalah pernyataan
   - [ ] Hanya untuk float
   > Tulis `y++` di barisnya sendiri.
3. Apa yang diperiksa `perm & Write != 0`?
   - [x] Apakah bit Write menyala
   - [ ] Apakah perm sama dengan Write
   - [ ] Tidak ada yang berguna
   > `&` hanya menyisakan bit yang menyala di keduanya.
<!-- /quiz -->

<!-- task -->
## Uang kembalian dalam koin

Baca jumlah rupiah. Dengan memakai koin 1000 sebanyak mungkin, lalu 500, lalu 100, cetak satu baris per jenis koin yang dipakai sebagai `<koin> x <jumlah>`, dari yang terbesar, lalu `rest <r>` (selalu dicetak).

```go starter
package main

import "fmt"

func main() {
	var amount int
	fmt.Scan(&amount)
	coins := []int{1000, 500, 100}
	// tulis kodemu di sini
	_ = coins
	fmt.Println("rest", amount)
}
```

```go solution
package main

import "fmt"

func main() {
	var amount int
	fmt.Scan(&amount)
	coins := []int{1000, 500, 100}
	for _, c := range coins {
		if n := amount / c; n > 0 {
			fmt.Printf("%d x %d\n", c, n)
		}
		amount %= c
	}
	fmt.Println("rest", amount)
}
```

```tests
in:
2750
out:
1000 x 2
500 x 1
100 x 2
rest 50
---
in:
99
out:
rest 99
---
in:
600
out:
500 x 1
100 x 1
rest 0
```

<!-- explain -->
**Teori.** Dengan bilangan bulat, `/` adalah pembagian bulat dan `%` sisanya: tepat dua angka yang dibutuhkan mesin kembalian. `%=` memperbarui jumlahnya di tempat.

**Praktik.** Bentuk `if n := …; n > 0` menjaga `n` tetap lokal di pemeriksaan itu. `_ = coins` di kode awal hanya ada agar terkompilasi; hapus begitu kamu memakai `coins`.
<!-- /task -->

<!-- task -->
## Izin akses

Definisikan flag `Read = 1`, `Write = 2`, `Exec = 4` dengan `iota`. Setiap baris input berisi angka izin (0 sampai 7) diikuti aksi (`add` atau `remove`) dan nama flag (`read`, `write`, `exec`). Terapkan aksinya lalu cetak hasilnya sebagai huruf `rwx` dengan `-` untuk flag yang tidak ada, misalnya `r-x`.

```go starter
package main

import "fmt"

func apply(perm int, action, flag string) int {
	// tulis kodemu di sini
	return perm
}

func show(perm int) string {
	return fmt.Sprint(perm)
}

func main() {
	for {
		var perm int
		var action, flag string
		if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
			break
		}
		fmt.Println(show(apply(perm, action, flag)))
	}
}
```

```go solution
package main

import "fmt"

const (
	Read = 1 << iota
	Write
	Exec
)

var flags = map[string]int{"read": Read, "write": Write, "exec": Exec}

func apply(perm int, action, flag string) int {
	if action == "add" {
		return perm | flags[flag]
	}
	return perm &^ flags[flag]
}

func show(perm int) string {
	out := []byte("---")
	if perm&Read != 0 {
		out[0] = 'r'
	}
	if perm&Write != 0 {
		out[1] = 'w'
	}
	if perm&Exec != 0 {
		out[2] = 'x'
	}
	return string(out)
}

func main() {
	for {
		var perm int
		var action, flag string
		if _, err := fmt.Scan(&perm, &action, &flag); err != nil {
			break
		}
		fmt.Println(show(apply(perm, action, flag)))
	}
}
```

```tests
in:
5 add write
out:
rwx
---
in:
7 remove exec
0 add read
out:
rw-
r--
---
in:
4 remove write
2 add write
out:
--x
-w-
```

<!-- explain -->
**Teori.** Setiap izin adalah satu bit: `|` menyalakan bit, `&^` (and not) mematikannya, dan `perm&Flag != 0` mengujinya. `1 << iota` menghasilkan pangkat dua 1, 2, 4.

**Praktik.** Map dari nama ke flag menjaga `apply` tetap pendek. Bangun teksnya dalam slice byte yang diawali `---` lalu isi hurufnya; menghapus flag yang tidak menyala tidak mengubah apa pun.
<!-- /task -->
