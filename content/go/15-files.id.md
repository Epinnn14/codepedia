---
title: File dan format data
level: intermediate
minutes: 25
summary: Membaca dan menulis file dengan os dan bufio, menangani file yang tidak ada, io.Reader sebagai input universal, JSON dengan struct tag, dan CSV.
---

## File dengan os

`os.ReadFile` dan `os.WriteFile` menangani seluruh file sekaligus. Untuk file besar, `os.Open` mengembalikan `*os.File` (sebuah `io.Reader`) untuk dibaca baris demi baris dengan `bufio.Scanner`; selalu `defer f.Close()`. Sandbox browser di halaman ini tidak punya disk yang bisa ditulisi, jadi potongan kode pertama untuk dibaca; sisa pelajaran berjalan di sini karena bekerja pada `io.Reader` apa pun.

```go
package main

import (
	"bufio"
	"fmt"
	"log"
	"os"
)

func main() {
	err := os.WriteFile("notes.txt", []byte("first line\nsecond line\n"), 0o644)
	if err != nil {
		log.Fatal(err)
	}

	f, err := os.Open("notes.txt")
	if err != nil {
		log.Fatal(err)
	}
	defer f.Close()

	sc := bufio.NewScanner(f)
	for sc.Scan() {
		fmt.Println(sc.Text())
	}
	if err := sc.Err(); err != nil {
		log.Fatal(err)
	}

	out, _ := os.OpenFile("log.txt", os.O_APPEND|os.O_CREATE|os.O_WRONLY, 0o644)
	defer out.Close()
	fmt.Fprintln(out, "appended line")
}
```

`0o644` adalah izin Unix (pemilik bisa menulis, semua bisa membaca). `log.Fatal` mencetak error lalu keluar. File yang tidak ada adalah error biasa yang bisa kamu deteksi:

```go run
package main

import (
	"errors"
	"fmt"
	"io/fs"
	"os"
)

func main() {
	data, err := os.ReadFile("settings.json")
	switch {
	case errors.Is(err, fs.ErrNotExist):
		fmt.Println("no settings yet, using defaults")
	case err != nil:
		fmt.Println("cannot read settings:", err)
	default:
		fmt.Println(len(data), "bytes")
	}
}
```
```output
no settings yet, using defaults
```

## io.Reader: satu interface untuk setiap sumber

Tulis kode pengolahan terhadap `io.Reader`, bukan nama file. Dengan begitu fungsi yang sama bisa membaca file, standard input, body respons HTTP, atau, di tes, `strings.NewReader`.

```go run
package main

import (
	"bufio"
	"fmt"
	"io"
	"strings"
)

func wordCount(r io.Reader) (lines, words int, err error) {
	sc := bufio.NewScanner(r)
	for sc.Scan() {
		lines++
		words += len(strings.Fields(sc.Text()))
	}
	return lines, words, sc.Err()
}

func main() {
	text := "Go is simple\nand Go is fast\n"
	fmt.Println(wordCount(strings.NewReader(text)))
}
```
```output
2 7 <nil>
```

## JSON

`encoding/json` mengonversi antara nilai Go dan JSON. **Struct tag** seperti `` `json:"name"` `` memilih kunci JSON-nya; `omitempty` menghilangkan nilai nol. Hanya field yang diekspor (berhuruf kapital) yang dikodekan. `json.Unmarshal` mengisi struct dan mengabaikan kunci yang tidak dikenal; error-nya melaporkan sintaks atau tipe yang salah.

```go run
package main

import (
	"encoding/json"
	"fmt"
)

type Book struct {
	Title string   `json:"title"`
	Year  int      `json:"year"`
	Tags  []string `json:"tags,omitempty"`
	notes string   // unexported: never encoded
}

func main() {
	b := Book{Title: "Laskar Pelangi", Year: 2005, notes: "private"}
	out, _ := json.Marshal(b)
	fmt.Println(string(out))
	pretty, _ := json.MarshalIndent([]Book{b}, "", "  ")
	fmt.Println(string(pretty))

	var books []Book
	err := json.Unmarshal([]byte(`[{"title":"Bumi","year":2014,"tags":["novel"],"extra":1}]`), &books)
	fmt.Printf("%+v %v\n", books, err)

	var bad Book
	fmt.Println(json.Unmarshal([]byte(`{"title":"X","year":"2014"}`), &bad))
}
```
```output
{"title":"Laskar Pelangi","year":2005}
[
  {
    "title": "Laskar Pelangi",
    "year": 2005
  }
]
[{Title:Bumi Year:2014 Tags:[novel] notes:}] <nil>
json: cannot unmarshal string into Go struct field Book.year of type int
```

## CSV

`encoding/csv` membaca record sebagai `[]string` dan menangani field berkutip yang berisi koma, yang salah ditangani `strings.Split` biasa. Konversi setiap field sendiri dan laporkan baris yang salah.

```go run
package main

import (
	"encoding/csv"
	"fmt"
	"strconv"
	"strings"
)

func main() {
	data := `item,qty,price
tea,3,5000
"cake, chocolate",1,18000
rice,two,12000
`
	r := csv.NewReader(strings.NewReader(data))
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	revenue := 0
	for i, rec := range records[1:] {
		qty, err1 := strconv.Atoi(rec[1])
		price, err2 := strconv.Atoi(rec[2])
		if err1 != nil || err2 != nil {
			fmt.Printf("line %d: bad number in %q\n", i+2, rec)
			continue
		}
		fmt.Printf("%-18s %6d\n", rec[0], qty*price)
		revenue += qty * price
	}
	fmt.Println("revenue", revenue)
}
```
```output
tea                 15000
cake, chocolate     18000
line 4: bad number in ["rice" "two" "12000"]
revenue 33000
```

<!-- quiz -->
1. Mengapa `defer f.Close()` ditulis tepat setelah `os.Open` berhasil?
   - [ ] Close harus pertama
   - [x] Agar file ditutup apa pun cara fungsi itu kembali
   - [ ] Ia membuka file
   > Pemanggilan yang di-defer berjalan di setiap jalur kembali.
2. Apa yang dilakukan `json:"tags,omitempty"`?
   - [x] Menamai kuncinya `tags` dan menghilangkannya ketika kosong
   - [ ] Membuat field wajib
   - [ ] Mengenkripsi field
   > Tag mengatur bentuk JSON-nya.
3. Field mana yang dikodekan `json.Marshal`?
   - [ ] Semua field
   - [x] Hanya field yang diekspor (berhuruf kapital)
   - [ ] Hanya field bertag
   > Field yang tidak diekspor tidak terlihat oleh paket lain, termasuk encoding/json.
4. Mengapa menerima `io.Reader` alih-alih nama file?
   - [ ] File itu lambat
   - [x] Kode yang sama lalu bekerja untuk file, stdin, data jaringan, dan string tes
   - [ ] Reader diwajibkan Go
   > Ini juga membuat pengujian mudah.
<!-- /quiz -->
