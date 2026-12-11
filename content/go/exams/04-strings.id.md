---
title: Ujian: String dan teks
---

<!-- quiz -->
1. Berapa `len("héllo")`?
   - [ ] 5
   - [x] 6
   - [ ] 4
   > `é` memakai dua byte di UTF-8.
2. Apa hasil `strings.Fields("  a  b ")`?
   - [x] `[a b]`
   - [ ] `["" "" a "" b ""]`
   - [ ] `[a  b]`
   > Ia memecah di setiap rangkaian spasi.
3. Mana yang efisien untuk membangun string panjang di dalam loop?
   - [ ] `s += piece`
   - [x] `strings.Builder`
   - [ ] `fmt.Println`
   > Ia menghindari penyalinan di setiap penambahan.
<!-- /quiz -->

<!-- task -->
## Huruf awal kapital

Untuk setiap baris, cetak dalam bentuk huruf awal kapital: kata-kata dipisah spasi apa pun; setiap kata mendapat huruf pertama kapital dan sisanya huruf kecil; kata digabung dengan satu spasi. Bekerjalah dengan rune agar huruf seperti `é` tertangani.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func titleCase(s string) string {
	// tulis kodemu di sini
	return s
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(titleCase(sc.Text()))
	}
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"unicode"
)

func titleCase(s string) string {
	words := strings.Fields(s)
	for i, w := range words {
		r := []rune(strings.ToLower(w))
		r[0] = unicode.ToUpper(r[0])
		words[i] = string(r)
	}
	return strings.Join(words, " ")
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		fmt.Println(titleCase(sc.Text()))
	}
}
```

```tests
in:
nasi goreng spesial
out:
Nasi Goreng Spesial
---
in:
  hELLO   wORLD  
out:
Hello World
---
in:
éclair au chocolat
GO
out:
Éclair Au Chocolat
Go
```

<!-- explain -->
**Teori.** String adalah byte; mengubah *karakter* pertama dengan aman berarti mengonversi ke `[]rune`, mengubahnya, lalu mengonversi kembali. `strings.Fields` tidak pernah mengembalikan kata kosong, jadi `r[0]` selalu ada.

**Praktik.** Ubah seluruh kata ke huruf kecil lebih dulu, lalu ubah rune pertama ke huruf kapital dengan `unicode.ToUpper`. Memberi nilai ke `words[i]` (bukan ke variabel loop) memperbarui slice-nya.
<!-- /task -->

<!-- task -->
## Palindrom

Untuk setiap baris, abaikan semua yang bukan huruf atau angka dan abaikan huruf besar kecil. Cetak `yes` jika yang tersisa terbaca sama dari belakang, selain itu `no`. Baris tanpa huruf atau angka dihitung `yes`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func isPalindrome(s string) bool {
	// tulis kodemu di sini
	return false
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		if isPalindrome(sc.Text()) {
			fmt.Println("yes")
		} else {
			fmt.Println("no")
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
	"unicode"
)

func isPalindrome(s string) bool {
	var r []rune
	for _, c := range s {
		if unicode.IsLetter(c) || unicode.IsDigit(c) {
			r = append(r, unicode.ToLower(c))
		}
	}
	for i, j := 0, len(r)-1; i < j; i, j = i+1, j-1 {
		if r[i] != r[j] {
			return false
		}
	}
	return true
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		if isPalindrome(sc.Text()) {
			fmt.Println("yes")
		} else {
			fmt.Println("no")
		}
	}
}
```

```tests
in:
Kasur ini rusak
out:
yes
---
in:
A man, a plan, a canal: Panama!
hello
out:
yes
no
---
in:
?!
Été
out:
yes
yes
```

<!-- explain -->
**Teori.** Range atas string menghasilkan rune, sehingga huruf beraksen tetap utuh. `unicode.IsLetter`, `IsDigit`, dan `ToLower` bekerja untuk setiap aksara, bukan hanya ASCII.

**Praktik.** Simpan hanya rune yang relevan, lalu bandingkan dari kedua ujung menuju tengah dengan dua indeks. `for` di Go mengizinkan dua variabel diperbarui bersama: `i, j = i+1, j-1`.
<!-- /task -->
