---
title: Ujian: Variabel, nilai, dan tipe
---

<!-- quiz -->
1. Apa nilai nol dari `string`?
   - [ ] `nil`
   - [x] `""`
   - [ ] `"0"`
   > Setiap tipe punya nilai nol yang bisa dipakai.
2. Mana yang mengonversi int `n` menjadi float64?
   - [ ] `n.(float64)`
   - [x] `float64(n)`
   - [ ] `(float64) n`
   > Konversi ditulis `T(nilai)`.
3. Apa yang dikembalikan `strconv.Atoi("12px")`?
   - [ ] 12, nil
   - [x] 0 dan error yang bukan nil
   - [ ] Panic
   > Periksa error-nya sebelum memakai angkanya.
<!-- /quiz -->

<!-- task -->
## Angka yang aman

Untuk setiap baris input cetak `<n> doubled is <2n>` jika barisnya bilangan bulat (pakai `strconv.Atoi`), selain itu `"<teks>" is not a number` (teksnya dalam tanda kutip ganda, seperti yang dicetak `%q`).

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func describe(line string) string {
	// tulis kodemu di sini
	return line
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(sc.Text()))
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
)

func describe(line string) string {
	n, err := strconv.Atoi(line)
	if err != nil {
		return fmt.Sprintf("%q is not a number", line)
	}
	return fmt.Sprintf("%d doubled is %d", n, n*2)
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(describe(sc.Text()))
	}
}
```

```tests
in:
21
out:
21 doubled is 42
---
in:
abc
-4
out:
"abc" is not a number
-4 doubled is -8
---
in:
3.5

x
out:
"3.5" is not a number
"" is not a number
"x" is not a number
```

<!-- explain -->
**Teori.** Konversi dari teks bisa gagal, jadi `strconv.Atoi` mengembalikan `(int, error)`. Go tidak pernah menebak: `"3.5"` bukan `int`, dan baris kosong juga bukan angka.

**Praktik.** Periksa `err != nil` lebih dulu dan kembali lebih awal; jalur normal tetap di kiri. `%q` memberi tanda kutip pada teks dan meng-escape apa pun yang tidak biasa.
<!-- /task -->

<!-- task -->
## Ukuran satuan

Definisikan konstanta `KB`, `MB`, dan `GB` dengan `iota` (1024, 1024², 1024³). Untuk setiap baris input yang berisi jumlah byte, cetak dalam satuan terbesar yang dicapainya sebagai `<nilai dengan 1 desimal> <satuan>`, atau `<n> B` di bawah 1 KB.

```go starter
package main

import "fmt"

func human(n int64) string {
	// tulis kodemu di sini
	return fmt.Sprintf("%d B", n)
}

func main() {
	for {
		var n int64
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		fmt.Println(human(n))
	}
}
```

```go solution
package main

import "fmt"

const (
	KB = 1 << (10 * (iota + 1))
	MB
	GB
)

func human(n int64) string {
	switch {
	case n >= GB:
		return fmt.Sprintf("%.1f GB", float64(n)/GB)
	case n >= MB:
		return fmt.Sprintf("%.1f MB", float64(n)/MB)
	case n >= KB:
		return fmt.Sprintf("%.1f KB", float64(n)/KB)
	}
	return fmt.Sprintf("%d B", n)
}

func main() {
	for {
		var n int64
		if _, err := fmt.Scan(&n); err != nil {
			break
		}
		fmt.Println(human(n))
	}
}
```

```tests
in:
512
out:
512 B
---
in:
1536
1048576
out:
1.5 KB
1.0 MB
---
in:
3221225472
1023
out:
3.0 GB
1023 B
```

<!-- explain -->
**Teori.** `iota` menghitung 0, 1, 2 di blok `const`, dan setiap baris mengulang ekspresi sebelumnya, sehingga `1 << (10 * (iota + 1))` menghasilkan 1024, 1024², dan 1024³. Konstanta tanpa tipe bisa bercampur bebas dengan `int64` dan `float64`.

**Praktik.** Konversi ke `float64` sebelum membagi, kalau tidak pembagian bilangan bulat membuang pecahannya. Periksa satuan terbesar lebih dulu agar setiap nilai masuk tepat ke satu case.
<!-- /task -->
