---
title: Ujian: Perulangan
---

<!-- quiz -->
1. Mana loop tanpa akhir di Go?
   - [ ] `while true {}`
   - [x] `for {}`
   - [ ] `loop {}`
   > Keluar dengan break atau return.
2. Apa yang dilakukan `break outer` di dalam loop bersarang?
   - [x] Keluar dari loop berlabel `outer`
   - [ ] Keluar dari program
   - [ ] Tidak ada
   > Label menamai loop untuk break dan continue.
3. Mengapa mengurutkan kunci map sebelum mencetak dalam loop?
   - [ ] Map lambat
   - [x] Urutan range atas map tidak ditentukan
   - [ ] fmt mewajibkannya
   > Mengurutkan membuat output stabil.
<!-- /quiz -->

<!-- task -->
## FizzBuzz dalam rentang

Input berisi `dari sampai`. Untuk setiap angka dari `dari` naik sampai `sampai` (inklusif), cetak `FizzBuzz` jika habis dibagi 15, `Fizz` jika habis dibagi 3, `Buzz` jika habis dibagi 5, selain itu angkanya. Jangan cetak apa pun jika `dari > sampai`.

```go starter
package main

import "fmt"

func main() {
	var from, to int
	fmt.Scan(&from, &to)
	// tulis kodemu di sini
	fmt.Println(from, to)
}
```

```go solution
package main

import "fmt"

func main() {
	var from, to int
	fmt.Scan(&from, &to)
	for n := from; n <= to; n++ {
		switch {
		case n%15 == 0:
			fmt.Println("FizzBuzz")
		case n%3 == 0:
			fmt.Println("Fizz")
		case n%5 == 0:
			fmt.Println("Buzz")
		default:
			fmt.Println(n)
		}
	}
}
```

```tests
in:
9 15
out:
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
---
in:
1 2
out:
1
2
---
in:
5 3
out:

```

<!-- explain -->
**Teori.** `for` tiga bagian yang kondisinya salah sejak awal tidak pernah menjalankan isinya, sehingga `dari > sampai` tertangani dengan sendirinya. `switch` tanpa nilai memeriksa case berurutan.

**Praktik.** Uji 15 sebelum 3 dan 5. Kode awal mencetak kedua angka hanya agar terkompilasi; ganti baris itu dengan loop-nya.
<!-- /task -->

<!-- task -->
## Kata pertama yang berulang

Baca kata-kata (tanpa membedakan huruf besar kecil) dari semua baris. Cetak kata pertama yang muncul untuk kedua kalinya, dalam huruf kecil, beserta posisi (mulai 1) kemunculan kedua itu: `<kata> at <posisi>`. Jika tidak ada yang berulang, cetak `no repeats`.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	seen := map[string]bool{}
	answer := "no repeats"
	// tulis kodemu di sini
	_ = seen
	_ = sc
	fmt.Println(answer)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	seen := map[string]bool{}
	answer := "no repeats"
	for pos := 1; sc.Scan(); pos++ {
		w := strings.ToLower(sc.Text())
		if seen[w] {
			answer = fmt.Sprintf("%s at %d", w, pos)
			break
		}
		seen[w] = true
	}
	fmt.Println(answer)
}
```

```tests
in:
the cat saw The dog
out:
the at 4
---
in:
one two
three two one
out:
two at 4
---
in:
all different words
out:
no repeats
```

<!-- explain -->
**Teori.** `sc.Split(bufio.ScanWords)` membuat scanner mengembalikan satu kata setiap kali, lintas baris. `map[string]bool` menjawab "sudah pernah terlihat?" dan nilai nolnya `false` mencakup kata baru.

**Praktik.** Sebuah `for` bisa menggabungkan penghitung dengan kondisi `Scan()`. `break` berhenti di pengulangan pertama, sehingga sisa input tidak pernah dibaca.
<!-- /task -->
