---
title: Ujian: Map, dictionary, dan set
---

<!-- quiz -->
1. Apa yang diberikan `v, ok := m["x"]` ketika "x" tidak ada?
   - [ ] Panic
   - [x] Nilai nol dan `false`
   - [ ] `nil, nil`
   > Bentuk comma-ok membedakan "tidak ada" dari nol.
2. Mana tipe set yang umum di Go?
   - [x] `map[string]struct{}`
   - [ ] `set[string]`
   - [ ] `[]string`
   > Go tidak punya set bawaan.
3. Bagaimana mencetak entri map dengan urutan stabil di dalam loop?
   - [ ] Range atas map
   - [x] Range atas `slices.Sorted(maps.Keys(m))`
   - [ ] Pakai channel ber-buffer
   > Urutan iterasi map berubah-ubah.
<!-- /quiz -->

<!-- task -->
## Frekuensi kata

Baca semua kata, ubah ke huruf kecil, dan pangkas karakter `.,!?` dari kedua ujungnya; abaikan kata yang menjadi kosong. Cetak baris `kata jumlah`, dari yang paling sering dan A sampai Z jika seri.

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
	counts := map[string]int{}
	for sc.Scan() {
		// tulis kodemu di sini
	}
	fmt.Print("")
	_ = counts
}
```

```go solution
package main

import (
	"bufio"
	"cmp"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Split(bufio.ScanWords)
	counts := map[string]int{}
	for sc.Scan() {
		w := strings.Trim(strings.ToLower(sc.Text()), ".,!?")
		if w != "" {
			counts[w]++
		}
	}
	words := slices.Collect(maps.Keys(counts))
	slices.SortFunc(words, func(a, b string) int {
		return cmp.Or(cmp.Compare(counts[b], counts[a]), cmp.Compare(a, b))
	})
	for _, w := range words {
		fmt.Println(w, counts[w])
	}
}
```

```tests
in:
The cat. The hat!
out:
the 2
cat 1
hat 1
---
in:
Go, go, GO?
stop
out:
go 3
stop 1
---
in:
!!! ...
out:

```

<!-- explain -->
**Teori.** `counts[w]++` bekerja pada kunci yang tidak ada karena dimulai dari nilai nol 0. Map tidak berurutan, jadi kumpulkan kuncinya lalu urutkan dengan perbandingan dua tingkat.

**Praktik.** `strings.Trim(s, ".,!?")` membuang karakter-karakter itu hanya dari kedua ujung. Lewati kata yang kosong setelah dipangkas agar tanda baca yang berdiri sendiri tidak terhitung.
<!-- /task -->

<!-- task -->
## Irisan kelas

Dua baris mendaftar nama siswa yang mengambil dua kelas. Cetak `both: …`, `only first: …`, dan `only second: …` dengan nama terurut dan digabung `, `, atau `-` jika kosong. Pakai `map[string]struct{}` sebagai set.

```go starter
package main

import (
	"bufio"
	"fmt"
	"os"
	"strings"
)

type Set map[string]struct{}

func toSet(line string) Set {
	s := Set{}
	for _, name := range strings.Fields(line) {
		s[name] = struct{}{}
	}
	return s
}

func show(s Set) string {
	// tulis kodemu di sini
	return "-"
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	first := toSet(sc.Text())
	sc.Scan()
	second := toSet(sc.Text())
	fmt.Println("both:", show(first), len(second))
}
```

```go solution
package main

import (
	"bufio"
	"fmt"
	"maps"
	"os"
	"slices"
	"strings"
)

type Set map[string]struct{}

func toSet(line string) Set {
	s := Set{}
	for _, name := range strings.Fields(line) {
		s[name] = struct{}{}
	}
	return s
}

func show(s Set) string {
	if len(s) == 0 {
		return "-"
	}
	return strings.Join(slices.Sorted(maps.Keys(s)), ", ")
}

func filter(a, b Set, wantInB bool) Set {
	out := Set{}
	for name := range a {
		if _, ok := b[name]; ok == wantInB {
			out[name] = struct{}{}
		}
	}
	return out
}

func main() {
	sc := bufio.NewScanner(os.Stdin)
	sc.Scan()
	first := toSet(sc.Text())
	sc.Scan()
	second := toSet(sc.Text())
	fmt.Println("both:", show(filter(first, second, true)))
	fmt.Println("only first:", show(filter(first, second, false)))
	fmt.Println("only second:", show(filter(second, first, false)))
}
```

```tests
in:
ana budi cici
cici dedi ana
out:
both: ana, cici
only first: budi
only second: dedi
---
in:
x y
x y
out:
both: x, y
only first: -
only second: -
---
in:
a
b
out:
both: -
only first: a
only second: b
```

<!-- explain -->
**Teori.** Map dengan nilai struct kosong adalah set di Go: keanggotaan diperiksa dengan lookup comma-ok, dan nilainya tidak memakan memori. Irisan dan selisih adalah loop atas satu set yang menguji keanggotaan di set lainnya.

**Praktik.** Satu helper dengan flag `wantInB` menghitung irisan sekaligus selisih. `slices.Sorted(maps.Keys(s))` mengubah set menjadi slice terurut agar outputnya stabil.
<!-- /task -->
