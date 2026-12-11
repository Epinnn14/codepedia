---
title: String dan teks
level: beginner
minutes: 20
summary: String sebagai byte UTF-8, rune, len versus menghitung karakter, paket strings, membangun teks dengan strings.Builder, dan raw string literal.
---

## String adalah byte

`string` di Go adalah rangkaian **byte** yang tidak bisa diubah, hampir selalu berupa teks UTF-8. `len(s)` menghitung byte, bukan karakter: `é` memakai dua byte dan emoji empat. Mengindeks `s[i]` menghasilkan sebuah byte. Untuk bekerja dengan karakter, pakai **rune** (code point Unicode): `range` atas string menghasilkan rune, dan `utf8.RuneCountInString` menghitungnya.

```go run
package main

import (
	"fmt"
	"unicode/utf8"
)

func main() {
	word := "kopi☕"
	fmt.Println(len(word), utf8.RuneCountInString(word))
	fmt.Println(word[0], string(word[0]))
	for i, r := range "héllo" {
		fmt.Printf("%d:%c ", i, r)
	}
	fmt.Println()
	runes := []rune(word)
	fmt.Println(string(runes[len(runes)-1]))
}
```
```output
7 5
107 k
0:h 1:é 3:l 4:l 5:o 
☕
```

Indeksnya melompat dari 1 ke 3 karena `é` menempati byte 1 dan 2. Mengonversi ke `[]rune` memberi satu elemen per karakter, yang kamu butuhkan untuk membalik atau memotong berdasarkan karakter.

## Paket strings

| Fungsi | Fungsinya |
| --- | --- |
| `strings.ToUpper`, `ToLower` | mengubah huruf besar kecil |
| `strings.TrimSpace`, `Trim(s, cut)` | membuang karakter di sekelilingnya |
| `strings.Contains`, `HasPrefix`, `HasSuffix` | menguji keberadaan teks |
| `strings.Index(s, sub)` | posisi, atau -1 |
| `strings.Split`, `Fields`, `Join` | teks menjadi slice dan sebaliknya (`Fields` memecah di spasi apa pun) |
| `strings.ReplaceAll`, `Repeat` | mengganti atau mengulang |
| `strings.EqualFold` | perbandingan tanpa membedakan huruf besar kecil |

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	raw := "  Nasi Goreng, Mie Ayam, Sate  "
	menu := strings.Split(strings.TrimSpace(raw), ", ")
	fmt.Println(menu, len(menu))
	fmt.Println(strings.Join(menu, " | "))
	fmt.Println(strings.Contains(raw, "Sate"), strings.Index(raw, "Mie"), strings.HasPrefix(menu[0], "Nasi"))
	fmt.Println(strings.Fields("  a   b c "), strings.ToUpper("go"), strings.Repeat("ab", 3))
	fmt.Println(strings.ReplaceAll("a-b-c", "-", "/"), strings.EqualFold("Go", "GO"))
}
```
```output
[Nasi Goreng Mie Ayam Sate] 3
Nasi Goreng | Mie Ayam | Sate
true 15 true
[a b c] GO ababab
a/b/c true
```

`fmt.Println` menampilkan slice berisi string sebagai `[Nasi Goreng Mie Ayam Sate]`, tanpa tanda kutip; pakai `%q` untuk melihat setiap elemen dalam tanda kutip.

## Membangun string

String tidak bisa diubah, jadi `s += potongan` di dalam loop menyalin seluruh string setiap kali. `strings.Builder` menambahkan dengan efisien. `fmt.Sprintf` memformat menjadi string alih-alih mencetaknya.

```go run
package main

import (
	"fmt"
	"strings"
)

func main() {
	var b strings.Builder
	for i := 1; i <= 3; i++ {
		fmt.Fprintf(&b, "row %d;", i)
	}
	b.WriteString(" done")
	fmt.Println(b.String())

	line := fmt.Sprintf("%-8s|%6.2f|%q", "tea", 4500.5, "hi")
	fmt.Println(line, len(line))
	fmt.Printf("%q\n", []string{"a b", "c"})
}
```
```output
row 1;row 2;row 3; done
tea     |4500.50|"hi" 21
["a b" "c"]
```

## Raw string dan membandingkan

String dengan backquote (`` `C:\path\n` ``) bersifat **raw**: tanpa escape, dan bisa terdiri dari beberapa baris; berguna untuk regular expression, JSON, dan path file. String dibandingkan dengan `==` dan `<` byte demi byte.

```go run
package main

import "fmt"

func main() {
	path := `C:\new\table`
	json := `{
  "name": "Sari"
}`
	fmt.Println(path)
	fmt.Println(json)
	fmt.Println("go" == "go", "Go" < "go")
}
```
```output
C:\new\table
{
  "name": "Sari"
}
true true
```

<!-- quiz -->
1. Berapa `len("é")`?
   - [ ] 1
   - [x] 2
   - [ ] Tidak terkompilasi
   > `len` menghitung byte UTF-8.
2. Apa yang diberikan `for i, r := range s`?
   - [x] Posisi byte dan rune
   - [ ] Nomor karakter dan byte
   - [ ] Baris dan kolom
   > `i` melompati karakter multi-byte.
3. Mengapa memakai `strings.Builder` di dalam loop?
   - [ ] `+=` tidak bekerja pada string
   - [x] Ia menghindari penyalinan seluruh string setiap kali menambah
   - [ ] Ia mengurutkan teksnya
   > String tidak bisa diubah.
4. Mana yang memecah `"  a   b "` menjadi `[a b]`?
   - [ ] `strings.Split(s, " ")`
   - [x] `strings.Fields(s)`
   - [ ] `strings.Trim(s)`
   > `Split` akan mempertahankan string kosong di antara spasi.
<!-- /quiz -->
