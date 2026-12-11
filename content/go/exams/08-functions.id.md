---
title: Ujian: Fungsi
---

<!-- quiz -->
1. Apa yang dikembalikan `func f() (int, error)`?
   - [ ] Objek tuple
   - [x] Dua nilai
   - [ ] Sebuah int atau sebuah error
   > Pemanggil menerima keduanya: `n, err := f()`.
2. Dalam urutan apa tiga pemanggilan yang di-defer berjalan?
   - [ ] Pertama ke terakhir
   - [x] Terakhir ke pertama
   - [ ] Acak
   > Defer membentuk stack.
3. Bagaimana mengoper slice `xs` ke `func sum(nums ...int)`?
   - [x] `sum(xs...)`
   - [ ] `sum(xs)`
   - [ ] `sum(&xs)`
   > `...` menyebarkan slice.
<!-- /quiz -->

<!-- task -->
## Min, maks, dan rata-rata

Tulis `stats(nums ...float64) (lo, hi, mean float64, ok bool)` yang mengembalikan `ok = false` ketika tidak ada angka. Setiap baris input berisi angka yang dipisah spasi; cetak `min maks rata-rata` masing-masing dengan 2 desimal, atau `empty` untuk baris kosong.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
	// tulis kodemu di sini
	return
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		var nums []float64
		for _, f := range strings.Fields(sc.Text()) {
			n, _ := strconv.ParseFloat(f, 64)
			nums = append(nums, n)
		}
		if lo, hi, mean, ok := stats(nums...); ok {
			fmt.Printf("%.2f %.2f %.2f\n", lo, hi, mean)
		} else {
			fmt.Println("empty")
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
	"strconv"
	"strings"
)

func stats(nums ...float64) (lo, hi, mean float64, ok bool) {
	if len(nums) == 0 {
		return
	}
	lo, hi = nums[0], nums[0]
	sum := 0.0
	for _, n := range nums {
		lo = min(lo, n)
		hi = max(hi, n)
		sum += n
	}
	return lo, hi, sum / float64(len(nums)), true
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		var nums []float64
		for _, f := range strings.Fields(sc.Text()) {
			n, _ := strconv.ParseFloat(f, 64)
			nums = append(nums, n)
		}
		if lo, hi, mean, ok := stats(nums...); ok {
			fmt.Printf("%.2f %.2f %.2f\n", lo, hi, mean)
		} else {
			fmt.Println("empty")
		}
	}
}
```

```tests
in:
3 9 6
out:
3.00 9.00 6.00
---
in:
2.5

-1 1
out:
2.50 2.50 2.50
empty
-1.00 1.00 0.00
---
in:
10 20 30 40
out:
10.00 40.00 25.00
```

<!-- explain -->
**Teori.** Hasil bernama dimulai dari nilai nolnya, jadi `return` tanpa nilai di kasus kosong menghasilkan `0, 0, 0, false`. Parameter variadic menerima slice; `nums...` mengoper slice yang sudah ada kepadanya.

**Praktik.** Isi awal `lo` dan `hi` dengan elemen pertama, lalu gabungkan sisanya dengan `min` dan `max` bawaan. Flag `ok` membuat pemanggil bisa membedakan "tidak ada data" dari nol yang sungguhan.
<!-- /task -->

<!-- task -->
## Rekening dengan closure

Tulis `makeAccount(start int) (deposit func(int), withdraw func(int) bool, balance func() int)`. `withdraw` mengembalikan `false` dan tidak mengubah apa pun ketika saldonya kurang. Input: saldo awal, lalu baris `d <n>` atau `w <n>`. Setelah setiap perintah cetak saldonya, atau `refused`.

```go starter
package main

import "fmt"

func makeAccount(start int) (func(int), func(int) bool, func() int) {
	// tulis kodemu di sini
	return func(int) {}, func(int) bool { return false }, func() int { return start }
}

func main() {
	var start int
	fmt.Scan(&start)
	deposit, withdraw, balance := makeAccount(start)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		if cmd == "d" {
			deposit(n)
		} else if !withdraw(n) {
			fmt.Println("refused")
			continue
		}
		fmt.Println(balance())
	}
}
```

```go solution
package main

import "fmt"

func makeAccount(start int) (func(int), func(int) bool, func() int) {
	bal := start
	deposit := func(n int) { bal += n }
	withdraw := func(n int) bool {
		if n > bal {
			return false
		}
		bal -= n
		return true
	}
	balance := func() int { return bal }
	return deposit, withdraw, balance
}

func main() {
	var start int
	fmt.Scan(&start)
	deposit, withdraw, balance := makeAccount(start)
	for {
		var cmd string
		var n int
		if _, err := fmt.Scan(&cmd, &n); err != nil {
			break
		}
		if cmd == "d" {
			deposit(n)
		} else if !withdraw(n) {
			fmt.Println("refused")
			continue
		}
		fmt.Println(balance())
	}
}
```

```tests
in:
100
d 50
w 30
out:
150
120
---
in:
0
w 1
d 5
w 5
out:
refused
5
0
---
in:
10
w 10
w 1
out:
0
refused
```

<!-- explain -->
**Teori.** Ketiga closure berbagi satu variabel `bal`, yang tetap hidup setelah `makeAccount` kembali; tidak ada yang lain yang bisa menjangkaunya. Fungsi adalah nilai, sehingga bisa dikembalikan seperti hasil lainnya.

**Praktik.** Periksa sebelum mengubah keadaan, agar penarikan yang ditolak tidak mengubah `bal`. Mengembalikan beberapa fungsi jarang di Go sungguhan (struct dengan method lebih umum), tetapi ini menunjukkan closure dengan jelas.
<!-- /task -->
