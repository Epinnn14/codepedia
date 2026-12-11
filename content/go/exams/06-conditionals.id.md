---
title: Ujian: Percabangan
---

<!-- quiz -->
1. Apakah case switch di Go butuh `break`?
   - [ ] Ya
   - [x] Tidak, setiap case berakhir dengan sendirinya
   - [ ] Hanya yang terakhir
   > Pakai `fallthrough` untuk sengaja melanjutkan.
2. Apa itu `switch { case x < 0: … }`?
   - [ ] Error sintaks
   - [x] Switch atas `true`: case pertama yang benar dijalankan
   - [ ] Sebuah loop
   > Bagus untuk rentang.
3. Di mana `err` terlihat pada `if n, err := f(); err != nil { … }`?
   - [x] Hanya di rangkaian if/else
   - [ ] Di seluruh fungsi
   - [ ] Tidak di mana pun
   > Pernyataan pendek membatasi cakupan.
<!-- /quiz -->

<!-- task -->
## Harga tiket

Setiap baris berisi `umur hari` dengan hari `weekday` atau `weekend`. Di bawah 3 gratis (`0`), 3 sampai 12 harganya 20000, 60 ke atas 25000, selain itu 40000; akhir pekan menambah 10000 untuk tiket yang tidak gratis. Cetak harganya, atau `invalid` jika umurnya negatif atau di atas 130 atau harinya tidak dikenal.

```go starter
package main

import "fmt"

func price(age int, day string) (int, bool) {
	// tulis kodemu di sini
	return 0, false
}

func main() {
	for {
		var age int
		var day string
		if _, err := fmt.Scan(&age, &day); err != nil {
			break
		}
		if p, ok := price(age, day); ok {
			fmt.Println(p)
		} else {
			fmt.Println("invalid")
		}
	}
}
```

```go solution
package main

import "fmt"

func price(age int, day string) (int, bool) {
	if age < 0 || age > 130 || (day != "weekday" && day != "weekend") {
		return 0, false
	}
	var base int
	switch {
	case age < 3:
		return 0, true
	case age <= 12:
		base = 20000
	case age >= 60:
		base = 25000
	default:
		base = 40000
	}
	if day == "weekend" {
		base += 10000
	}
	return base, true
}

func main() {
	for {
		var age int
		var day string
		if _, err := fmt.Scan(&age, &day); err != nil {
			break
		}
		if p, ok := price(age, day); ok {
			fmt.Println(p)
		} else {
			fmt.Println("invalid")
		}
	}
}
```

```tests
in:
2 weekend
out:
0
---
in:
12 weekday
13 weekend
60 weekday
out:
20000
50000
25000
---
in:
30 holiday
-1 weekday
131 weekend
out:
invalid
invalid
invalid
```

<!-- explain -->
**Teori.** `switch` tanpa nilai memeriksa case dari atas ke bawah dan menjalankan yang pertama benar, sehingga pemeriksaan rentang terbaca seperti tabel. Mengembalikan `(int, bool)` adalah cara "comma-ok" untuk menandai input yang tidak sah.

**Praktik.** Validasi lebih dulu dan kembali lebih awal, lalu pilih harga dasar, lalu terapkan biaya akhir pekan di satu tempat. Tiket gratis kembali sebelum biaya tambahan.
<!-- /task -->

<!-- task -->
## Laporan nilai

Setiap baris berisi `nama skor`. Cetak `nama: nilai` dengan A untuk 85 ke atas, B untuk 70 ke atas, C untuk 55 ke atas, D di bawahnya. Jika skornya bukan bilangan bulat 0 sampai 100, cetak `nama: invalid score`. Pakai `strconv.Atoi` dan `switch`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func grade(scoreText string) string {
	// tulis kodemu di sini
	return "invalid score"
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		name, score, _ := strings.Cut(sc.Text(), " ")
		fmt.Printf("%s: %s\n", name, grade(score))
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

func grade(scoreText string) string {
	n, err := strconv.Atoi(scoreText)
	switch {
	case err != nil || n < 0 || n > 100:
		return "invalid score"
	case n >= 85:
		return "A"
	case n >= 70:
		return "B"
	case n >= 55:
		return "C"
	default:
		return "D"
	}
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	for sc.Scan() {
		name, score, _ := strings.Cut(sc.Text(), " ")
		fmt.Printf("%s: %s\n", name, grade(score))
	}
}
```

```tests
in:
Ana 92
out:
Ana: A
---
in:
Budi 70
Cici 54
Dedi 55
out:
Budi: B
Cici: D
Dedi: C
---
in:
Eka 101
Fajar x
out:
Eka: invalid score
Fajar: invalid score
```

<!-- explain -->
**Teori.** Case diperiksa berurutan, jadi taruh kasus error lebih dulu; case berikutnya lalu bisa menganggap `n` sah. Batasnya memakai `>=`, sehingga 85, 70, dan 55 masuk ke nilai yang lebih tinggi.

**Praktik.** `strings.Cut` memecah baris di spasi pertama. Menggabungkan error penguraian dan pemeriksaan rentang dalam satu case menjaga semua input yang tidak sah di satu jalur.
<!-- /task -->
