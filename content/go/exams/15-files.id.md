---
title: Ujian: File dan format data
---

<!-- quiz -->
1. Mengapa menulis `defer f.Close()` setelah membuka file?
   - [ ] Untuk membukanya
   - [x] Untuk menutupnya di setiap jalur kembali
   - [ ] Hanya gaya opsional
   > Pemanggilan yang di-defer berjalan apa pun cara fungsi kembali.
2. Field mana yang disertakan `json.Marshal`?
   - [ ] Semua
   - [x] Yang diekspor
   - [ ] Hanya yang bertag
   > Field berhuruf kecil dilewati.
3. Mengapa memakai `encoding/csv` alih-alih `strings.Split`?
   - [ ] Lebih pendek
   - [x] Ia menangani field berkutip yang berisi koma
   - [ ] Ia mengurutkan baris
   > CSV sungguhan punya aturan kutipan.
<!-- /quiz -->

<!-- task -->
## Memvalidasi record JSON

Input berupa array JSON berisi objek dengan `name` dan `score`. Decode menjadi `[]Entry` (pakai `*int` untuk score agar score yang tidak ada bernilai `nil`). Cetak `<name>: <score>` untuk entri dengan nama tidak kosong dan score 0 sampai 100, lalu `<k> valid, <r> rejected`. Jika decode gagal, cetak `invalid input`.

```go starter
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
)

type Entry struct {
	// tulis kodemu di sini
}

func main() {
	data, _ := io.ReadAll(os.Stdin)
	var entries []Entry
	if err := json.Unmarshal(data, &entries); err != nil {
		fmt.Println("invalid input")
		return
	}
	fmt.Println(len(entries), "valid, 0 rejected")
}
```

```go solution
package main

import (
	"encoding/json"
	"fmt"
	"io"
	"os"
)

type Entry struct {
	Name  string `json:"name"`
	Score *int   `json:"score"`
}

func main() {
	data, _ := io.ReadAll(os.Stdin)
	var entries []Entry
	if err := json.Unmarshal(data, &entries); err != nil {
		fmt.Println("invalid input")
		return
	}
	valid := 0
	for _, e := range entries {
		if e.Name == "" || e.Score == nil || *e.Score < 0 || *e.Score > 100 {
			continue
		}
		fmt.Printf("%s: %d\n", e.Name, *e.Score)
		valid++
	}
	fmt.Printf("%d valid, %d rejected\n", valid, len(entries)-valid)
}
```

```tests
in:
[{"name":"Ana","score":90},{"name":"Budi"},{"name":"Cici","score":101}]
out:
Ana: 90
1 valid, 2 rejected
---
in:
{"name":"Ana"}
out:
invalid input
---
in:
[{"name":"","score":5},{"name":"X","score":0}]
out:
X: 0
1 valid, 1 rejected
```

<!-- explain -->
**Teori.** `json.Unmarshal` memeriksa tipe: objek di tempat yang mengharapkan array adalah error. `int` biasa tidak bisa membedakan "tidak ada" dari 0, tetapi `*int` tetap `nil` ketika kuncinya tidak ada.

**Praktik.** Struct tag memetakan kunci JSON ke field yang diekspor. `io.ReadAll(os.Stdin)` membaca seluruh input. Dereferensi dengan `*e.Score` hanya setelah memeriksa `nil`.
<!-- /task -->

<!-- task -->
## Total CSV

Input berupa CSV dengan header `item,qty,price`; item boleh berkutip dan berisi koma. Lewati baris yang qty atau price-nya bukan bilangan bulat, sambil mencetak `skip line <n>` (nomor baris input mulai 1). Lalu cetak baris `item,total` sebagai CSV (dengan `csv.Writer`, agar koma dikutip), diurutkan menurut total menurun.

```go starter
package main

import (
	"encoding/csv"
	"fmt"
	"os"
)

func main() {
	r := csv.NewReader(os.Stdin)
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	// tulis kodemu di sini
	fmt.Println(len(records))
}
```

```go solution
package main

import (
	"cmp"
	"encoding/csv"
	"fmt"
	"os"
	"slices"
	"strconv"
)

type row struct {
	item  string
	total int
}

func main() {
	r := csv.NewReader(os.Stdin)
	records, err := r.ReadAll()
	if err != nil {
		fmt.Println(err)
		return
	}
	var rows []row
	for i, rec := range records[1:] {
		qty, err1 := strconv.Atoi(rec[1])
		price, err2 := strconv.Atoi(rec[2])
		if err1 != nil || err2 != nil {
			fmt.Println("skip line", i+2)
			continue
		}
		rows = append(rows, row{rec[0], qty * price})
	}
	slices.SortStableFunc(rows, func(a, b row) int { return cmp.Compare(b.total, a.total) })
	w := csv.NewWriter(os.Stdout)
	for _, r := range rows {
		w.Write([]string{r.item, strconv.Itoa(r.total)})
	}
	w.Flush()
}
```

```tests
in:
item,qty,price
tea,2,5000
"cake, chocolate",1,18000
out:
"cake, chocolate",18000
tea,10000
---
in:
item,qty,price
rice,x,12000
salt,3,1000
out:
skip line 2
salt,3000
---
in:
item,qty,price
out:

```

<!-- explain -->
**Teori.** `encoding/csv` membaca field berkutip dengan benar dan `csv.Writer` mengutip field yang membutuhkannya saat menulis, sehingga outputnya tetap CSV yang sah. `Flush` wajib dipanggil, karena writer menyimpan data di buffer.

**Praktik.** Lewati header dengan `records[1:]` dan tambahkan 2 pada indeks untuk nomor baris yang dilihat manusia. `SortStableFunc` menjaga total yang sama tetap sesuai urutan input.
<!-- /task -->
