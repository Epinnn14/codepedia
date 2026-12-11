---
title: Ujian: Input dan output
---

<!-- quiz -->
1. Verb mana yang membuat string rata kiri dalam 10 karakter?
   - [ ] `%10s`
   - [x] `%-10s`
   - [ ] `%s10`
   > Tanda minus berarti rata kiri.
2. Apa yang dikembalikan `sc.Text()` untuk baris input kosong?
   - [x] `""`
   - [ ] `nil`
   - [ ] Ia melewati barisnya
   > Scan mengembalikan true; barisnya hanya kosong.
3. Ke mana `fmt.Fprintln(os.Stderr, …)` menulis?
   - [ ] Standard output
   - [x] Standard error
   - [ ] File bernama Stderr
   > Pakai untuk pesan diagnostik.
<!-- /quiz -->

<!-- task -->
## Struk

Setiap baris berisi `item harga jumlah`. Cetak satu baris per item: nama rata kiri dalam 10 karakter, lalu `jumlah x harga` rata kiri dalam 10, lalu total baris rata kanan dalam 10. Akhiri dengan 30 `-` dan `TOTAL` rata kiri dalam 20 diikuti total keseluruhan rata kanan dalam 10.

```go starter
package main

import "fmt"

func main() {
	total := 0
	for {
		var name string
		var price, qty int
		if _, err := fmt.Scan(&name, &price, &qty); err != nil {
			break
		}
		// tulis kodemu di sini
	}
	fmt.Println(total)
}
```

```go solution
package main

import (
	"fmt"
	"strings"
)

func main() {
	total := 0
	for {
		var name string
		var price, qty int
		if _, err := fmt.Scan(&name, &price, &qty); err != nil {
			break
		}
		sum := price * qty
		total += sum
		fmt.Printf("%-10s%-10s%10d\n", name, fmt.Sprintf("%d x %d", qty, price), sum)
	}
	fmt.Println(strings.Repeat("-", 30))
	fmt.Printf("%-20s%10d\n", "TOTAL", total)
}
```

```tests
in:
tea 5000 2
cake 18000 1
out:
tea       2 x 5000       10000
cake      1 x 18000      18000
------------------------------
TOTAL                    28000
---
in:
rice 12000 3
out:
rice      3 x 12000      36000
------------------------------
TOTAL                    36000
---
in:
a 1 1
b 2 2
c 3 3
out:
a         1 x 1              1
b         2 x 2              4
c         3 x 3              9
------------------------------
TOTAL                       14
```

<!-- explain -->
**Teori.** Lebar dan perataan ada di dalam verb: `%-10s` mengisi di kanan, `%10d` di kiri. `fmt.Sprintf` membangun kolom tengah sebagai satu string agar bisa diisi sebagai satu kesatuan.

**Praktik.** `fmt.Scan` membaca tiga nilai per item dan mengembalikan error di akhir input, yang mengakhiri loop. Simpan `total` berjalan di luar loop.
<!-- /task -->

<!-- task -->
## Statistik

Baca bilangan bulat yang dipisah spasi atau baris baru. Cetak `count <n>`, `min <a>`, `max <b>`, dan `mean <m>` dengan rata-rata 2 desimal. Jika tidak ada angka, cetak hanya `no data`.

```go starter
package main

import "fmt"

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	// tulis kodemu di sini
	fmt.Println(len(nums))
}
```

```go solution
package main

import (
	"fmt"
	"slices"
)

func main() {
	var nums []int
	for {
		var n int
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		nums = append(nums, n)
	}
	if len(nums) == 0 {
		fmt.Println("no data")
		return
	}
	sum := 0
	for _, n := range nums {
		sum += n
	}
	fmt.Println("count", len(nums))
	fmt.Println("min", slices.Min(nums))
	fmt.Println("max", slices.Max(nums))
	fmt.Printf("mean %.2f\n", float64(sum)/float64(len(nums)))
}
```

```tests
in:
4 8 15
16 23 42
out:
count 6
min 4
max 42
mean 18.00
---
in:
7
out:
count 1
min 7
max 7
mean 7.00
---
in:
out:
no data
```

<!-- explain -->
**Teori.** `fmt.Scan` memperlakukan spasi dan baris baru sama, sehingga ia membaca angka bagaimanapun tata letaknya. `slices.Min` dan `slices.Max` panic pada slice kosong, jadi periksa panjangnya lebih dulu.

**Praktik.** Kembali lebih awal untuk kasus kosong. Konversi kedua operan ke `float64` sebelum membagi, kalau tidak rata-ratanya kehilangan pecahan.
<!-- /task -->
