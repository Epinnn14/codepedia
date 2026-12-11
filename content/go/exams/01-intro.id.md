---
title: Ujian: Pengenalan dan program pertama
---

<!-- quiz -->
1. Baris mana yang wajib ada di setiap program Go yang bisa dijalankan?
   - [x] `package main` dan `func main()`
   - [ ] `import "os"`
   - [ ] `#include`
   > Eksekusi dimulai di main dalam paket main.
2. Apa yang dilakukan Go terhadap variabel lokal yang tidak dipakai?
   - [ ] Mengabaikannya
   - [x] Menolak mengompilasi
   - [ ] Mencetak peringatan saat berjalan
   > Pakai atau berikan ke `_`.
3. Apa yang tercetak sebelum panic?
   - [ ] Tidak ada, output dibuang
   - [x] Semua yang sudah dicetak sampai titik itu
   - [ ] Hanya error
   > Pesan panic menyusul output sebelumnya.
<!-- /quiz -->

<!-- task -->
## Kartu ucapan

Baca nama dari baris pertama lalu cetak tepat tiga baris: `Hello, <nama>!`, `Welcome to Go.`, dan `<nama> has <n> letters.` dengan `n` menghitung karakter (rune), bukan byte.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	// tulis kodemu di sini
	fmt.Println(name)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"unicode/utf8"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	fmt.Printf("Hello, %s!\n", name)
	fmt.Println("Welcome to Go.")
	fmt.Printf("%s has %d letters.\n", name, utf8.RuneCountInString(name))
}
```

```tests
in:
Sari
out:
Hello, Sari!
Welcome to Go.
Sari has 4 letters.
---
in:
Budi Santoso
out:
Hello, Budi Santoso!
Welcome to Go.
Budi Santoso has 12 letters.
---
in:
Zoë
out:
Hello, Zoë!
Welcome to Go.
Zoë has 3 letters.
```

<!-- explain -->
**Teori.** `bufio.Scanner` membaca standard input baris demi baris; `Text()` memberikan barisnya tanpa karakter baris baru. `len` menghitung byte, sehingga `ë` terhitung dua kali; `utf8.RuneCountInString` menghitung karakter.

**Praktik.** `Printf` butuh `\n` yang eksplisit. Setiap import harus dipakai: menambahkan `unicode/utf8` benar hanya karena solusinya memanggilnya.
<!-- /task -->

<!-- task -->
## Nama dalam kotak

Baca sebuah nama lalu cetak di dalam kotak: baris berisi `+`, lalu `-` diulang (jumlah karakter + 2) kali, lalu `+`; baris `| <nama> |`; dan baris pertama lagi. Hitung karakter sebagai rune.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	// tulis kodemu di sini
	fmt.Println(name)
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
	"unicode/utf8"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	name := sc.Text()
	border := "+" + strings.Repeat("-", utf8.RuneCountInString(name)+2) + "+"
	fmt.Println(border)
	fmt.Println("| " + name + " |")
	fmt.Println(border)
}
```

```tests
in:
Sari
out:
+------+
| Sari |
+------+
---
in:
Go
out:
+----+
| Go |
+----+
---
in:
Zoë A
out:
+-------+
| Zoë A |
+-------+
```

<!-- explain -->
**Teori.** `strings.Repeat` membangun garis tepi dan `+` menggabungkan string. Lebarnya harus menghitung karakter, bukan byte, itulah sebabnya dipakai `utf8.RuneCountInString` alih-alih `len`.

**Praktik.** Hitung garis tepinya sekali lalu cetak dua kali. Setiap import yang kamu tambahkan harus dipakai, kalau tidak program tidak akan terkompilasi.
<!-- /task -->
